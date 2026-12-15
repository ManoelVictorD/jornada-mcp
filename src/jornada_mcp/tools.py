"""Implementações das tools MCP (lógica pura, sem acoplamento ao protocolo).

Validação (M1) chega pronta; aqui valem rate limit (M2), teto de resposta
(M3) e saída marcada como dado/sanitizada (M4). Toda resposta carrega
fonte, data, versão e aviso de estimativa. Nenhuma tool coleta dado pessoal.
"""

from __future__ import annotations

import json
from datetime import date

from .rate_limit import LIMITER, RateLimitError
from .sanitize import sanitize_text, wrap_dados
from .snapshot import (
    TEMAS,
    SnapshotStore,
    calendario,
    comparar_vigencia,
    cortar_resposta,
    estimativa_semana,
    prazos,
    regra_na_data,
    resumir_registro,
)
from .validation import (
    BuscaArgs,
    CalendarioArgs,
    ChecklistArgs,
    CompararArgs,
    EstimativaArgs,
    PrazosArgs,
    RegraNaDataArgs,
)

_STORE: SnapshotStore | None = None
AVISO = (
    "Estimativa a partir da pauta aprovada do lote 15/12/2026 (13/12/2026), sem artigo nem fonte oficial "
    "acrescentados — não é consultoria trabalhista. Confirme na fonte oficial vigente antes de decidir."
)
FONTE = {"fonte_nome": "Pauta aprovada do lote GitHub 15/12/2026 (registro de 13/12/2026)", "fonte_data": "2026-12-13"}


def get_store() -> SnapshotStore:
    global _STORE
    if _STORE is None:
        _STORE = SnapshotStore()
    return _STORE


def _erro(tool: str, mensagem: str) -> str:
    payload = {"tool": tool, "erro": sanitize_text(mensagem), **FONTE}
    return wrap_dados(json.dumps(payload, ensure_ascii=False, indent=2))


def _ok(tool: str, payload: dict) -> str:
    store = get_store()
    texto = json.dumps(
        {"tool": tool, "versao_base": store.dados.get("versao"), **FONTE, "aviso_estimativa": AVISO, **payload},
        ensure_ascii=False,
        indent=2,
    )
    return wrap_dados(cortar_resposta(texto))


def _gate(tool: str) -> str | None:
    try:
        LIMITER.check(tool)
    except RateLimitError as e:
        return _erro(tool, str(e))
    return None


def _fontes(store: SnapshotStore, ids: list[str]) -> list[dict]:
    out = []
    for i in ids:
        registro = store.por_id(i)
        if registro:
            out.append(resumir_registro(registro))
    return out


def jornada_buscar_regra(args: BuscaArgs) -> str:
    if erro := _gate("jornada_buscar_regra"):
        return erro
    store = get_store()
    achados = store.buscar(args.termo, categoria=args.categoria, limite=args.limite)
    return _ok(
        "jornada_buscar_regra",
        {
            "termo": sanitize_text(args.termo),
            "categoria": args.categoria,
            "encontrados": len(achados),
            "registros": [resumir_registro(r) for r in achados],
        },
    )


def jornada_regra_na_data(args: RegraNaDataArgs) -> str:
    if erro := _gate("jornada_regra_na_data"):
        return erro
    store = get_store()
    return _ok(
        "jornada_regra_na_data",
        {**regra_na_data(args.tema, args.data), "fontes": _fontes(store, TEMAS[args.tema]["ids"])},
    )


def jornada_prazos(args: PrazosArgs) -> str:
    if erro := _gate("jornada_prazos"):
        return erro
    store = get_store()
    ref = args.data_referencia or date.today()
    resultado = prazos(ref)
    return _ok(
        "jornada_prazos",
        {**resultado, "fontes": _fontes(store, [m["id"] for m in resultado["marcos"]])},
    )


def jornada_calendario(args: CalendarioArgs) -> str:
    if erro := _gate("jornada_calendario"):
        return erro
    store = get_store()
    cal = calendario(args.inicio, args.fim)
    return _ok(
        "jornada_calendario",
        {**cal, "fontes": _fontes(store, [m["id"] for m in cal["marcos_no_periodo"]])},
    )


def jornada_comparar_vigencia(args: CompararArgs) -> str:
    if erro := _gate("jornada_comparar_vigencia"):
        return erro
    store = get_store()
    return _ok(
        "jornada_comparar_vigencia",
        {**comparar_vigencia(args.tema), "fontes": _fontes(store, TEMAS[args.tema]["ids"])},
    )


def jornada_checklist(args: ChecklistArgs) -> str:
    if erro := _gate("jornada_checklist"):
        return erro
    store = get_store()
    cl = store.checklist(args.perfil)
    if cl is None:
        return _erro("jornada_checklist", "perfil desconhecido")
    return _ok("jornada_checklist", cl)


def jornada_estimativa_semana(args: EstimativaArgs) -> str:
    if erro := _gate("jornada_estimativa_semana"):
        return erro
    store = get_store()
    ref = args.data_referencia or date.today()
    return _ok(
        "jornada_estimativa_semana",
        {
            **estimativa_semana(args.horas_semana, args.folgas_semana, ref),
            "fontes": _fontes(store, ["jornada-42h-2026-12-16", "folgas-2-2026-12-16", "estimativa-nao-e-fato"]),
        },
    )


def jornada_base_info() -> str:
    if erro := _gate("jornada_base_info"):
        return erro
    return _ok("jornada_base_info", get_store().info())
