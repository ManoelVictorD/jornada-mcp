"""Testes das tools e da base versionada."""

from __future__ import annotations

import json
from datetime import date

import pytest

from jornada_mcp import tools as t
from jornada_mcp.rate_limit import LIMITER
from jornada_mcp.snapshot import SnapshotStore, calendario, comparar_vigencia, estimativa_semana, prazos, regra_na_data
from jornada_mcp.validation import (
    BuscaArgs,
    CalendarioArgs,
    ChecklistArgs,
    CompararArgs,
    EstimativaArgs,
    PrazosArgs,
    RegraNaDataArgs,
)


@pytest.fixture(autouse=True)
def _reset():
    LIMITER.reset()
    yield
    LIMITER.reset()


def _json(texto: str) -> dict:
    assert texto.startswith("[DADOS TRABALHISTAS")
    return json.loads(texto.split("\n", 1)[1])


def test_base_carrega_e_valida():
    store = SnapshotStore()
    assert store.dados["versao"] == "2026.12.15"
    assert len(store.confirmados) == 13
    assert len(store.a_verificar) == 3


def test_todo_confirmado_tem_fonte_data_e_estimativa():
    store = SnapshotStore()
    for r in store.confirmados:
        assert r["fonte_nome"] and r["fonte_data"] == "2026-12-13"
        assert r["natureza"] == "estimativa_a_confirmar_na_fonte_oficial"


def test_busca_42_horas():
    dados = _json(t.jornada_buscar_regra(BuscaArgs(termo="42 horas")))
    assert dados["encontrados"] >= 1
    assert dados["fonte_data"] == "2026-12-13"
    assert "estimativa" in dados["aviso_estimativa"].lower()


def test_busca_sem_acento():
    dados = _json(t.jornada_buscar_regra(BuscaArgs(termo="licenca-paternidade")))
    assert dados["encontrados"] >= 1


def test_busca_categoria():
    dados = _json(t.jornada_buscar_regra(BuscaArgs(termo="dezembro", categoria="esocial")))
    assert all(r["categoria"] == "esocial" for r in dados["registros"])


def test_busca_vazia_nao_quebra():
    dados = _json(t.jornada_buscar_regra(BuscaArgs(termo="xyzzy-inexistente")))
    assert dados["encontrados"] == 0


def test_a_verificar_fora_da_busca():
    dados = _json(t.jornada_buscar_regra(BuscaArgs(termo="a verificar", limite=20)))
    assert all(r["status"] == "confirmada_na_pauta" for r in dados["registros"])


@pytest.mark.parametrize(
    ("tema", "antes", "depois", "fase_antes", "fase_depois"),
    [
        ("jornada_42h", "2026-12-15", "2026-12-16", "antes_da_vigencia", "a_partir_da_vigencia"),
        ("folgas_2", "2026-12-15", "2026-12-16", "antes_da_vigencia", "a_partir_da_vigencia"),
        ("licenca_paternidade", "2026-12-31", "2027-01-01", "antes_da_vigencia", "a_partir_da_vigencia"),
    ],
)
def test_regra_na_data_antes_depois(tema, antes, depois, fase_antes, fase_depois):
    assert regra_na_data(tema, date.fromisoformat(antes))["fase"] == fase_antes
    resultado = regra_na_data(tema, date.fromisoformat(depois))
    assert resultado["fase"] == fase_depois
    assert resultado["antes"] != resultado["depois"]


@pytest.mark.parametrize("tema", ["ferias_coletivas", "esocial"])
def test_tema_sem_dia_exato(tema):
    resultado = regra_na_data(tema, date(2026, 12, 10))
    assert resultado["vigencia_inicio"] is None
    assert resultado["fase"] == "sem_dia_exato_na_pauta"


def test_regra_na_data_tool_com_fontes():
    dados = _json(t.jornada_regra_na_data(RegraNaDataArgs(tema="jornada_42h", data=date(2026, 12, 16))))
    assert dados["regra_na_data_estimada"] == "42 horas semanais."
    assert dados["fontes"] and dados["versao_base"] == "2026.12.15"


def test_prazos_marcos_e_proximo():
    resultado = prazos(date(2026, 12, 15))
    assert resultado["proximo_marco"]["data"] == "2026-12-16"
    assert [m["data"] for m in resultado["marcos"]] == ["2026-12-01", "2026-12-16", "2027-01-01"]


def test_prazos_tool():
    dados = _json(t.jornada_prazos(PrazosArgs(data_referencia=date(2026, 12, 15))))
    assert dados["proximo_marco"]["dias_a_partir_da_referencia"] == 1


def test_calendario_periodo():
    resultado = calendario(date(2026, 12, 1), date(2026, 12, 31))
    assert resultado["total"] == 2
    assert calendario(date(2027, 2, 1), date(2027, 2, 28))["total"] == 0


def test_calendario_tool():
    dados = _json(t.jornada_calendario(CalendarioArgs(inicio=date(2026, 12, 1), fim=date(2027, 1, 31))))
    assert dados["total"] == 3


@pytest.mark.parametrize("tema", ["jornada_42h", "folgas_2", "licenca_paternidade", "ferias_coletivas", "esocial"])
def test_comparar_vigencia(tema):
    resultado = comparar_vigencia(tema)
    assert resultado["antes"] and resultado["depois"]


def test_comparar_tool():
    dados = _json(t.jornada_comparar_vigencia(CompararArgs(tema="licenca_paternidade")))
    assert dados["vigencia_inicio"] == "2027-01-01"
    assert dados["depois"] == "10 dias."


@pytest.mark.parametrize("perfil", ["trabalhador", "pme", "rh_dp"])
def test_checklist_todos_os_perfis(perfil):
    dados = _json(t.jornada_checklist(ChecklistArgs(perfil=perfil)))
    assert dados["itens"]
    assert all(i["fonte_data"] for i in dados["itens"])


def test_estimativa_apos_vigencia():
    resultado = estimativa_semana(44, 1, date(2026, 12, 21))
    assert resultado["excedente_horas_estimado"] == 2
    assert resultado["deficit_folgas_estimado"] == 1


def test_estimativa_antes_da_vigencia_nao_afirma():
    resultado = estimativa_semana(44, 1, date(2026, 12, 15))
    assert resultado["referencia_aplicavel_na_data"] is False
    assert resultado["excedente_horas_estimado"] is None


def test_estimativa_dentro_da_referencia():
    resultado = estimativa_semana(40, 2, date(2026, 12, 21))
    assert resultado["excedente_horas_estimado"] == 0
    assert resultado["deficit_folgas_estimado"] == 0


def test_estimativa_tool():
    dados = _json(
        t.jornada_estimativa_semana(
            EstimativaArgs(horas_semana=44, folgas_semana=1, data_referencia=date(2026, 12, 21))
        )
    )
    assert dados["excedente_horas_estimado"] == 2
    assert "não afirma hora extra" in dados["natureza"]


def test_base_info_rotula_a_verificar():
    dados = _json(t.jornada_base_info())
    assert dados["confirmadas_na_pauta"] == 13
    assert len(dados["a_verificar_nao_e_fato"]) == 3


def test_rate_limit():
    for _ in range(120):
        t.jornada_base_info()
    assert "Limite" in t.jornada_base_info()
