"""Middleware ASGI da porta: confere antes, limita corpo, aplica timeout.

Fica na frente do aplicativo MCP. Requisição recusada recebe resposta
genérica com o motivo em código curto, sem eco de cabeçalho recebido e
sem nenhum cabeçalho CORS. Corpo acima do teto e cortado durante a
leitura, não depois de inteiro na memoria.
"""

from __future__ import annotations

import asyncio
import json
from collections.abc import Awaitable, Callable, MutableMapping
from typing import Any

from . import auditoria
from .guard import ConfigTransporte, avaliar_requisicao

Escopo = MutableMapping[str, Any]
Mensagem = MutableMapping[str, Any]
Receber = Callable[[], Awaitable[Mensagem]]
Enviar = Callable[[Mensagem], Awaitable[None]]
Aplicativo = Callable[[Escopo, Receber, Enviar], Awaitable[None]]

_CABECALHOS_RESPOSTA = [
    (b"content-type", b"application/json; charset=utf-8"),
    (b"cache-control", b"no-store"),
    (b"x-content-type-options", b"nosniff"),
    (b"referrer-policy", b"no-referrer"),
]


class PortaLoopback:
    def __init__(self, aplicativo: Aplicativo, config: ConfigTransporte) -> None:
        self.aplicativo = aplicativo
        self.config = config

    async def __call__(self, escopo: Escopo, receber: Receber, enviar: Enviar) -> None:
        if escopo.get("type") != "http":
            await self.aplicativo(escopo, receber, enviar)
            return
        cabecalhos: dict[str, str] = {}
        duplicados: set[str] = set()
        for nome_bruto, valor_bruto in escopo.get("headers", []):
            nome = nome_bruto.decode("latin-1").lower()
            if nome in cabecalhos:
                duplicados.add(nome)
            cabecalhos[nome] = valor_bruto.decode("latin-1")
        # Host ou Origin duplicados são forja clássica de proxy: recusa.
        if duplicados & {"host", "origin", "authorization", "content-length"}:
            await self._recusar(enviar, 400, "cabecalho_duplicado", cabecalhos)
            return
        veredito = avaliar_requisicao(
            metodo=str(escopo.get("method", "")),
            host=cabecalhos.get("host"),
            origin=cabecalhos.get("origin"),
            autorizacao=cabecalhos.get("authorization"),
            content_length=cabecalhos.get("content-length"),
            config=self.config,
            cabecalhos=cabecalhos,
        )
        auditoria.registrar(
            permitido=veredito.permitido,
            codigo=veredito.codigo,
            motivo=veredito.motivo,
            host=cabecalhos.get("host"),
            origin=cabecalhos.get("origin"),
        )
        if not veredito.permitido:
            await self._recusar(enviar, veredito.codigo, veredito.motivo, cabecalhos)
            return
        corpo = await self._ler_corpo(receber)
        if corpo is None:
            auditoria.registrar(
                permitido=False,
                codigo=413,
                motivo="corpo_grande_leitura",
                host=cabecalhos.get("host"),
                origin=cabecalhos.get("origin"),
            )
            await self._recusar(enviar, 413, "corpo_grande", cabecalhos)
            return
        entregue = False

        async def receber_corpo() -> Mensagem:
            nonlocal entregue
            if entregue:
                return {"type": "http.disconnect"}
            entregue = True
            return {"type": "http.request", "body": corpo, "more_body": False}

        try:
            await asyncio.wait_for(
                self.aplicativo(escopo, receber_corpo, enviar),
                timeout=self.config.timeout_segundos,
            )
        except TimeoutError:
            auditoria.registrar(
                permitido=False,
                codigo=504,
                motivo="timeout",
                host=cabecalhos.get("host"),
                origin=cabecalhos.get("origin"),
            )
            raise

    async def _ler_corpo(self, receber: Receber) -> bytes | None:
        partes: list[bytes] = []
        total = 0
        while True:
            mensagem = await receber()
            if mensagem.get("type") == "http.disconnect":
                return b"".join(partes)
            trecho = mensagem.get("body", b"")
            total += len(trecho)
            if total > self.config.corpo_maximo:
                return None
            partes.append(trecho)
            if not mensagem.get("more_body", False):
                return b"".join(partes)

    async def _recusar(self, enviar: Enviar, codigo: int, motivo: str, cabecalhos: dict[str, str]) -> None:
        corpo = json.dumps({"ok": False, "motivo": motivo}, ensure_ascii=False).encode("utf-8")
        resposta = list(_CABECALHOS_RESPOSTA)
        resposta.append((b"content-length", str(len(corpo)).encode("ascii")))
        if codigo == 401:
            resposta.append((b"www-authenticate", b'Bearer realm="mcp-sem-rebinding"'))
        await enviar({"type": "http.response.start", "status": codigo, "headers": resposta})
        await enviar({"type": "http.response.body", "body": corpo})
