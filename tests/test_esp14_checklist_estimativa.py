"""ESP-14, teste baseado em lista de verificação (ISTQB CTFL v4.0,
seção 4.4.3), passada de 2026-12-28.

Regra central: a estimativa da semana contra a referência de 42 horas
e 2 folgas que vale a partir de 16/12/2026. Cobertura declarada: a
lista cobre 7 de 7 itens da regra, sendo semana dentro da referência,
excedente de horas, déficit de folgas, os dois desvios juntos, data
antes da vigência sem afirmação, dia exato da virada e natureza de
estimativa sempre declarada. Cada item é um teste executado.
"""

from __future__ import annotations

from datetime import date

from jornada_mcp.snapshot import estimativa_semana

DEPOIS = date(2027, 1, 11)
ANTES = date(2026, 12, 15)


def _semana_dentro_da_referencia():
    r = estimativa_semana(42.0, 2, DEPOIS)
    assert r["excedente_horas_estimado"] == 0.0
    assert r["deficit_folgas_estimado"] == 0
    assert r["referencia_aplicavel_na_data"] is True


def _excedente_de_horas_contado():
    r = estimativa_semana(44.5, 2, DEPOIS)
    assert r["excedente_horas_estimado"] == 2.5
    assert r["deficit_folgas_estimado"] == 0


def _deficit_de_folgas_contado():
    r = estimativa_semana(40.0, 1, DEPOIS)
    assert r["excedente_horas_estimado"] == 0.0
    assert r["deficit_folgas_estimado"] == 1


def _dois_desvios_juntos():
    r = estimativa_semana(48.0, 0, DEPOIS)
    assert r["excedente_horas_estimado"] == 6.0
    assert r["deficit_folgas_estimado"] == 2


def _antes_da_vigencia_nada_e_afirmado():
    r = estimativa_semana(48.0, 0, ANTES)
    assert r["referencia_aplicavel_na_data"] is False
    assert r["excedente_horas_estimado"] is None
    assert r["deficit_folgas_estimado"] is None


def _dia_exato_da_virada_ja_vale():
    r = estimativa_semana(43.0, 2, date(2026, 12, 16))
    assert r["referencia_aplicavel_na_data"] is True
    assert r["excedente_horas_estimado"] == 1.0


def _natureza_de_estimativa_declarada():
    r = estimativa_semana(42.0, 2, DEPOIS)
    assert "estimativa" in r["natureza"]
    assert r["referencia_horas"] == 42
    assert r["referencia_folgas"] == 2


LISTA = [
    ("semana dentro da referência não gera desvio", _semana_dentro_da_referencia),
    ("excedente de horas é contado em horas decimais", _excedente_de_horas_contado),
    ("déficit de folgas é contado mesmo sem excesso", _deficit_de_folgas_contado),
    ("excesso e déficit juntos não se anulam", _dois_desvios_juntos),
    ("antes da vigência nenhum excedente é afirmado", _antes_da_vigencia_nada_e_afirmado),
    ("no dia da virada a referência já vale", _dia_exato_da_virada_ja_vale),
    ("a natureza de estimativa vem declarada na resposta", _natureza_de_estimativa_declarada),
]


def test_lista_de_verificacao_da_estimativa_completa():
    assert len(LISTA) == 7
    for nome, verificar in LISTA:
        verificar()
        assert nome
