"""Estados da interface: aguardando, permitido, bloqueado, erro, vazio."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
HTML = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
JS = (RAIZ / "docs" / "app.js").read_text(encoding="utf-8")
CSS = (RAIZ / "docs" / "styles.css").read_text(encoding="utf-8")


def test_estado_aguardando_inicial():
    assert "Aguardando simulação" in HTML
    assert "aguardando" in CSS


def test_estados_permitido_e_bloqueado():
    assert "permitido" in JS and "bloqueado" in JS
    assert ".veredito.permitido" in CSS and ".veredito.bloqueado" in CSS


def test_estado_carregando_e_erro_com_retry():
    assert "Carregando a base versionada" in JS
    assert "Não foi possível carregar" in JS
    assert "botao-recarregar" in HTML and "Tentar de novo" in HTML


def test_presets_de_ataque_presentes():
    for preset in ["rebinding", "origin-externa", "sem-token", "preflight", "legitima"]:
        assert f'data-preset="{preset}"' in HTML


def test_foco_hover_active_e_desabilitado():
    assert ":focus-visible" in CSS
    assert ":hover" in CSS
    assert ":active" in CSS
    assert ":disabled" in CSS


def test_responsivo_e_movimento_reduzido():
    assert "@media (max-width: 640px)" in CSS
    assert "prefers-reduced-motion" in CSS


def test_aria_live_nos_vereditos():
    assert HTML.count('aria-live="polite"') >= 2
    assert 'lang="pt-BR"' in HTML
