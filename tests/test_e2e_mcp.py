"""E2E MCP real por stdio: listar ferramentas e chamar cada uma."""

import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

RAIZ = Path(__file__).resolve().parents[1]


async def test_e2e_stdio_ferramentas():
    ambiente = dict(os.environ)
    ambiente["PYTHONPATH"] = str(RAIZ / "src")
    parametros = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_sem_rebinding"],
        env=ambiente,
    )
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            lista = await sessao.list_tools()
            nomes = {ferramenta.name for ferramenta in lista.tools}
            assert nomes == {
                "consultar_valor_publico",
                "eco_validado",
                "verificar_requisicao",
                "explicar_caso",
                "saude_transporte",
                "consultar_auditoria",
            }
            resultado = await sessao.call_tool("explicar_caso", {})
            texto = resultado.content[0].text
            assert json.loads(texto)["cve"]["id"] == "CVE-2026-95855"
            resultado = await sessao.call_tool(
                "verificar_requisicao",
                {"metodo": "POST", "host": "banco.example", "origin": "https://banco.example", "token_valido": True},
            )
            assert json.loads(resultado.content[0].text)["permitido"] is False
            resultado = await sessao.call_tool("eco_validado", {"texto": "porta conferida"})
            assert json.loads(resultado.content[0].text)["ok"] is True
