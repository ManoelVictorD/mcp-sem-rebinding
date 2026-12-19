"""CLI: gerar token, erro de configuração e transporte recusado."""

from mcp_sem_rebinding.__main__ import main


def test_gerar_token_imprime_token_forte(capsys):
    assert main(["--gerar-token"]) == 0
    token = capsys.readouterr().out.strip()
    assert len(token) >= 32
    assert " " not in token


def test_http_sem_token_retorna_erro(capsys, monkeypatch):
    monkeypatch.delenv("MCP_SEM_REBINDING_TOKEN", raising=False)
    assert main(["--transport", "streamable-http"]) == 2
    assert "token" in capsys.readouterr().err


def test_host_fora_de_loopback_retorna_erro(capsys):
    assert main(["--transport", "streamable-http", "--host", "0.0.0.0"]) == 2  # noqa: S104
    assert "loopback" in capsys.readouterr().err
