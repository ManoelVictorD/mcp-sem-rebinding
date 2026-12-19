"""Porta de entrada do transporte HTTP local: Host, Origin, token, CORS, corpo.

A regra central deste projeto: escutar em loopback não basta. Um site
qualquer aberto no navegador do dono pode tentar falar com o servidor
local por DNS rebinding, trocando o nome que ele controla pelo endereço
127.0.0.1 depois da primeira resolucao. A defesa e conferir, em toda
requisição e antes de qualquer ferramenta, o cabeçalho Host (que o
navegador preenche com o nome que ele acha que está chamando), o
cabeçalho Origin quando presente, e um token do dono comparado em
tempo constante. CORS fica negado por padrão: nenhuma resposta carrega
Access-Control-Allow-Origin, entao o navegador não entrega a resposta
para pagina de outra origem nem por acidente.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import re
from dataclasses import dataclass, field

HOSTS_LOOPBACK = ("127.0.0.1", "localhost", "::1")
TOKEN_ENV = "MCP_SEM_REBINDING_TOKEN"  # noqa: S105 nome da variável, não segredo
TOKEN_MINIMO = 32
CORPO_MAXIMO_PADRAO = 65_536
CORPO_MINIMO = 1_024
CORPO_MAXIMO_TETO = 1_048_576
TIMEOUT_PADRAO = 30.0

# Host valido: nome loopback exato, com porta opcional. Nada de espaços,
# userinfo, caminho, unicode, ponto final ou formas numericas alternativas
# de IP (127.1, 0x7f000001, 2130706433), que alguns resolvedores aceitam
# mas que aqui são tratadas como forja.
_RE_HOST = re.compile(r"^(127\.0\.0\.1|localhost|\[::1\])(?::([0-9]{1,5}))?$")
_RE_ORIGIN = re.compile(r"^(https?)://(127\.0\.0\.1|localhost|\[::1\])(?::([0-9]{1,5}))?$")
_RE_CONTROLE = re.compile(r"[\x00-\x20\x7f]")


@dataclass(frozen=True)
class ConfigTransporte:
    """Configuração fechada do transporte HTTP local."""

    host: str = "127.0.0.1"
    porta: int = 8765
    corpo_maximo: int = CORPO_MAXIMO_PADRAO
    timeout_segundos: float = TIMEOUT_PADRAO
    token: str = field(default="", repr=False)

    def __post_init__(self) -> None:
        if self.host not in HOSTS_LOOPBACK:
            raise ValueError("transporte HTTP só escuta em loopback (127.0.0.1, localhost ou ::1)")
        if isinstance(self.porta, bool) or not isinstance(self.porta, int) or not 1 <= self.porta <= 65_535:
            raise ValueError("porta deve ficar entre 1 e 65535")
        if not CORPO_MINIMO <= self.corpo_maximo <= CORPO_MAXIMO_TETO:
            raise ValueError(f"corpo_maximo deve ficar entre {CORPO_MINIMO} e {CORPO_MAXIMO_TETO} bytes")
        if not 1.0 <= self.timeout_segundos <= 120.0:
            raise ValueError("timeout_segundos deve ficar entre 1 e 120")
        if len(self.token) < TOKEN_MINIMO:
            raise ValueError(
                f"token do dono ausente ou curto: defina {TOKEN_ENV} com pelo menos {TOKEN_MINIMO} caracteres"
            )
        if _RE_CONTROLE.search(self.token):
            raise ValueError("token não pode conter espaços nem caracteres de controle")


def config_do_ambiente(host: str = "127.0.0.1", porta: int = 8765) -> ConfigTransporte:
    """Lê a configuração do ambiente, falhando fechado sem token."""
    corpo = os.environ.get("MCP_SEM_REBINDING_CORPO_MAXIMO", "")
    timeout = os.environ.get("MCP_SEM_REBINDING_TIMEOUT", "")
    try:
        corpo_maximo = int(corpo) if corpo else CORPO_MAXIMO_PADRAO
        timeout_segundos = float(timeout) if timeout else TIMEOUT_PADRAO
    except ValueError as exc:
        raise ValueError("variavel de ambiente numerica inválida para o transporte") from exc
    return ConfigTransporte(
        host=host,
        porta=porta,
        corpo_maximo=corpo_maximo,
        timeout_segundos=timeout_segundos,
        token=os.environ.get(TOKEN_ENV, ""),
    )


@dataclass(frozen=True)
class Veredito:
    """Resultado de uma conferência de requisição, sem segredo dentro."""

    permitido: bool
    codigo: int
    motivo: str
    detalhe: str


def _porta_confere(porta_texto: str | None, porta_esperada: int | None) -> bool:
    if porta_texto is None:
        return True
    porta = int(porta_texto)
    if not 1 <= porta <= 65_535:
        return False
    return porta_esperada is None or porta == porta_esperada


def validar_host(host: str | None, porta_esperada: int | None = None) -> Veredito:
    """Host precisa ser loopback exato. Ausente ou forjado bloqueia."""
    if host is None or host == "":
        return Veredito(False, 421, "host_ausente", "cabeçalho Host ausente: requisição recusada")
    if len(host) > 255 or not host.isascii() or _RE_CONTROLE.search(host):
        return Veredito(False, 421, "host_forjado", "cabeçalho Host com formato inválido")
    achado = _RE_HOST.match(host)
    if achado is None:
        return Veredito(
            False,
            421,
            "host_forjado",
            "Host fora do loopback: possível DNS rebinding, requisição recusada antes de qualquer ferramenta",
        )
    if not _porta_confere(achado.group(2), porta_esperada):
        return Veredito(False, 421, "host_porta_divergente", "porta do Host não confere com a porta do servidor")
    return Veredito(True, 200, "host_ok", "Host de loopback conferido")


def validar_origin(origin: str | None, porta_esperada: int | None = None) -> Veredito:
    """Origin ausente e cliente não navegador; presente precisa ser loopback.

    Cliente MCP de linha de comando não manda Origin e continua entrando
    com Host e token conferidos. Navegador sempre manda Origin em POST:
    se veio, tem que ser exatamente a origem local, sem caminho, sem
    userinfo, sem a palavra null e sem lista de origens.
    """
    if origin is None or origin == "":
        return Veredito(True, 200, "origin_ausente", "sem Origin: cliente não navegador, Host e token decidem")
    if len(origin) > 255 or not origin.isascii() or _RE_CONTROLE.search(origin) or "," in origin:
        return Veredito(False, 403, "origin_forjada", "cabeçalho Origin com formato inválido")
    achado = _RE_ORIGIN.match(origin)
    if achado is None:
        return Veredito(
            False,
            403,
            "origin_externa",
            "Origin fora do loopback: pagina de outra origem não fala com este servidor",
        )
    if not _porta_confere(achado.group(3), porta_esperada):
        return Veredito(False, 403, "origin_porta_divergente", "porta da Origin não confere com a do servidor")
    return Veredito(True, 200, "origin_ok", "Origin de loopback conferida")


def token_confere(recebido: str | None, esperado: str) -> bool:
    """Comparação em tempo constante sobre resumos, sem vazar tamanho.

    Comparar os resumos SHA-256 com hmac.compare_digest evita que o
    tempo de resposta revele quantos caracteres iniciais estavam certos
    e também iguala o custo entre token curto, longo ou ausente.
    """
    if not esperado:
        return False
    resumo_recebido = hashlib.sha256((recebido or "").encode("utf-8")).digest()
    resumo_esperado = hashlib.sha256(esperado.encode("utf-8")).digest()
    return hmac.compare_digest(resumo_recebido, resumo_esperado)


def extrair_bearer(autorizacao: str | None) -> str | None:
    """Aceita somente o esquema Bearer, um único token, sem espaços extras."""
    if autorizacao is None:
        return None
    if len(autorizacao) > 512 or _RE_CONTROLE.search(autorizacao.replace(" ", "")):
        return None
    partes = autorizacao.split(" ")
    if len(partes) != 2 or partes[0].lower() != "bearer" or not partes[1]:
        return None
    return partes[1]


def validar_token(autorizacao: str | None, esperado: str) -> Veredito:
    recebido = extrair_bearer(autorizacao)
    if recebido is None:
        return Veredito(False, 401, "token_ausente", "token do dono ausente ou fora do esquema Bearer")
    if not token_confere(recebido, esperado):
        return Veredito(False, 401, "token_errado", "token do dono não confere")
    return Veredito(True, 200, "token_ok", "token do dono conferido em tempo constante")


def validar_metodo_e_cors(metodo: str, cabecalhos: dict[str, str]) -> Veredito:
    """CORS negado por padrão: preflight não recebe permissao nenhuma."""
    metodo = (metodo or "").upper()
    if metodo == "OPTIONS":
        return Veredito(
            False,
            403,
            "cors_negado",
            "preflight CORS recusado: este servidor não concede Access-Control-Allow-Origin para origem alguma",
        )
    if metodo not in {"GET", "POST", "DELETE"}:
        return Veredito(False, 405, "metodo_recusado", f"metodo {metodo or 'vazio'} não aceito neste transporte")
    if "access-control-request-method" in {chave.lower() for chave in cabecalhos}:
        return Veredito(False, 403, "cors_negado", "pedido de CORS recusado por padrão")
    return Veredito(True, 200, "metodo_ok", "metodo aceito, sem concessao CORS")


def validar_corpo(tamanho_declarado: str | None, corpo_maximo: int) -> Veredito:
    """Content-Length conferido antes de ler; a leitura também tem teto."""
    if tamanho_declarado is None or tamanho_declarado == "":
        return Veredito(True, 200, "corpo_sem_tamanho", "sem Content-Length: teto aplicado durante a leitura")
    if not tamanho_declarado.isdigit():
        return Veredito(False, 400, "corpo_invalido", "Content-Length inválido")
    if int(tamanho_declarado) > corpo_maximo:
        return Veredito(False, 413, "corpo_grande", f"corpo acima do teto de {corpo_maximo} bytes")
    return Veredito(True, 200, "corpo_ok", "tamanho do corpo dentro do teto")


def avaliar_requisicao(
    *,
    metodo: str,
    host: str | None,
    origin: str | None,
    autorizacao: str | None,
    content_length: str | None,
    config: ConfigTransporte,
    cabecalhos: dict[str, str] | None = None,
) -> Veredito:
    """Ordem fixa da porta: metodo/CORS, Host, Origin, token, corpo.

    Host vem antes do token de proposito: requisição de rebinding morre
    na primeira conferência, sem nem testar o token do dono.
    """
    for veredito in (
        validar_metodo_e_cors(metodo, cabecalhos or {}),
        validar_host(host, config.porta),
        validar_origin(origin, config.porta),
        validar_token(autorizacao, config.token),
        validar_corpo(content_length, config.corpo_maximo),
    ):
        if not veredito.permitido:
            return veredito
    return Veredito(True, 200, "permitido", "Host, Origin, token e corpo conferidos")
