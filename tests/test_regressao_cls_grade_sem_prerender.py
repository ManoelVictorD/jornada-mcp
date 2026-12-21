"""Regressao CLS 2026-12-21 (AUD-04): grade de ferramentas vazia no HTML.

Erro real: #grade-ferramentas nascia vazia e os 8 cartoes entravam
depois da primeira pintura, empurrando explorador/hero: CLS local
0,032 (1440), 0,180 (768), 0 (390). Correcao: grade pre-renderizada
no HTML (app.js so monta se vier vazia, sem duplicar) + reserva de
altura do #resultado apenas enquanto o skeleton esta presente.
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_grade_pre_renderizada_com_oito_cartoes():
    html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
    assert html.count('class="cartao-tool"') == 8
    for nome in ("jornada_buscar_regra", "jornada_base_info"):
        assert f"<code>{nome}</code>" in html


def test_app_nao_duplica_grade_e_reserva_resultado():
    app = (RAIZ / "docs" / "app.js").read_text(encoding="utf-8")
    assert "grade.children.length ? [] : FERRAMENTAS" in app
    css = (RAIZ / "docs" / "styles.css").read_text(encoding="utf-8")
    assert ".resultado:has(.estado-carregando){min-height:1048px}" in css


def test_numeros_do_hero_pre_renderizados():
    # Sem isto, "2026.12.15" alargava a coluna do hero no tablet (768)
    # ao substituir o travessao, deslocando ferramentas (CLS 0,180).
    html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
    assert '<dd id="num-versao">2026.12.15</dd>' in html
    assert '<dd id="num-confirmados">13</dd>' in html
