"""Entrada de linha de comando: stdio por padrão, HTTP local opcional."""

from __future__ import annotations

import argparse
import secrets
import sys

from .guard import TOKEN_ENV
from .server import run


def main(argv: list[str] | None = None) -> int:
    analisador = argparse.ArgumentParser(
        prog="mcp-sem-rebinding",
        description="Servidor MCP local endurecido contra DNS rebinding (stdio ou HTTP somente loopback).",
    )
    analisador.add_argument("--transport", choices=["stdio", "streamable-http"], default="stdio")
    analisador.add_argument("--host", default="127.0.0.1", help="somente loopback: 127.0.0.1, localhost ou ::1")
    analisador.add_argument("--port", type=int, default=8765)
    analisador.add_argument(
        "--gerar-token",
        action="store_true",
        help=f"imprime um token novo para guardar em {TOKEN_ENV} e sai, sem subir o servidor",
    )
    argumentos = analisador.parse_args(argv)
    if argumentos.gerar_token:
        print(secrets.token_urlsafe(32))
        return 0
    try:
        run(transport=argumentos.transport, host=argumentos.host, port=argumentos.port)
    except ValueError as erro:
        print(f"erro de configuração: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
