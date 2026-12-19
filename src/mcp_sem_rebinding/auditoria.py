"""Auditoria das decisões da porta, sem segredo e sem texto livre.

Cada tentativa guarda veredito, motivo e um resumo SHA-256 do Host e da
Origin recebidos. Token nunca entra, nem errado, nem certo. O arquivo
opcional abre com O_NOFOLLOW e permissao 0600 para não seguir link
simbolico plantado no caminho.
"""

from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from collections import deque
from pathlib import Path

_MAXIMO_MEMORIA = 500
_registros: deque[dict[str, object]] = deque(maxlen=_MAXIMO_MEMORIA)
_trava = threading.Lock()


def _resumo(valor: str | None) -> str:
    return hashlib.sha256((valor or "").encode("utf-8")).hexdigest()[:16]


def registrar(*, permitido: bool, codigo: int, motivo: str, host: str | None, origin: str | None) -> dict[str, object]:
    registro: dict[str, object] = {
        "quando": int(time.time()),
        "permitido": permitido,
        "codigo": codigo,
        "motivo": motivo,
        "host_hash": _resumo(host),
        "origin_hash": _resumo(origin),
    }
    with _trava:
        _registros.append(registro)
    caminho = os.environ.get("MCP_SEM_REBINDING_AUDITORIA", "")
    if caminho:
        _gravar(Path(caminho), registro)
    return registro


def _gravar(caminho: Path, registro: dict[str, object]) -> None:
    bandeiras = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    if hasattr(os, "O_NOFOLLOW"):
        bandeiras |= os.O_NOFOLLOW
    descritor = os.open(caminho, bandeiras, 0o600)
    try:
        os.fchmod(descritor, 0o600)
        os.write(descritor, (json.dumps(registro, ensure_ascii=False) + "\n").encode("utf-8"))
    finally:
        os.close(descritor)


def ultimos(limite: int = 20) -> list[dict[str, object]]:
    if isinstance(limite, bool) or not isinstance(limite, int) or not 1 <= limite <= 200:
        raise ValueError("limite deve ficar entre 1 e 200")
    with _trava:
        return list(_registros)[-limite:]


def limpar() -> None:
    with _trava:
        _registros.clear()
