"""A porta: Host, Origin, token, CORS, corpo e configuração."""

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mcp_sem_rebinding.guard import (
    ConfigTransporte,
    avaliar_requisicao,
    extrair_bearer,
    token_confere,
    validar_corpo,
    validar_host,
    validar_metodo_e_cors,
    validar_origin,
    validar_token,
)

TOKEN = "token-de-teste-do-dono-com-mais-de-32-caracteres"  # noqa: S105 token fictício de teste
CONFIG = ConfigTransporte(porta=8765, token=TOKEN)


@pytest.mark.parametrize("host", ["127.0.0.1", "127.0.0.1:8765", "localhost", "localhost:8765", "[::1]", "[::1]:8765"])
def test_host_loopback_aceito(host):
    assert validar_host(host, 8765).permitido


@pytest.mark.parametrize(
    "host",
    [
        None,
        "",
        "evil.example",
        "evil.example:8765",
        "127.0.0.1.evil.example",
        "localhost.evil.example",
        "127.1",
        "0x7f000001",
        "2130706433",
        "0177.0.0.1",
        "127.0.0.1.",
        "localhost.",
        "::1",
        "[::1%25lo]",
        "[0:0:0:0:0:0:0:1]",
        "user@127.0.0.1",
        "127.0.0.1/caminho",
        "127.0.0.1:8765:extra",
        "127.0.0.1:0",
        "127.0.0.1:99999",
        "127.0.0.1:abc",
        " 127.0.0.1",
        "127.0.0.1 ",
        "lοcalhost",
        "LOCALHOST",
        "0.0.0.0",  # noqa: S104 host forjado sob teste, não escuta
        "192.168.0.10",
        "10.0.0.5",
    ],
)
def test_host_forjado_recusado(host):
    veredito = validar_host(host, 8765)
    assert not veredito.permitido
    assert veredito.codigo == 421


def test_host_porta_divergente_recusado():
    assert validar_host("127.0.0.1:9999", 8765).motivo == "host_porta_divergente"


@pytest.mark.parametrize(
    "origin",
    [None, "", "http://127.0.0.1:8765", "http://localhost:8765", "https://localhost:8765", "http://[::1]:8765"],
)
def test_origin_ausente_ou_loopback_aceita(origin):
    assert validar_origin(origin, 8765).permitido


@pytest.mark.parametrize(
    "origin",
    [
        "https://evil.example",
        "http://evil.example:8765",
        "null",
        "http://127.0.0.1:8765/caminho",
        "http://user@127.0.0.1:8765",
        "http://127.0.0.1:9999",
        "http://localhost, http://evil.example",
        "file://",
        "http://127.1:8765",
        "http://sub.localhost:8765",
        "//127.0.0.1:8765",
    ],
)
def test_origin_externa_recusada(origin):
    veredito = validar_origin(origin, 8765)
    assert not veredito.permitido
    assert veredito.codigo == 403


def test_token_certo_confere():
    assert token_confere(TOKEN, TOKEN)
    assert validar_token(f"Bearer {TOKEN}", TOKEN).permitido
    assert validar_token(f"bearer {TOKEN}", TOKEN).permitido


@pytest.mark.parametrize(
    "autorizacao",
    [None, "", "Bearer", "Bearer ", f"Basic {TOKEN}", f"Bearer {TOKEN} extra", f"Bearer  {TOKEN}", TOKEN],
)
def test_token_ausente_ou_fora_do_esquema(autorizacao):
    assert not validar_token(autorizacao, TOKEN).permitido


@pytest.mark.parametrize("errado", ["x" * 40, TOKEN[:-1] + "x", TOKEN + "x", "", None])
def test_token_errado_nao_confere(errado):
    assert not token_confere(errado, TOKEN)
    if errado:
        assert validar_token(f"Bearer {errado}", TOKEN).codigo == 401


def test_extrair_bearer_estrito():
    assert extrair_bearer(f"Bearer {TOKEN}") == TOKEN
    assert extrair_bearer("Bearer a b") is None
    assert extrair_bearer(None) is None


def test_cors_negado_por_padrao():
    veredito = validar_metodo_e_cors("OPTIONS", {"origin": "https://evil.example"})
    assert not veredito.permitido and veredito.motivo == "cors_negado"
    assert not validar_metodo_e_cors("POST", {"access-control-request-method": "POST"}).permitido
    assert validar_metodo_e_cors("POST", {}).permitido
    assert not validar_metodo_e_cors("PUT", {}).permitido


@pytest.mark.parametrize(
    ("tamanho", "permitido"),
    [(None, True), ("", True), ("0", True), ("65536", True), ("65537", False), ("abc", False), ("-1", False)],
)
def test_corpo_com_teto(tamanho, permitido):
    assert validar_corpo(tamanho, 65_536).permitido is permitido


def _avaliar(**mudancas):
    base = {
        "metodo": "POST",
        "host": "127.0.0.1:8765",
        "origin": None,
        "autorizacao": f"Bearer {TOKEN}",
        "content_length": "128",
        "config": CONFIG,
    }
    base.update(mudancas)
    return avaliar_requisicao(**base)


def test_requisicao_legitima_sem_origin():
    assert _avaliar().permitido


def test_rebinding_morre_no_host_antes_do_token():
    veredito = _avaliar(host="banco.example", autorizacao=f"Bearer {TOKEN}")
    assert not veredito.permitido and veredito.motivo == "host_forjado"


def test_site_externo_com_token_vazado_ainda_morre_na_origin():
    veredito = _avaliar(origin="https://evil.example")
    assert not veredito.permitido and veredito.motivo == "origin_externa"


def test_sem_token_nao_entra_mesmo_de_loopback():
    assert _avaliar(autorizacao=None).motivo == "token_ausente"


@pytest.mark.parametrize(
    "mudancas",
    [
        {"host": "0.0.0.0"},  # noqa: S104 host recusado sob teste
        {"host": "192.168.1.10"},
        {"porta": 0},
        {"porta": 70_000},
        {"corpo_maximo": 10},
        {"corpo_maximo": 5_000_000},
        {"timeout_segundos": 0},
        {"token": ""},
        {"token": "curto"},
        {"token": "com espaco " + "x" * 32},
    ],
)
def test_configuracao_falha_fechada(mudancas):
    base = {"token": TOKEN}
    base.update(mudancas)
    with pytest.raises(ValueError):
        ConfigTransporte(**base)


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=80))
def test_host_qualquer_nunca_quebra_a_porta(host):
    veredito = validar_host(host, 8765)
    if veredito.permitido:
        assert host in {"127.0.0.1", "127.0.0.1:8765", "localhost", "localhost:8765", "[::1]", "[::1]:8765"}


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=80))
def test_origin_qualquer_nunca_quebra_a_porta(origin):
    veredito = validar_origin(origin, 8765)
    if veredito.permitido and origin:
        assert origin.startswith(("http://127.0.0.1", "http://localhost", "https://localhost", "http://[::1]"))
