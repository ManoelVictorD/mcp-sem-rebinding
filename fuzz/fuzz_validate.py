"""Alvo de fuzz da porta: Host e Origin arbitrarios nunca quebram.

Uso: python fuzz/fuzz_validate.py (atheris, workflow agendado).
Sem atheris, roda uma passada deterministica de fumaca.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from mcp_sem_rebinding.guard import validar_host, validar_origin  # noqa: E402


def exercitar(dados: bytes) -> None:
    texto = dados.decode("utf-8", errors="ignore")[:300]
    validar_host(texto, 8765)
    validar_origin(texto, 8765)


def main() -> int:
    try:
        import atheris
    except ImportError:
        for amostra in [b"", b"127.0.0.1:8765", b"evil.example", b"\x00\xff" * 50, b"http://localhost:8765"]:
            exercitar(amostra)
        print("fuzz fumaca OK (atheris ausente neste ambiente)")
        return 0
    atheris.Setup(sys.argv, exercitar)
    atheris.Fuzz()
    return 0


if __name__ == "__main__":
    sys.exit(main())
