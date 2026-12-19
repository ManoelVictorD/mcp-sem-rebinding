"""Mutacao dirigida da porta: cada mutante precisa morrer nos testes.

Troca uma decisao critica do guard por vez, roda os testes da porta e
exige falha. Mutante vivo reprova o gate. O arquivo original e sempre
restaurado, mesmo com erro.
"""

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ALVO = RAIZ / "src" / "mcp_sem_rebinding" / "guard.py"
MUTANTES = [
    (
        "host sempre aceito",
        "    achado = _RE_HOST.match(host)\n    if achado is None:",
        "    achado = _RE_HOST.match(host)\n    if False:",
    ),
    (
        "origin externa aceita",
        "    achado = _RE_ORIGIN.match(origin)\n    if achado is None:",
        "    achado = _RE_ORIGIN.match(origin)\n    if False:",
    ),
    ("token sempre confere", "    return hmac.compare_digest(resumo_recebido, resumo_esperado)", "    return True"),
    ("cors liberado", '    if metodo == "OPTIONS":', "    if False:"),
    ("corpo sem teto", "    if int(tamanho_declarado) > corpo_maximo:", "    if False:"),
]


def main() -> int:
    original = ALVO.read_text(encoding="utf-8")
    mortos = 0
    try:
        for nome, trecho, troca in MUTANTES:
            if trecho not in original:
                print(f"mutação FALHOU: trecho do mutante '{nome}' não encontrado")
                return 1
            ALVO.write_text(original.replace(trecho, troca, 1), encoding="utf-8")
            resultado = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_guard.py"],
                cwd=RAIZ,
                capture_output=True,
                text=True,
                timeout=600,
                check=False,
            )
            if resultado.returncode == 0:
                print(f"mutante VIVO: {nome}")
            else:
                mortos += 1
                print(f"mutante morto: {nome}")
            ALVO.write_text(original, encoding="utf-8")
    finally:
        ALVO.write_text(original, encoding="utf-8")
    print(f"mutação dirigida: {mortos}/{len(MUTANTES)} mutantes mortos")
    return 0 if mortos == len(MUTANTES) else 1


if __name__ == "__main__":
    sys.exit(main())
