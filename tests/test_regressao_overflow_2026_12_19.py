"""Regressão 2026-12-19: overflow horizontal real no tablet e no mobile.

A coluna da grade de `main` era dimensionada pelo conteúdo mínimo do
cartão (formulário e `pre`), e a seção do simulador saía da tela:
+118px no tablet e +496px no mobile na captura ao vivo.
"""

from pathlib import Path

CSS = (Path(__file__).resolve().parents[1] / "docs" / "styles.css").read_text(encoding="utf-8")


def test_coluna_da_grade_nao_estoura():
    assert "grid-template-columns: minmax(0, 1fr)" in CSS
    assert ".cartao {" in CSS
    assert "min-width: 0;" in CSS


def test_formulario_e_pre_encolhem():
    assert "minmax(min(220px, 100%), 1fr)" in CSS
    assert "form > * { min-width: 0; }" in CSS
    assert "max-width: 100%;" in CSS
