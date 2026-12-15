"""Validação de entrada de cada tool (baseline M1).

Nenhum argumento chega à lógica sem Pydantic. Nenhuma tool aceita dado
pessoal (CPF, nome, empresa, matrícula): só termo, categoria, tema, data,
perfil e números agregados da estimativa — por desenho.
"""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

MAX_TEXTO = 200
MAX_LIMITE = 20

Categoria = Literal[
    "jornada", "folgas", "licenca_paternidade", "ferias_coletivas", "esocial", "calendario", "estimativa"
]
Tema = Literal["jornada_42h", "folgas_2", "licenca_paternidade", "ferias_coletivas", "esocial"]
Perfil = Literal["trabalhador", "pme", "rh_dp"]


def _sem_controle(v: str) -> str:
    v = v.strip()
    if not v:
        raise ValueError("não pode ser vazio")
    if any(ord(c) < 32 and c not in ("\t",) for c in v):
        raise ValueError("contém caracteres de controle")
    return v


def _faixa(v: date | None) -> date | None:
    if v is not None and not (date(2025, 1, 1) <= v <= date(2030, 12, 31)):
        raise ValueError("data fora da faixa 2025–2030")
    return v


class BuscaArgs(BaseModel):
    termo: str = Field(min_length=1, max_length=MAX_TEXTO)
    categoria: Categoria | None = None
    limite: int = Field(default=10, ge=1, le=MAX_LIMITE)

    @field_validator("termo")
    @classmethod
    def _termo(cls, v: str) -> str:
        return _sem_controle(v)


class RegraNaDataArgs(BaseModel):
    tema: Tema
    data: date

    @field_validator("data")
    @classmethod
    def _data(cls, v: date) -> date:
        return _faixa(v)  # type: ignore[return-value]


class PrazosArgs(BaseModel):
    data_referencia: date | None = None

    @field_validator("data_referencia")
    @classmethod
    def _data(cls, v: date | None) -> date | None:
        return _faixa(v)


class CalendarioArgs(BaseModel):
    inicio: date
    fim: date

    @field_validator("inicio", "fim")
    @classmethod
    def _datas(cls, v: date) -> date:
        return _faixa(v)  # type: ignore[return-value]

    @model_validator(mode="after")
    def _ordem(self) -> CalendarioArgs:
        if self.fim < self.inicio:
            raise ValueError("fim deve ser maior ou igual ao início")
        if (self.fim - self.inicio).days > 366:
            raise ValueError("período máximo de 366 dias")
        return self


class CompararArgs(BaseModel):
    tema: Tema


class ChecklistArgs(BaseModel):
    perfil: Perfil


class EstimativaArgs(BaseModel):
    horas_semana: float = Field(ge=0, le=168)
    folgas_semana: int = Field(ge=0, le=7)
    data_referencia: date | None = None

    @field_validator("data_referencia")
    @classmethod
    def _data(cls, v: date | None) -> date | None:
        return _faixa(v)
