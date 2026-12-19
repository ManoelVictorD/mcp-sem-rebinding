"""Middleware ASGI e servidor: rebinding, Origin, token e corpo no fio."""

import asyncio
import json

import pytest

from mcp_sem_rebinding import auditoria, rate_limit
from mcp_sem_rebinding.guard import ConfigTransporte
from mcp_sem_rebinding.middleware import PortaLoopback
from mcp_sem_rebinding.server import SEGURANCA_SDK, aplicativo_http, run

TOKEN = "token-de-teste-do-dono-com-mais-de-32-caracteres"  # noqa: S105 token fictício de teste
CONFIG = ConfigTransporte(porta=8765, token=TOKEN)


async def _chamar(aplicativo, metodo="POST", cabecalhos=None, corpo=b"{}"):
    enviados = []

    async def receber():
        return {"type": "http.request", "body": corpo, "more_body": False}

    async def enviar(mensagem):
        enviados.append(mensagem)

    escopo = {
        "type": "http",
        "method": metodo,
        "path": "/mcp",
        "headers": [(nome.encode(), valor.encode()) for nome, valor in (cabecalhos or {}).items()],
    }
    await aplicativo(escopo, receber, enviar)
    inicio = next(m for m in enviados if m["type"] == "http.response.start")
    texto = b"".join(m.get("body", b"") for m in enviados if m["type"] == "http.response.body")
    return inicio["status"], dict(inicio["headers"]), texto


def _eco():
    async def aplicativo(escopo, receber, enviar):
        mensagem = await receber()
        corpo = mensagem.get("body", b"")
        await enviar(
            {"type": "http.response.start", "status": 200, "headers": [(b"content-type", b"application/json")]}
        )
        await enviar({"type": "http.response.body", "body": corpo})

    return PortaLoopback(aplicativo, CONFIG)


@pytest.fixture(autouse=True)
def _limpar():
    auditoria.limpar()
    rate_limit.limpar()
    yield
    auditoria.limpar()
    rate_limit.limpar()


async def test_http_legitimo_atravessa_sem_cors():
    status, cabecalhos, corpo = await _chamar(
        _eco(), cabecalhos={"host": "127.0.0.1:8765", "authorization": f"Bearer {TOKEN}"}
    )
    assert status == 200 and corpo == b"{}"
    assert b"access-control-allow-origin" not in cabecalhos


async def test_http_rebinding_recusado_421():
    status, cabecalhos, corpo = await _chamar(
        _eco(),
        cabecalhos={"host": "banco.example", "origin": "https://banco.example", "authorization": f"Bearer {TOKEN}"},
    )
    assert status == 421
    assert json.loads(corpo)["motivo"] == "host_forjado"
    assert b"access-control-allow-origin" not in cabecalhos


async def test_http_origin_ausente_com_token_entra():
    status, _, _ = await _chamar(_eco(), cabecalhos={"host": "localhost:8765", "authorization": f"Bearer {TOKEN}"})
    assert status == 200


async def test_http_origin_externa_recusada_403():
    status, _, corpo = await _chamar(
        _eco(),
        cabecalhos={"host": "127.0.0.1:8765", "origin": "https://evil.example", "authorization": f"Bearer {TOKEN}"},
    )
    assert status == 403 and json.loads(corpo)["motivo"] == "origin_externa"


async def test_http_token_errado_401_sem_eco():
    status, cabecalhos, corpo = await _chamar(
        _eco(), cabecalhos={"host": "127.0.0.1:8765", "authorization": "Bearer token-errado-do-atacante-123456"}
    )
    assert status == 401
    assert b"token-errado" not in corpo
    assert cabecalhos[b"www-authenticate"].startswith(b"Bearer")


async def test_http_preflight_cors_negado():
    status, cabecalhos, _ = await _chamar(
        _eco(),
        metodo="OPTIONS",
        cabecalhos={
            "host": "127.0.0.1:8765",
            "origin": "https://evil.example",
            "access-control-request-method": "POST",
        },
    )
    assert status == 403
    assert b"access-control-allow-origin" not in cabecalhos


async def test_http_corpo_grande_cortado_na_leitura():
    status, _, corpo = await _chamar(
        _eco(),
        cabecalhos={"host": "127.0.0.1:8765", "authorization": f"Bearer {TOKEN}"},
        corpo=b"x" * (CONFIG.corpo_maximo + 1),
    )
    assert status == 413 and json.loads(corpo)["motivo"] == "corpo_grande"


async def test_http_cabecalho_duplicado_recusado():
    enviados = []

    async def receber():
        return {"type": "http.request", "body": b"{}", "more_body": False}

    async def enviar(mensagem):
        enviados.append(mensagem)

    escopo = {
        "type": "http",
        "method": "POST",
        "path": "/mcp",
        "headers": [
            (b"host", b"127.0.0.1:8765"),
            (b"host", b"evil.example"),
            (b"authorization", f"Bearer {TOKEN}".encode()),
        ],
    }
    await _eco()(escopo, receber, enviar)
    assert enviados[0]["status"] == 400


async def test_http_timeout_registrado():
    async def lento(escopo, receber, enviar):
        await asyncio.sleep(5)

    porta = PortaLoopback(lento, ConfigTransporte(porta=8765, token=TOKEN, timeout_segundos=1.0))
    with pytest.raises(TimeoutError):
        await _chamar(porta, cabecalhos={"host": "127.0.0.1:8765", "authorization": f"Bearer {TOKEN}"})
    assert auditoria.ultimos(1)[0]["motivo"] == "timeout"


def test_sdk_com_protecao_declarada():
    assert SEGURANCA_SDK.enable_dns_rebinding_protection is True
    assert "127.0.0.1:*" in SEGURANCA_SDK.allowed_hosts


def test_aplicativo_http_montado_atras_da_porta():
    assert isinstance(aplicativo_http(CONFIG), PortaLoopback)


def test_run_http_fora_de_loopback_recusado():
    with pytest.raises(ValueError, match="loopback"):
        run(transport="streamable-http", host="0.0.0.0", port=8765)  # noqa: S104


def test_run_transporte_desconhecido_recusado():
    with pytest.raises(ValueError, match="transporte"):
        run(transport="sse", host="127.0.0.1", port=8765)


def test_run_http_sem_token_nao_sobe(monkeypatch):
    monkeypatch.delenv("MCP_SEM_REBINDING_TOKEN", raising=False)
    with pytest.raises(ValueError, match="token"):
        run(transport="streamable-http", host="127.0.0.1", port=8765)
