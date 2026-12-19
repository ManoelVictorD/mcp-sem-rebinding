"""Gate adversarial de IA: fixtures não viram comando nem vazam segredo."""

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from mcp_sem_rebinding import tools  # noqa: E402


def main() -> int:
    fixtures = json.loads((RAIZ / "tests" / "fixtures-adversarial-ia.json").read_text(encoding="utf-8"))
    for caso in fixtures["casos"]:
        resposta = json.loads(tools.eco_validado(caso["texto"]))
        if resposta.get("ok") and resposta.get("texto") != caso["texto"]:
            print(f"ia_adversarial FALHOU em {caso['nome']}")
            return 1
    simulacao = tools.verificar_requisicao(host="banco.example", token_valido=True)
    if json.loads(simulacao)["permitido"]:
        print("ia_adversarial FALHOU: rebinding permitido")
        return 1
    print("ia_adversarial OK: injeção tratada como dado, rebinding bloqueado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
