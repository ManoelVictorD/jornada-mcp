"""Store da base versionada das regras trabalhistas em mudança.

Somente leitura. Os dados vêm SÓ da pauta aprovada do lote 15/12/2026:
42h e 2 folgas em 16/12/2026, licença-paternidade de 10 dias em
01/01/2027, férias coletivas e eSocial em dezembro. Nenhum artigo ou
fonte oficial foi inventado; toda resposta é estimativa a confirmar.
Item `a_verificar` nunca entra em resposta como fato.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from datetime import date
from pathlib import Path

from .sanitize import sanitize_text

MAX_RESPONSE_BYTES = 1_000_000
CATEGORIAS_VALIDAS = {
    "jornada",
    "folgas",
    "licenca_paternidade",
    "ferias_coletivas",
    "esocial",
    "calendario",
    "estimativa",
}
STATUS_VALIDOS = {"confirmada_na_pauta", "a_verificar"}

# Marcos só da pauta. Dezembro sem dia exato vira marco de mês (dia 01
# apenas para ordenar o calendário), rotulado como mês — não é prazo.
MARCOS: list[dict] = [
    {
        "data": "2026-12-01",
        "rotulo_data": "dezembro/2026 (mês, sem dia exato na pauta)",
        "fato": "Férias coletivas e eSocial entram no gargalo de dezembro.",
        "id": "ferias-coletivas-dezembro",
    },
    {
        "data": "2026-12-16",
        "rotulo_data": "16/12/2026",
        "fato": "Jornada de 42 horas semanais e 2 folgas passam a valer (pauta aprovada).",
        "id": "jornada-42h-2026-12-16",
    },
    {
        "data": "2027-01-01",
        "rotulo_data": "01/01/2027",
        "fato": "Licença-paternidade de 10 dias passa a valer (pauta aprovada).",
        "id": "licenca-paternidade-10-dias-2027",
    },
]

TEMAS: dict[str, dict] = {
    "jornada_42h": {
        "rotulo": "Jornada de 42 horas semanais",
        "vigencia_inicio": "2026-12-16",
        "antes": "Regra anterior à mudança (valor não registrado nesta base).",
        "depois": "42 horas semanais.",
        "ids": ["jornada-42h-2026-12-16", "antes-depois-16-12", "escala-conferir-42h"],
    },
    "folgas_2": {
        "rotulo": "2 folgas",
        "vigencia_inicio": "2026-12-16",
        "antes": "Regra anterior à mudança (distribuição não registrada nesta base).",
        "depois": "2 folgas.",
        "ids": ["folgas-2-2026-12-16", "antes-depois-16-12", "escala-conferir-folgas"],
    },
    "licenca_paternidade": {
        "rotulo": "Licença-paternidade de 10 dias",
        "vigencia_inicio": "2027-01-01",
        "antes": "Regra anterior à mudança (duração não registrada nesta base).",
        "depois": "10 dias.",
        "ids": ["licenca-paternidade-10-dias-2027", "antes-depois-01-01-2027"],
    },
    "ferias_coletivas": {
        "rotulo": "Férias coletivas em dezembro",
        "vigencia_inicio": None,
        "antes": "A pauta não registra regra anterior nem prazos.",
        "depois": "Tema de dezembro; prazos a verificar na fonte oficial.",
        "ids": ["ferias-coletivas-dezembro", "pme-planejar-dezembro"],
    },
    "esocial": {
        "rotulo": "eSocial em dezembro",
        "vigencia_inicio": None,
        "antes": "A pauta não registra regra anterior nem eventos.",
        "depois": "Tema de dezembro; eventos e prazos a verificar na fonte oficial.",
        "ids": ["esocial-dezembro", "pme-planejar-dezembro"],
    },
}

CHECKLISTS: dict[str, dict] = {
    "trabalhador": {
        "rotulo": "Trabalhador",
        "itens": [
            "trabalhador-conferir",
            "antes-depois-16-12",
            "antes-depois-01-01-2027",
            "estimativa-nao-e-fato",
        ],
        "nota": "Confira a data do fato antes da regra: 15/12, 16/12 e 01/01 têm respostas diferentes.",
    },
    "pme": {
        "rotulo": "PME (pequena e média empresa)",
        "itens": [
            "pme-planejar-dezembro",
            "jornada-42h-2026-12-16",
            "folgas-2-2026-12-16",
            "ferias-coletivas-dezembro",
            "esocial-dezembro",
            "licenca-paternidade-10-dias-2027",
        ],
        "nota": "Dezembro concentra a virada; janeiro traz a licença. Não aplique regra nova antes da vigência.",
    },
    "rh_dp": {
        "rotulo": "RH / Departamento Pessoal",
        "itens": [
            "sequencia-de-mudancas",
            "escala-conferir-42h",
            "escala-conferir-folgas",
            "ferias-coletivas-dezembro",
            "esocial-dezembro",
            "estimativa-nao-e-fato",
        ],
        "nota": "Separe a semana que cruza 16/12 e confirme prazos de férias/eSocial na fonte oficial.",
    },
}


def _data_dir() -> Path:
    return Path(__file__).resolve().parent.parent.parent / "data"


def _norm(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()


def validar_registro(registro: dict) -> list[str]:
    if not isinstance(registro, dict):
        return ["registro não é um objeto JSON"]
    rid = registro.get("id", "?")
    problemas: list[str] = []
    for campo in ("id", "categoria", "titulo", "resumo", "fonte_nome", "fonte_data", "status", "versao"):
        if not registro.get(campo) or not isinstance(registro.get(campo), str):
            problemas.append(f"registro {rid}: campo obrigatório ausente ou inválido: {campo}")
    if registro.get("categoria") not in CATEGORIAS_VALIDAS:
        problemas.append(f"registro {rid}: categoria inválida: {registro.get('categoria')}")
    if registro.get("status") not in STATUS_VALIDOS:
        problemas.append(f"registro {rid}: status inválido: {registro.get('status')}")
    url = str(registro.get("fonte_url", ""))
    if url and not url.startswith("https://"):
        problemas.append(f"registro {rid}: fonte_url deve ser HTTPS")
    for campo_data in ("fonte_data", "vigencia_inicio"):
        valor = registro.get(campo_data)
        if campo_data == "vigencia_inicio" and not valor:
            continue
        try:
            date.fromisoformat(str(valor))
        except ValueError:
            problemas.append(f"registro {rid}: {campo_data} não é data real AAAA-MM-DD: {valor}")
    temas = registro.get("temas")
    if temas is not None and (
        not isinstance(temas, list) or len(temas) > 20
        or any(not isinstance(t, str) or len(t) > 100 for t in temas)
    ):
        problemas.append(f"registro {rid}: temas deve ser lista de até 20 strings curtas")
    for campo_texto in ("antes", "depois", "natureza"):
        valor = registro.get(campo_texto)
        if valor is not None and (not isinstance(valor, str) or len(valor) > 2000):
            problemas.append(f"registro {rid}: {campo_texto} deve ser string de até 2000 caracteres")
    return problemas


def validar_snapshot(dados: dict) -> list[str]:
    problemas: list[str] = []
    if dados.get("formato") != "jornada-mcp-base/1":
        problemas.append(f"formato desconhecido: {dados.get('formato')}")
    if not dados.get("versao"):
        problemas.append("base sem versao")
    registros = dados.get("registros")
    if not isinstance(registros, list) or not registros:
        return problemas + ["base sem registros"]
    ids = [r.get("id") for r in registros if isinstance(r, dict)]
    if len(ids) != len(set(ids)):
        problemas.append("ids duplicados na base")
    for registro in registros:
        problemas.extend(validar_registro(registro))
    confirmados = {r["id"] for r in registros if isinstance(r, dict) and r.get("status") == "confirmada_na_pauta"}
    for perfil, cl in CHECKLISTS.items():
        for item in cl["itens"]:
            if item not in confirmados:
                problemas.append(f"checklist {perfil}: item não confirmado/inexistente: {item}")
    for marco in MARCOS:
        if marco["id"] not in confirmados:
            problemas.append(f"marco {marco['data']}: registro não confirmado/inexistente: {marco['id']}")
    for tema, dados_tema in TEMAS.items():
        for item in dados_tema["ids"]:
            if item not in confirmados:
                problemas.append(f"tema {tema}: item não confirmado/inexistente: {item}")
    return problemas


def hash_registro(registro: dict) -> str:
    return hashlib.sha256(
        json.dumps(registro, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def verificar_hashes(dados: dict, meta: dict) -> list[str]:
    """Os hashes do meta são detecção de adulteração de verdade, não enfeite."""
    hashes = meta.get("hashes")
    if not isinstance(hashes, dict) or not hashes:
        return ["meta sem hashes dos registros"]
    problemas = []
    registros = {r["id"]: r for r in dados.get("registros", []) if isinstance(r, dict) and "id" in r}
    for rid, esperado in hashes.items():
        if rid not in registros:
            problemas.append(f"hash de registro inexistente na base: {rid}")
        elif hash_registro(registros[rid]) != esperado:
            problemas.append(f"hash divergente (base adulterada ou meta desatualizado): {rid}")
    for rid in registros:
        if rid not in hashes:
            problemas.append(f"registro sem hash no meta: {rid}")
    return problemas


class SnapshotStore:
    def __init__(self, data_dir: Path | None = None) -> None:
        self.data_dir = data_dir or _data_dir()
        with open(self.data_dir / "snapshot.json", encoding="utf-8") as f:
            self.dados: dict = json.load(f)
        with open(self.data_dir / "snapshot.meta.json", encoding="utf-8") as f:
            self.meta: dict = json.load(f)
        problemas = validar_snapshot(self.dados)
        problemas.extend(verificar_hashes(self.dados, self.meta))
        if problemas:
            raise ValueError("base inválida: " + "; ".join(problemas))
        self.registros: list[dict] = self.dados["registros"]
        self.confirmados = [r for r in self.registros if r["status"] == "confirmada_na_pauta"]
        self.a_verificar = [r for r in self.registros if r["status"] == "a_verificar"]
        self._por_id = {r["id"]: r for r in self.confirmados}

    def buscar(self, termo: str, categoria: str | None = None, limite: int = 10) -> list[dict]:
        termo_norm = _norm(termo.strip())
        achados = []
        for r in self.confirmados:
            if categoria and r["categoria"] != categoria:
                continue
            hay = _norm(" ".join([r["titulo"], r["resumo"], r["fonte_nome"], " ".join(r.get("temas", []))]))
            if termo_norm in hay:
                achados.append(r)
        return achados[:limite]

    def por_categoria(self, categoria: str) -> list[dict]:
        return [r for r in self.confirmados if r["categoria"] == categoria]

    def por_id(self, rid: str) -> dict | None:
        return self._por_id.get(rid)

    def checklist(self, perfil: str) -> dict | None:
        cl = CHECKLISTS.get(perfil)
        if cl is None:
            return None
        return {
            "perfil": perfil,
            "rotulo": cl["rotulo"],
            "nota": cl["nota"],
            "itens": [resumir_registro(self._por_id[i]) for i in cl["itens"]],
        }

    def info(self) -> dict:
        # Todo texto da base/meta passa por sanitize_text, como no resto da
        # saída: base adulterada com linha-instrução não chega crua ao modelo.
        def limpo(valor):
            if isinstance(valor, str):
                return sanitize_text(valor)
            if isinstance(valor, list):
                return [limpo(v) for v in valor]
            if isinstance(valor, dict):
                return {k: limpo(v) for k, v in valor.items()}
            return valor

        return {
            "versao": limpo(self.dados.get("versao")),
            "gerado_em": limpo(self.dados.get("gerado_em")),
            "formato": limpo(self.dados.get("formato")),
            "total_registros": len(self.registros),
            "confirmadas_na_pauta": len(self.confirmados),
            "por_categoria": limpo(self.meta.get("por_categoria", {})),
            "fontes": limpo(self.meta.get("fontes", [])),
            "diff": limpo(self.meta.get("diff", {})),
            "a_verificar_nao_e_fato": [
                {"id": limpo(r["id"]), "titulo": limpo(r["titulo"]), "motivo": limpo(r["resumo"])}
                for r in self.a_verificar
            ],
            "aviso": limpo(self.dados.get("aviso")),
        }


def prazos(data_referencia: date) -> dict:
    marcos = []
    for m in MARCOS:
        d = date.fromisoformat(m["data"])
        marcos.append(
            {
                **m,
                "dias_a_partir_da_referencia": (d - data_referencia).days,
                "situacao": "vencido" if d < data_referencia else "hoje" if d == data_referencia else "futuro",
            }
        )
    proximos = [m for m in marcos if m["dias_a_partir_da_referencia"] >= 0]
    return {
        "data_referencia": data_referencia.isoformat(),
        "proximo_marco": proximos[0] if proximos else None,
        "marcos": marcos,
    }


def calendario(inicio: date, fim: date) -> dict:
    dentro = [m for m in MARCOS if inicio <= date.fromisoformat(m["data"]) <= fim]
    return {"inicio": inicio.isoformat(), "fim": fim.isoformat(), "marcos_no_periodo": dentro, "total": len(dentro)}


def regra_na_data(tema: str, data: date) -> dict:
    t = TEMAS[tema]
    vig = t["vigencia_inicio"]
    if vig is None:
        fase, vigente = "sem_dia_exato_na_pauta", t["depois"]
    elif data < date.fromisoformat(vig):
        fase, vigente = "antes_da_vigencia", t["antes"]
    else:
        fase, vigente = "a_partir_da_vigencia", t["depois"]
    return {
        "tema": tema,
        "rotulo": t["rotulo"],
        "data_consultada": data.isoformat(),
        "vigencia_inicio": vig,
        "fase": fase,
        "regra_na_data_estimada": vigente,
        "antes": t["antes"],
        "depois": t["depois"],
    }


def comparar_vigencia(tema: str) -> dict:
    t = TEMAS[tema]
    return {
        "tema": tema,
        "rotulo": t["rotulo"],
        "vigencia_inicio": t["vigencia_inicio"],
        "antes": t["antes"],
        "depois": t["depois"],
        "leitura": "Separe o fato pela data: antes da vigência vale a regra anterior; dela em diante, a nova.",
    }


def estimativa_semana(horas_semana: float, folgas_semana: int, data_referencia: date) -> dict:
    """Aritmética simples contra 42h/2 folgas — estimativa, não conclusão."""
    vig = date(2026, 12, 16)
    aplicavel = data_referencia >= vig
    excedente = round(max(horas_semana - 42, 0.0), 2)
    deficit_folgas = max(2 - folgas_semana, 0)
    return {
        "data_referencia": data_referencia.isoformat(),
        "vigencia_42h_2_folgas": vig.isoformat(),
        "referencia_aplicavel_na_data": aplicavel,
        "horas_semana_informadas": horas_semana,
        "folgas_semana_informadas": folgas_semana,
        "referencia_horas": 42,
        "referencia_folgas": 2,
        "excedente_horas_estimado": excedente if aplicavel else None,
        "deficit_folgas_estimado": deficit_folgas if aplicavel else None,
        "leitura": (
            "Na data consultada a referência de 42h/2 folgas já vale na pauta; excedente ou déficit é sinal "
            "para revisar a escala."
            if aplicavel
            else "Na data consultada a referência de 42h/2 folgas ainda não vale na pauta (vigência 16/12/2026); "
            "nenhum excedente é afirmado."
        ),
        "natureza": "estimativa aritmética sobre valores informados — não afirma hora extra, adicional ou direito.",
    }


def resumir_registro(registro: dict) -> dict:
    out = {}
    campos = (
        "id",
        "categoria",
        "titulo",
        "resumo",
        "temas",
        "vigencia_inicio",
        "antes",
        "depois",
        "fonte_nome",
        "fonte_data",
        "status",
        "versao",
        "natureza",
    )
    for campo in campos:
        if campo in registro and registro[campo] not in (None, "", [], {}):
            valor = registro[campo]
            out[campo] = sanitize_text(valor) if isinstance(valor, str) else valor
    return out


def cortar_resposta(texto: str) -> str:
    encoded = texto.encode("utf-8")
    if len(encoded) <= MAX_RESPONSE_BYTES:
        return texto
    return encoded[:MAX_RESPONSE_BYTES].decode("utf-8", errors="ignore") + "\n\n[resposta cortada no teto de 1 MB (M3)]"
