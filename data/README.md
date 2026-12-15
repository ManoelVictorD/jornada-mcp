# Base de conhecimento — jornada-mcp

Base versionada das regras trabalhistas em mudança, montada **só** a partir da pauta aprovada do lote 15/12/2026: 42h e 2 folgas em 16/12/2026, licença-paternidade de 10 dias em 01/01/2027, férias coletivas e eSocial em dezembro. Nenhum artigo ou fonte oficial foi inventado.

## Regras da base

- Todo item carrega `fonte_nome`, `fonte_data`, `versao` e `natureza` (estimativa a confirmar na fonte oficial).
- Item com vigência carrega `vigencia_inicio`, `antes` e `depois`.
- `a_verificar` nunca entra em resposta como fato; só aparece rotulado em `jornada_base_info`.
- Dezembro sem dia exato (férias coletivas/eSocial) é marco de mês, não prazo.

## Fontes desta versão (2026.12.15)

- Pauta aprovada do lote GitHub 15/12/2026 — registro de 13/12/2026 (fonte única; sem URL oficial acrescentada).

## Atualizar

Edite `snapshot.json` (fonte + data por item; sem confirmação, `a_verificar`), rode `python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."`, depois `check_data.py` + `sync_demo_data.py` + testes.
