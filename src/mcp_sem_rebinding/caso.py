"""Base versionada do caso e dos valores públicos de exemplo.

Somente fatos registrados na fonte aprovada do lote entram aqui. O que
a fonte não informa fica null e declarado, nunca preenchido por chute.
A validade e conferida por script e workflow agendado de frescor.
"""

from __future__ import annotations

import json
from importlib import resources  # nosemgrep: python.lang.compatibility.python37.python37-compatibility-importlib2 -- projeto exige Python 3.12 ou mais novo
from typing import Any


def carregar_caso() -> dict[str, Any]:
    texto = resources.files("mcp_sem_rebinding").joinpath("data/caso.json").read_text(encoding="utf-8")
    dados: dict[str, Any] = json.loads(texto)
    return dados


def valores_publicos() -> dict[str, Any]:
    caso = carregar_caso()
    valores: dict[str, Any] = caso.get("valores_publicos", {})
    return valores
