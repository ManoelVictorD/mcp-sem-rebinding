"""Regressão visual da demonstração: desktop, tablet e mobile.

Compara com as baselines versionadas em tests/visual-baselines.
Atualizar baseline exige revisao visual registrada, nunca automatica
no CI: rode com --atualizar localmente e olhe cada imagem.
"""

import argparse
import io
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from servidor_demo import servir  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
BASELINES = RAIZ / "tests" / "visual-baselines"
VIEWPORTS = [("desktop", 1440, 900), ("tablet", 768, 1024), ("mobile", 390, 844)]
TOLERANCIA = 0.02  # 2% dos pixels: fonte e render entre ambientes variam pouco


def _diferenca(atual: bytes, esperado: bytes) -> float:
    from PIL import Image, ImageChops

    imagem_atual = Image.open(io.BytesIO(atual)).convert("RGB")
    imagem_esperada = Image.open(io.BytesIO(esperado)).convert("RGB")
    if imagem_atual.size != imagem_esperada.size:
        return 1.0
    diferenca = ImageChops.difference(imagem_atual, imagem_esperada).convert("L")
    histograma = diferenca.histogram()
    pixels_diferentes = sum(histograma[16:])
    total = imagem_atual.size[0] * imagem_atual.size[1]
    return pixels_diferentes / total


def main() -> int:
    analisador = argparse.ArgumentParser()
    analisador.add_argument("--atualizar", action="store_true")
    argumentos = analisador.parse_args()
    from playwright.sync_api import sync_playwright

    servidor = servir()
    porta = servidor.server_address[1]
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    falhas = []
    try:
        with sync_playwright() as playwright:
            navegador = playwright.chromium.launch()
            for nome, largura, altura in VIEWPORTS:
                pagina = navegador.new_page(viewport={"width": largura, "height": altura})
                pagina.goto(f"http://127.0.0.1:{porta}/", wait_until="networkidle")
                pagina.evaluate("document.fonts.ready.then(() => true)")
                pagina.wait_for_timeout(150)
                captura = pagina.screenshot(full_page=True)
                destino = BASELINES / f"{nome}.png"
                if argumentos.atualizar:
                    destino.parent.mkdir(parents=True, exist_ok=True)
                    destino.write_bytes(captura)
                    print(f"{nome}: baseline atualizada ({len(captura)} bytes)")
                elif not destino.exists():
                    falhas.append(f"{nome}: baseline ausente")
                else:
                    fracao = _diferenca(captura, destino.read_bytes())
                    print(f"{nome}: diferenca {fracao:.4%}")
                    if fracao > TOLERANCIA:
                        falhas.append(f"{nome}: diferenca {fracao:.4%} acima da tolerancia")
                pagina.close()
            navegador.close()
    finally:
        servidor.shutdown()
    if falhas:
        print("visual_regression FALHOU: " + "; ".join(falhas))
        for falha in falhas:
            print(f"::error::{falha}")
        return 1
    print("visual_regression OK: 3 viewports dentro da tolerancia")
    return 0


if __name__ == "__main__":
    sys.exit(main())
