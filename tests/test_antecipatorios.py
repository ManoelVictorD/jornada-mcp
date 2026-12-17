"""Testes antecipatórios (A109): metamórfico, golden e combinatorial/DST."""

from datetime import date, timedelta

from jornada_mcp.snapshot import estimativa_semana, regra_na_data

TEMAS = ["jornada_42h", "folgas_2", "licenca_paternidade"]


def test_metamorfico_depois_da_vigencia_nunca_volta():
    for tema in TEMAS:
        fases = [regra_na_data(tema, date(2026, 12, 1) + timedelta(days=d))["fase"] for d in range(0, 62)]
        assert fases == sorted(fases, key=lambda f: 0 if f.startswith("antes") else 1)


def test_golden_virada_16_12_2026():
    assert regra_na_data("jornada_42h", date(2026, 12, 15))["fase"].startswith("antes")
    assert regra_na_data("jornada_42h", date(2026, 12, 16))["fase"].startswith("a_partir")
    assert regra_na_data("licenca_paternidade", date(2027, 1, 1))["fase"].startswith("a_partir")


def test_combinatorial_estimativa_fronteiras():
    for horas in (0, 42, 44, 168):
        for folgas in (0, 2, 7):
            r = estimativa_semana(horas, folgas, date(2026, 12, 21))
            assert r["excedente_horas_estimado"] == max(horas - 42, 0)
            assert r["deficit_folgas_estimado"] == max(2 - folgas, 0)
    antes = estimativa_semana(60, 0, date(2026, 12, 15))
    assert antes["referencia_aplicavel_na_data"] is False
