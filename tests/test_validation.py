"""Testes de validação de argumentos (M1) e ausência de dado pessoal."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from jornada_mcp.validation import (
    BuscaArgs,
    CalendarioArgs,
    ChecklistArgs,
    CompararArgs,
    EstimativaArgs,
    PrazosArgs,
    RegraNaDataArgs,
)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"termo": ""},
        {"termo": "x" * 201},
        {"termo": "ok", "categoria": "inexistente"},
        {"termo": "ok", "limite": 0},
        {"termo": "ok", "limite": 21},
        {"termo": "a\x00b"},
    ],
)
def test_busca_invalida(kwargs):
    with pytest.raises(ValidationError):
        BuscaArgs(**kwargs)


@pytest.mark.parametrize("perfil", ["", "empresa", "mei", "TRABALHADOR"])
def test_checklist_invalido(perfil):
    with pytest.raises(ValidationError):
        ChecklistArgs(perfil=perfil)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"tema": "jornada", "data": "2026-12-16"},
        {"tema": "jornada_42h", "data": "16/12/2026"},
        {"tema": "jornada_42h", "data": "2020-01-01"},
    ],
)
def test_regra_na_data_invalida(kwargs):
    with pytest.raises(ValidationError):
        RegraNaDataArgs(**kwargs)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"inicio": "2026-12-31", "fim": "2026-12-01"},
        {"inicio": "2026-01-01", "fim": "2027-12-31"},
        {"inicio": "x", "fim": "2026-12-01"},
    ],
)
def test_calendario_invalido(kwargs):
    with pytest.raises(ValidationError):
        CalendarioArgs(**kwargs)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"horas_semana": -1, "folgas_semana": 2},
        {"horas_semana": 169, "folgas_semana": 2},
        {"horas_semana": 42, "folgas_semana": -1},
        {"horas_semana": 42, "folgas_semana": 8},
    ],
)
def test_estimativa_invalida(kwargs):
    with pytest.raises(ValidationError):
        EstimativaArgs(**kwargs)


@pytest.mark.parametrize("data", ["2020-01-01", "2040-01-01", "ontem"])
def test_prazos_data_invalida(data):
    with pytest.raises(ValidationError):
        PrazosArgs(data_referencia=data)


def test_comparar_invalido():
    with pytest.raises(ValidationError):
        CompararArgs(tema="decimo_terceiro")


def test_sem_campo_para_dado_pessoal():
    modelos = [BuscaArgs, RegraNaDataArgs, PrazosArgs, CalendarioArgs, CompararArgs, ChecklistArgs, EstimativaArgs]
    for modelo in modelos:
        campos = set(modelo.model_fields)
        assert not campos & {"cpf", "nome", "empresa", "matricula", "cnpj", "senha", "email"}
