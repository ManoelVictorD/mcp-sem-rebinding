"""Ferramentas de exemplo, caso versionado e auditoria sem segredo."""

import json
import os
import stat

import pytest

from mcp_sem_rebinding import auditoria, rate_limit, tools
from mcp_sem_rebinding.caso import carregar_caso


@pytest.fixture(autouse=True)
def _limpar_estado():
    auditoria.limpar()
    rate_limit.limpar()
    yield
    auditoria.limpar()
    rate_limit.limpar()


def _json(texto):
    return json.loads(texto)


@pytest.mark.parametrize("chave", ["caso_cve", "limites_transporte", "checklist_porta", "hosts_aceitos"])
def test_valor_publico_por_chave_fechada(chave):
    resposta = _json(tools.consultar_valor_publico(chave))
    assert resposta["ok"] and resposta["chave"] == chave
    assert resposta["base_versao"] == "2026.12.19"


@pytest.mark.parametrize("chave", ["", "senha", "../etc/passwd", "caso_cve; rm", "CASO_CVE"])
def test_chave_fora_do_conjunto_recusada(chave):
    assert not _json(tools.consultar_valor_publico(chave))["ok"]


def test_caso_registrado_sem_fato_inventado():
    caso = carregar_caso()
    assert caso["cve"]["id"] == "CVE-2026-95855"
    assert caso["cve"]["produto"] == "CircleCI MCP"
    assert caso["cve"]["versao_corrigida"] is None
    assert caso["cve"]["severidade"] is None
    assert caso["validade_ate"] >= caso["gerado_em"]


def test_explicar_caso_traz_fonte_e_defesa():
    resposta = _json(tools.explicar_caso())
    assert resposta["ok"] and resposta["cve"]["id"] == "CVE-2026-95855"
    assert "tempo constante" in resposta["defesa"]


def test_eco_validado_devolve_resumo():
    resposta = _json(tools.eco_validado("porta conferida"))
    assert resposta["ok"] and resposta["caracteres"] == 15
    assert len(resposta["sha256"]) == 64


@pytest.mark.parametrize("texto", ["x" * 501, "com\x00controle", "invisivel\u200b", "quebra\nlinha"])
def test_eco_recusa_controle_e_excesso(texto):
    assert not _json(tools.eco_validado(texto))["ok"]


def test_simulacao_rebinding_bloqueada():
    resposta = _json(
        tools.verificar_requisicao(
            metodo="POST", host="banco.example", origin="https://banco.example", token_valido=True
        )
    )
    assert resposta["ok"] and not resposta["permitido"] and resposta["codigo_http"] == 421


def test_simulacao_legitima_permitida():
    resposta = _json(
        tools.verificar_requisicao(metodo="POST", host="127.0.0.1:8765", origin="", token_valido=True, corpo_bytes=10)
    )
    assert resposta["permitido"] and resposta["motivo"] == "permitido"


def test_simulacao_preflight_cors_negado():
    resposta = _json(tools.verificar_requisicao(metodo="OPTIONS", host="127.0.0.1:8765", token_valido=True))
    assert not resposta["permitido"] and resposta["motivo"] == "cors_negado"


def test_saude_transporte_sem_segredo():
    texto = tools.saude_transporte()
    resposta = _json(texto)
    assert resposta["ok"] and "token-de" not in texto
    assert resposta["hosts_aceitos"] == ["127.0.0.1", "localhost", "::1"]


def test_auditoria_guarda_veredito_sem_token(tmp_path, monkeypatch):
    caminho = tmp_path / "auditoria.jsonl"
    monkeypatch.setenv("MCP_SEM_REBINDING_AUDITORIA", str(caminho))
    auditoria.registrar(permitido=False, codigo=421, motivo="host_forjado", host="evil.example", origin=None)
    conteudo = caminho.read_text(encoding="utf-8")
    assert "evil.example" not in conteudo
    assert stat.S_IMODE(os.stat(caminho).st_mode) == 0o600
    resposta = _json(tools.consultar_auditoria(10))
    assert resposta["total"] == 1 and resposta["registros"][0]["motivo"] == "host_forjado"


def test_auditoria_limite_fechado():
    assert not _json(tools.consultar_auditoria(0))["ok"]
    assert not _json(tools.consultar_auditoria(201))["ok"]
    with pytest.raises(ValueError):
        auditoria.ultimos(True)


def test_limite_de_chamadas_por_ferramenta():
    for _ in range(120):
        assert rate_limit.permitir("eco_validado", agora=1000.0)
    assert not rate_limit.permitir("eco_validado", agora=1000.0)
    assert rate_limit.permitir("eco_validado", agora=1061.0)
