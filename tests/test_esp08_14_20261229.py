"""ESP-11, ESP-12 e ESP-14 de 29/12/2026 na porta de loopback.

Ator: dono do servidor MCP local. Objetivo: ferramenta legitima passa e
pagina estranha nao alcanca a porta. Principal, alternativo sem Origin e
excecao de Host forjado cobertos, com corrida no limite por ferramenta.
"""

import asyncio
import threading

from mcp_sem_rebinding import rate_limit
from mcp_sem_rebinding.guard import ConfigTransporte, avaliar_requisicao
from mcp_sem_rebinding.middleware import PortaLoopback

TOKEN = "token-do-dono-bem-comprido-29-12-2026"  # noqa: S105 token fictício de teste


def config() -> ConfigTransporte:
    return ConfigTransporte(host="127.0.0.1", porta=8765, token=TOKEN)


def test_corrida_paralela_no_limite_da_ferramenta() -> None:
    rate_limit.limpar()
    for _ in range(120):
        assert rate_limit.permitir("eco_validado", agora=500.0)
    barreira = threading.Barrier(24)
    sobras: list[bool] = []

    def chamar() -> None:
        barreira.wait()
        sobras.append(rate_limit.permitir("eco_validado", agora=500.0))

    fios = [threading.Thread(target=chamar) for _ in range(24)]
    for fio in fios:
        fio.start()
    for fio in fios:
        fio.join()
    assert sobras.count(True) == 0
    assert rate_limit.permitir("outra_ferramenta", agora=500.0)


def test_dois_donos_token_de_um_nao_abre_a_porta_do_outro() -> None:
    veredito = avaliar_requisicao(
        metodo="POST",
        host="127.0.0.1:8765",
        origin=None,
        autorizacao="Bearer token-de-outro-dono-123456",
        content_length="2",
        config=config(),
        cabecalhos={},
    )
    assert not veredito.permitido and veredito.codigo == 401
    legitimo = avaliar_requisicao(
        metodo="POST",
        host="127.0.0.1:8765",
        origin=None,
        autorizacao=f"Bearer {TOKEN}",
        content_length="2",
        config=config(),
        cabecalhos={},
    )
    assert legitimo.permitido


def test_poluicao_de_cabecalho_duplicado_e_recusada() -> None:
    async def aplicativo(escopo, receber, enviar):  # type: ignore[no-untyped-def]
        raise AssertionError("nao deveria alcancar o aplicativo")

    mensagens = []

    async def receber():  # type: ignore[no-untyped-def]
        return {"type": "http.request", "body": b"{}", "more_body": False}

    async def enviar(mensagem):  # type: ignore[no-untyped-def]
        mensagens.append(mensagem)

    escopo = {
        "type": "http",
        "method": "POST",
        "headers": [
            (b"host", b"127.0.0.1:8765"),
            (b"host", b"evil.example"),
            (b"authorization", f"Bearer {TOKEN}".encode()),
            (b"content-length", b"2"),
        ],
    }
    asyncio.run(PortaLoopback(aplicativo, config())(escopo, receber, enviar))
    assert mensagens[0]["status"] == 400


def test_adivinhacao_de_erro_host_e_origin_forjados() -> None:
    for host, origin in [
        ("evil.example:8765", None),
        ("127.0.0.1:9999", None),
        ("127.0.0.1:8765", "https://evil.example"),
    ]:
        veredito = avaliar_requisicao(
            metodo="POST",
            host=host,
            origin=origin,
            autorizacao=f"Bearer {TOKEN}",
            content_length="2",
            config=config(),
            cabecalhos={},
        )
        assert not veredito.permitido
