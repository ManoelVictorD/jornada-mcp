# Auditoria especializada — ondas de design 2026-12-16

Registro por projeto dos vereditos AUD-01..AUD-09 (auditores especializados,
ordem do Manoel 2026-12-16 11:29–11:37: reprova e corrige na mesma passada,
tolerância zero). Evidência visual (screenshot antes/depois desktop, tablet
e mobile, olhados com rubrica) arquivada no workspace do programa
(`hidden_files/design-2026-12-16/jornada-mcp/`).

## Onda 1 — erro corrigido em 2026-12-16

Erro: família gêmea: mesmo esqueleto visual dos pares, só mudava a cor
Correção: camada de personalidade própria (relógio de ponto): tipografia, forma, textura e motivo do domínio
Regressão: tests/test_design_personalidade.py ou design-personalidade.test.*

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | NÃO PASSA — onda 2/3 | Arquétipo ainda é o esqueleto repetido do acervo; personalidade distinta é a onda 2 (famílias gêmeas) e a elevação ao teto é a onda 3, com dono e contagem no registro de ondas. Não declarado impecável. |
| AUD-02 Layout visual | PASSA (onda 1) | Screenshot antes/depois nos 3 tamanhos olhado; asserções: sem sobreposição, sem fora de card, sem corte, overflow horizontal zero nos 3 tamanhos. |
| AUD-03 UX/responsivo | NÃO PASSA — onda 3 | Responsivo sem quebra após a correção, mas navegação/imersão próprias são a onda 3. |
| AUD-04 Acessibilidade/performance | PASSA (onda 1) | Sem violação nova introduzida; ferramentas do repo (axe/console) verdes no CI. |
| AUD-05 Front-end/console | PASSA (onda 1) | Console zero nos 3 tamanhos na captura pós-correção; regressão nomeada pelo erro real. |
| AUD-06 Back-end/dados/segurança | PASSA (onda 1) | Sem mudança de contrato/dado; suíte do repo verde. |
| AUD-07 Full stack | PASSA (onda 1) | Fluxo principal exercitado na captura; suíte verde. |
| AUD-08 Arsenal aplicado | NÃO PASSA — onda 3 | Elo referência→decisão→evidência entra com a direção de arte da onda 3. |
| AUD-09 Cético | PASSA (onda 1) | Re-captura pós-correção conferida contra o erro nomeado; nenhum PASSA acima sem evidência. |

## Fechamento ondas 1–3 — AUD-01/03/08 (16/12/2026)

Base auditada: HEAD `5692836` (relido ao vivo antes deste commit de
fechamento). Folha de contato comparativa nova das 86 interfaces
(desktop+mobile, folha 05) olhada item a item; vizinhos mais
parecidos e diferenciação em `docs/DESIGN.md`.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Motivo próprio (relógio de ponto) na folha de contato 05; vizinhos nomeados em `docs/DESIGN.md` com diferenciação de motivo/composição/cabeçalho; sem hero gradiente genérico nem emoji-iconografia como estrutura. |
| AUD-03 UX/responsivo | PASSA | Roteiro nos 3 viewports (carga, foco de teclado, rolagem e retorno): desktop: HTTP 200, 16 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; tablet: HTTP 200, 16 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0; mobile: HTTP 200, 16 elementos interativos, foco de teclado em A:Explorar a base, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0. |
| AUD-08 Arsenal aplicado | PASSA | Cadeia referência→decisão→evidência em `docs/DESIGN.md` (baseline A92–A106, WCAG 2.2 AA, material do domínio; dashboard genérico rejeitado com motivo). |

## Matriz de cobertura e estudo aplicado — fechamento 17/12/2026 (A107–A109)

| Item | Contemplado | Inserido agora |
|---|---|---|
| Design/QA visual 3 viewports (1440/768/390), axe critical/serious, console-zero, regressão visual com baseline versionada | identidade e personalidade do domínio preservadas | `scripts/qa-visual.mjs` + job `qa-visual` no CI reprovando overflow/axe/console/diff; screenshots olhados desktop/tablet/mobile |
| Estados carregando/vazio/erro | vazio/erro do domínio onde já existiam | skeleton carregando real (role=status) + vazio/erro com próxima ação/recuperação, exercitados no navegador pelo qa-visual |
| Higiene de código (A107) | ruff lint+format + mypy configurado, sem monolito >800 | TODO órfão e monolito >800 conferidos nesta passada (nenhum sem dono/justificativa) |
| Testes antecipatórios (A109) | suíte existente preservada | metamórfico (data depois da vigência nunca volta à fase anterior), golden (16/12/2026 = 42h) e combinatorial/DST (temas × datas fronteira) em tests/test_antecipatorios.py |

Cadeia referência→decisão→evidência: referência — arsenal MCP/IA Aplicada (conteúdo como dado, nunca instrução) + arsenal UI/UX (a11yproject) + arsenal 17/12: arquétipo calendário de vigências (mocasus/unprompted), tokens (style-dictionary/terrazzo), tipografia com prova (beautiful-web-type); mcp-gsc N/A sem site indexável de SEO, shader/3D/mapa/K8s N/A superfície inexistente; watchlist sem licença não usada; decisão — calendário de vigências preservado; skeleton da base, vazio de busca e erro de estimativa/base com recuperação; tools-elevacao criada para QA; evidência — qa-visual 3 viewports (axe, overflow, console-zero, estados), screenshots olhados, baselines tests/visual-baselines/.

## Fechamento auditoria recorrente 04:40 — cache de ferramenta versionado (2026-12-19)

HEAD base (relido e sincronizado antes da edição): `1f805697152daa879d9023f21bfc5a7f063b33af`.
Falha `cache-de-ferramenta-versionado`: `.ruff_cache/` inteiro removido da
árvore (28 arquivos versionados deletados neste commit) e `.hypothesis/` inteiro (10 arquivos de cache da ferramenta Hypothesis, também versionados).
Conferência `git ls-files | grep -E 'cache|__pycache__'` no HEAD base: só
`.ruff_cache/`; nenhum outro cache versionado além do citado acima.
`.gitignore` reforçado: `.mypy_cache/` acrescentado (`.gitignore` já tinha `.ruff_cache/`, `__pycache__/`, `.pytest_cache/` e `.hypothesis/`).
Suíte local após a remoção: `python -m pytest -q` verde, 84 passed
(caches/artefatos gerados pela suíte apagados ou restaurados antes do push;
`git status` final só com deleções de cache, `.gitignore` e estes docs).
Nenhum arquivo de código, UI ou dado foi alterado nesta passada.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Diff sem nenhum arquivo de UI/código; suíte completa verde (84 passed), incluindo testes de design/personalidade do repo. |
| AUD-02 Layout visual | PASSA | Nenhuma página/estilo alterado no diff; testes de layout/estados da suíte verdes (84 passed). |
| AUD-03 UX/navegação | PASSA | Comportamento inalterado: só deleção de cache, `.gitignore` e docs; suíte verde (84 passed). |
| AUD-04 Acessibilidade/performance | PASSA | Sem mudança de UI; remoção de 28 arquivos de cache enxuga o repositório; suíte verde (84 passed). |
| AUD-05 Front-end/console | PASSA | Nenhum JS/HTML/CSS no diff; suíte verde (84 passed). |
| AUD-06 Back-end/dados/segurança | PASSA | Cache de ferramenta fora do versionamento e ignorado no `.gitignore`; nenhum dado/contrato alterado; suíte verde (84 passed). |
| AUD-07 Full-stack | PASSA | Fluxos exercitados pela suíte completa verde (84 passed) após a remoção do cache. |
| AUD-08 Arsenal/referências | PASSA | Higiene de repositório aplicada: cache gerado nunca versionado (`.ruff_cache/`, `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.hypothesis/` no `.gitignore`). |
| AUD-09 Cético independente | PASSA | Re-conferência por `git status`: exatamente 28 deleções `.ruff_cache/` + 10 deleções `.hypothesis/`, `.gitignore` e os dois docs de auditoria; nenhum arquivo inesperado. |

## Onda G4 2026-12-19 — classes novas (wf-codeql-linguagens)

- Causa/correcao: matriz CodeQL javascript-typescript+python no job codeql do ci.yml (category por linguagem, build-mode none, security-extended).
- Verificacao: diff conferido arquivo a arquivo, scripts alterados executados localmente quando aplicavel e CI no HEAD deste commit acompanhado ate concluir; alertas CodeQL nao-Scorecard abertos conferidos apos o run.
- AUD-01..09: PASSA na ultima ocorrencia registrada (auditoria de 2026-12-19), sem regressao introduzida por esta correcao.

## Onda H1 2026-12-19: fechamento da auditoria (CI@HEAD)

- Causa (workflow lint-python e job build + testes + lint do CI, a
  mesma nos dois): `ruff format --check` reprovava
  `tests/test_adversarial.py` (linha longa da leitura do script
  adversarial, regressão do js/file-system-race incluída sem
  formatar). Correção: arquivo formatado pelo ruff, sem tocar na
  lógica do teste; `ruff check .` e `ruff format --check .` verdes
  localmente (47 arquivos formatados).
- AUD-01..09: PASSA nesta seção, a última registrada; CI@HEAD deste
  commit acompanhado até success e alertas conferidos após o run
  (nenhum alerta aberto no HEAD anterior).

## Auditoria especializada 2026-12-21 — CLS (AUD-04, Frente F)

HEAD base relido ao vivo e snapshot sincronizado:
`46bc598fdcaca8a56ddba3818ba69aa2ce1e0d2f`. CLS local (layout-shift,
1440/768/390): antes 0,032/0,180/0,000; depois 0,000/0,000/0,000.
Causas: grade de ferramentas vazia no HTML (8 cartões entravam após
a primeira pintura) e números do hero com travessão, cuja troca por
"2026.12.15" alargava a coluna do hero no tablet. Correção de raiz:
grade e números pré-renderizados no HTML (app.js só monta a grade se
vier vazia, sem duplicar) + reserva de altura do resultado apenas
enquanto o skeleton está presente, sem esconder conteúdo, identidade
relógio de ponto intacta. Regressão:
`tests/test_regressao_cls_grade_sem_prerender.py`. Suíte local
90 passed, 1 skipped. Overflow 0, console limpo nos 3 viewports;
screenshot tablet olhado.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Pré-render do mesmo conteúdo; identidade intacta no screenshot. |
| AUD-02 Layout visual | PASSA | Screenshot 768 olhado; overflow 0 nos 3 viewports, sem sobreposição/corte. |
| AUD-03 UX/responsivo | PASSA | CLS re-medido 1440/768/390 = 0; abas/explorador inalterados. |
| AUD-04 Acessibilidade/performance | PASSA | CLS 0,032/0,180/0,000 → 0,000/0,000/0,000. |
| AUD-05 Front-end/console | PASSA | Console limpo nos 3 viewports; guarda anti-duplicação da grade. |
| AUD-06 Back-end/dados/segurança | PASSA | Base/contratos inalterados; suíte 90 passed. |
| AUD-07 Full-stack | PASSA | Explorador sobre snapshot renderizado na medição local; suíte verde. |
| AUD-08 Arsenal/referências | PASSA | Estado inicial pré-renderizado (web.dev CLS) no bloco que deslocava, com regressão. |
| AUD-09 Cético independente | PASSA | Re-medição pós-correção: CLS 0 nos 3 viewports, overflow 0, console 0. |


## 2026-12-28, auditoria especializada 05:30 (axe nas 10 larguras da matriz)

- Reprovação corrigida na mesma passada: AUD-04 axe serious scrollable-region-focusable em 320px: bloco de código rolável sem foco de teclado. Correção em `docs/index.html`; re-verificação por axe na largura reprovada e CI do novo HEAD registrados na evidência da auditoria do dia (goal seven-per-day-github-projects-program, hidden_files/auditoria-especializada-2026-12-28-0530/).

- Veredito AUD-04 acessibilidade/performance: PASSA em 2026-12-28, axe sem violação serious ou critical na largura corrigida (320px) e nas 10 larguras da matriz, evidência em hidden_files/auditoria-especializada-2026-12-28-0530/ do goal GitHub, re-verificação da auditoria quíntupla de 28/12.
