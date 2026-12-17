"""Estados da UI (A95) — guarda; exercício real no qa-visual (CI)."""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_carregando_skeleton_na_base():
    html = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
    assert 'data-estado="carregando"' in html


def test_vazio_busca_sem_resultado():
    qa = json.loads((RAIZ / "scripts/qa-visual.json").read_text(encoding="utf-8"))
    assert "Nenhuma regra encontrada" in qa["estados"]["vazio"]["esperarTexto"]


def test_erro_estimativa_fora_da_faixa():
    app = (RAIZ / "docs/app.js").read_text(encoding="utf-8")
    assert '"erro"' in app and "Erro de entrada" in app
