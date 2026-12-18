# jornada-mcp — Regras trabalhistas que mudam em sequência, para agentes de IA

> **O problema:** as regras trabalhistas mudam em sequência — **42 horas semanais e 2 folgas em 16/12/2026**, férias coletivas e eSocial em dezembro, **licença-paternidade de 10 dias em 01/01/2027** — e o agente que aconselha trabalhador e PME responde com a regra velha, sem separar a data do fato.
>
> **A solução:** um servidor MCP (Python) com as regras como **base versionada**, vigência **antes/depois** de cada mudança e **fonte, data e aviso de estimativa em cada resposta**, em pt-BR. Os dados vêm só da pauta aprovada do lote 15/12/2026; nenhum artigo ou fonte oficial foi inventado. Item sem confirmação fica `a_verificar` e fora das respostas como fato.

[![CI](https://github.com/ManoelVictorD/jornada-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/ManoelVictorD/jornada-mcp/actions/workflows/ci.yml)
[![Secret scan](https://github.com/ManoelVictorD/jornada-mcp/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/ManoelVictorD/jornada-mcp/actions/workflows/secret-scan.yml)
[![ZAP DAST](https://github.com/ManoelVictorD/jornada-mcp/actions/workflows/zap.yml/badge.svg)](https://github.com/ManoelVictorD/jornada-mcp/actions/workflows/zap.yml)
[![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)](LICENSE)

Demo: **https://manoelvictord.github.io/jornada-mcp/** — catálogo das ferramentas, explorador da base, regra na data e estimativa da semana.

## As viradas

| Data | O que muda (pauta aprovada) |
|---|---|
| dezembro/2026 | Férias coletivas e eSocial entram no gargalo do mês (sem dia exato na pauta). |
| **16/12/2026** | Jornada de **42 horas semanais** e **2 folgas**. Antes: regra anterior. |
| **01/01/2027** | Licença-paternidade de **10 dias**. Antes: regra anterior. |

## As 8 ferramentas

| Tool | O que faz |
|---|---|
| `jornada_buscar_regra` | Busca na base (só itens da pauta), com filtro por categoria. |
| `jornada_regra_na_data` | Qual regra vale numa data, separando antes e depois da vigência. |
| `jornada_prazos` | Calendário de marcos (dez/2026 a jan/2027) com contagem de dias. |
| `jornada_calendario` | Marcos dentro de um período de até 366 dias. |
| `jornada_comparar_vigencia` | Antes e depois de um tema, lado a lado. |
| `jornada_checklist` | Checklist por perfil: trabalhador, PME, RH/DP. |
| `jornada_estimativa_semana` | Estimativa aritmética da semana contra 42h e 2 folgas. |
| `jornada_base_info` | Versão, fontes, diff e itens `a_verificar` (rotulados — não são fato). Use antes de responder. |

**Nenhuma tool aceita dado pessoal** — não há campo para CPF, nome, empresa ou matrícula, por desenho (testado).

## Instalação e conexão

```bash
pip install -e .          # a partir do código (só instalação editável é suportada: a base vive em data/ na árvore do repositório)
python -m jornada_mcp     # stdio (padrão)
python -m jornada_mcp --transport sse --port 8000
python -m jornada_mcp --transport streamable-http --port 8000
```

Cliente MCP (stdio):

```json
{
  "mcpServers": {
    "jornada-mcp": {
      "command": "python",
      "args": ["-m", "jornada_mcp"],
      "cwd": "<caminho do repositório>"
    }
  }
}
```

Cliente MCP via HTTP (Streamable HTTP em localhost): `http://127.0.0.1:8000/mcp`.

### Exemplo

> "Minha escala de 21/12 tem 44 horas e 1 folga. Está dentro da regra nova?"

O agente chama `jornada_estimativa_semana(horas_semana=44, folgas_semana=1, data_referencia="2026-12-21")` e `jornada_regra_na_data` — e responde com fonte e data: excedente estimado de 2h e déficit de 1 folga contra a referência de 42h/2 folgas vigente desde 16/12/2026, como estimativa a confirmar na fonte oficial.

## A base — versionada e com procedência

[`data/`](data/README.md): 16 itens na versão `2026.12.15` — **13 confirmados na pauta** (fonte + data em cada um) e **3 `a_verificar`** (prazos de férias coletivas, eventos/prazos do eSocial e transição da licença-paternidade — não registrados na pauta, fora das respostas como fato).

Fonte única desta versão: pauta aprovada do lote GitHub 15/12/2026, registro de 13/12/2026. Atualização: `python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."`, depois `check_data.py` + `sync_demo_data.py` + testes.

Matriz de testes por camada: [`docs/MATRIZ-TESTES.md`](docs/MATRIZ-TESTES.md).

## Limites

- **Não é consultoria trabalhista** nem substitui a fonte oficial vigente, o RH/DP ou um profissional da área.
- A base é **curada e versionada**, não tempo real: confira `jornada_base_info`, a fonte e a data de cada item.
- Toda resposta é **estimativa** a partir da pauta; a estimativa da semana é aritmética e não afirma hora extra, adicional ou direito.
- Férias coletivas e eSocial entram só como temas de dezembro: prazos e eventos são `a_verificar`.
- O transporte HTTP/SSE escuta **só em localhost**; expor na rede exige proxy com autenticação.

## Segurança

Só dado público curado — sem conta, sem dado pessoal (ver [`THREAT-MODEL.md`](THREAT-MODEL.md)):

- **Canary token (A49):** tripwire de detecção ainda **não plantada**: em 15/12/2026 a rota web do canarytokens.org (formulário do site e rota alternativa) foi bloqueada pela política de aprovação de upload do ambiente antes de gerar token — nenhuma URL canary foi acessada e nenhuma URL falsa foi plantada. Plantar o token (tipo web bug, alerta para o e-mail de monitoramento do mantenedor) e a trava de CI correspondente na primeira geração bem-sucedida.

Ver [`SECURITY.md`](SECURITY.md) para reportar vulnerabilidades e [`INCIDENT-RESPONSE.md`](INCIDENT-RESPONSE.md) para o plano de resposta.

## Desenvolvimento

```bash
python -m venv .venv && source .venv/bin/activate
pip install --require-hashes -r requirements-dev.lock && pip install --no-deps --no-build-isolation -e .
pytest -q                        # testes incl. E2E MCP real (stdio + Streamable HTTP)
ruff check src tests fuzz scripts && ruff format --check src tests fuzz scripts
python scripts/check_data.py && python scripts/sync_demo_data.py --check
python scripts/check_console.py  # console 0 mensagens (A39)
```

## Próximos passos / Roadmap

- Plantar o canário A49 + trava de CI quando a geração for liberada.
- Substituir a fonte única (pauta) por fontes oficiais datadas, item a item, mantendo `a_verificar` até confirmar.
- Fechar os 3 itens `a_verificar` com fonte oficial.

## Licença

MIT — ver [LICENSE](LICENSE).

## Canary token (A49)

Tripwire de deteccao plantado neste repositorio (URL unica no README e no
THREAT-MODEL). Nunca acessar para testar — acessar dispara o alarme.

https://canarytokens.com/about/0lbvaxoajxxi9smzkm20hg1kf/post.jsp

## Como usar

```bash
python3 -m pip install -r requirements.txt  # quando houver
```

Testes: rode a suíte do repositório antes de qualquer mudança (comando no `package.json`/CI). Contribuição: veja `CONTRIBUTING.md`.
