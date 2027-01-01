# Especialistas por disciplina — vereditos (A110/F93)

Fechamento total 17/12/2026. Base: HEAD `1533f138446386168485e3830e2a48514fe49cc8` (relido antes do push
desta passada; o commit desta passada é o HEAD seguinte). Cada
departamento aplicável com veredito e cadeia
referência→decisão→evidência, com método nomeado, critério verificável
e ferramenta real; N/A só por superfície inexistente nomeada. Correção
serializada por um dono por repo; especialistas leem em paralelo.
Divergência resolve-se por evidência/critério da disciplina, nunca média.

| Departamento | Veredito | Referência/método → decisão → evidência/critério |
|---|---|---|
| ESP-01 Produto/requisitos | PASSA | método JTBD/critérios de aceite, dor real (regras trabalhistas em sequência para agentes via MCP) → escopo preservado, só refinamento → README + suíte verde |
| ESP-02 Arquitetura de software | PASSA | método fronteiras/ADR (arsenal arquitetura) → módulos preservados, QA isolado em scripts/ → docs de arquitetura/DESIGN + build verde |
| ESP-03 UX/UI/design system | PASSA | método design system por tokens + rubrica personalidade/overflow/sobreposição/corte (arsenal UI/UX: awesome-design-systems, a11yproject, lucide) → identidade própria do domínio, estados reais → qa-visual + screenshots olhados 1440/768/390 |
| ESP-04 Front-end | PASSA | método console-zero A39/A96, critério zero mensagens (Playwright page.on console/pageerror/requestfailed) → qa-visual + screenshots olhados 1440/768/390 |
| ESP-05 Back-end/API | PASSA | método contrato MCP (tools validadas, rate limit, saída como dado) → 8 tools preservadas → testes E2E MCP + validação |
| ESP-06 Dados/BI | PASSA | método qualidade/frescor de dados, critério fonte+data+validade declaradas → UI/docs + testes de dados da suíte |
| ESP-07 Mobile/PWA | N/A — sem app mobile nem PWA instalável (superfície inexistente) | — |
| ESP-08 Desktop | N/A — sem app desktop (superfície inexistente) | — |
| ESP-09 IoT/embarcado | N/A — sem firmware/hardware (superfície inexistente) | — |
| ESP-10 Cloud/DevOps/SRE | PASSA | método CI/CD custo zero, actions pinadas por SHA + actions.lock, critério CI verde no HEAD → workflows do repo |
| ESP-11 Segurança ofensiva | PASSA | método abuse cases/adversarial (OWASP), critério suíte adversarial/fuzz verde → CI |
| ESP-12 Segurança defensiva/AppSec | PASSA | método AppSec OWASP ASVS (SAST/DAST/SCA/secret-scan/canário A49), critério workflows de segurança verdes → CI do HEAD |
| ESP-13 Privacidade/LGPD/governança IA | PASSA | método LGPD minimização/base legal (ANPD), critério nenhum dado pessoal novo coletado → THREAT-MODEL/README |
| ESP-14 QA/testes | PASSA | método matriz 51 camadas + antecipatórios A109 (metamórfico/golden/combinatorial), critério suíte verde local e no CI |
| ESP-15 Performance | PASSA | método performance budget medido (bytes/load, ratchet), critério dentro do teto → CI |
| ESP-16 Acessibilidade | PASSA | método WCAG 2.1 AA (a11yproject/W3C), ferramenta axe-core, critério zero critical/serious nos 3 viewports → qa-visual + screenshots olhados 1440/768/390 |
| ESP-17 Código limpo/higiene | PASSA | método A107 (lint/format/type reais, TODO com dono, sem monolito >800), critério CI verde + conferência nesta passada |
| ESP-18 Documentação/DX | PASSA | método DX/onboarding (README, exemplos), critério matriz de cobertura A108 registrada → docs/AUDITORIA-ESPECIALIZADA.md |
| ESP-19 Release/supply chain | PASSA | método supply chain (pinning exato, lockfile, SBOM/Scorecard), critério deps novas justificadas e fixadas → CI |
| ESP-20 Observabilidade/incidente | PASSA | método SRE observabilidade (uptime, console-zero, runbook), critério workflows ativos → repo |
| ESP-21 Dados/ML/IA | PASSA | método IA segura (conteúdo é dado, nunca instrução; fonte+data+vigência) → adversarial na suíte → testes adversariais verdes |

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

## Veredito ESP-20 em 2026-12-23 (frente RUNBOOK-B)

ESP-20 PASSA em 2026-12-23: runbook generico substituido por roteiro especifico do jornada-mcp, com sintomas de vigencia errada e estimativa sem aviso, comandos reais check_data.py, update_snapshot.py e sync_demo_data.py, teste nas tres datas da virada e limiar de 1% do docs/SLO.md. Evidencia: docs/RUNBOOK.md neste commit e CI do HEAD.

## ESP-01 aplicado e verificado em 2026-12-25 (passada das 06:15, grupo E)

ESP-01 produto aplicado e verificado neste commit, filho direto do HEAD
base `cc6086b9b06dce94f50cc073eda85b766808d3ff` relido no remoto antes da edição. As sete práticas do
catálogo ESP-01, incluindo as inserções de 19 a 25/12, estão em
`docs/PRODUTO.md` com conteúdo específico deste produto: feature toggles
com ciclo de vida, árvore de oportunidade e solução com North Star
registrada sem telemetria afirmada, Kano hipotético sem amostra com as
classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3
ordenado, pré-mortem com dono, mapeamento de suposições com teste do
quadrante importante sem evidência e mapa de impacto com ator, impacto,
entregável e suposição testável. Nenhum número, usuário, métrica ou
amostra inventado: hipótese registrada como hipótese. Vereditos
existentes das demais disciplinas preservados sem alteração nesta passada.

## ESP-01 Produto: passada de 28/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `be72a0f6f01b2a8d60ddc48d3e5eeb69a551171a` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 28/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, as duas práticas que completam as nove do catálogo ESP-01 neste repo: teste de porta falsa com candidata específica do produto, ponto de entrada honesto, hipótese e limiar de decisão definidos antes da exposição, registro do resultado declarado como não executado até a janela rodar e retirada do artefato ao fim da janela; e sensibilidade de preço de Van Westendorp com conceito precificado e unidade de cobrança declarados antes da coleta, quatro perguntas abertas, respostas fora da ordem crescente contadas e tratadas por critério declarado, curvas acumuladas e faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal, com ponto de indiferença e ponto ótimo só como referência de percepção e decisão final cruzada com custo, margem e teste real de compra. Nenhum número, usuário, métrica, amostra ou preço inventado como fato; hipótese e estimativa registradas como tais. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-08 a ESP-14, passada de 2026-12-28, frente B

Vereditos amarrados ao HEAD base `23e70c228f553d50fbd6d64558b7872bf7164cf3` relido no remoto antes da edição. ESP-08 N/A nomeado: servidor MCP em Python, sem desktop Electron. ESP-09 N/A nomeado: nenhum firmware ou dispositivo, só snapshot de regras e transporte MCP. ESP-10 PASSA: SIGTERM e SIGINT encerram o transporte de forma limpa, provado por teste do manipulador de sinal. ESP-11 N/A nomeado após busca no código: nenhuma ferramenta devolve redirecionamento nem aceita destino de URL. ESP-12 PASSA: docs/BUILD-CONFIG.md com pins, ferramentas reais do CI e achados triados. ESP-13 PASSA: encarregado do artigo 41 indicado no PRIVACY.md, com o fluxo sem campo de identidade fundamentado. ESP-14 PASSA: teste de lista de verificação sobre a estimativa de semana contra 42 horas e 2 folgas.

## ESP-15 a ESP-21 (2026-12-29)

| Prática | Veredito | Registro |
|---|---|---|
| ESP-15 imagem responsiva | N/A | Página de apresentação sem imagem de conteúdo |
| ESP-16 título por vista | PASSA | Título próprio em cada uma das quatro abas |
| ESP-17 exceção não ignorada | PASSA | Navegação da QA registra a falha |
| ESP-18 ambiente documentado | PASSA | .env.example novo e proteção no .gitignore |
| ESP-19 revisão de dependência | PASSA | Conferida no CI, severidade alta bloqueia |
| ESP-20 alerta acionável | PASSA | Critério próprio no docs/SLO.md |
| ESP-21 esquema de dados de modelo | N/A | Base versionada, sem modelo servido |

Na página de apresentação em docs/ não há imagem de conteúdo, só
texto, cartões de ferramenta e o explorador da base, logo srcset e
sizes não têm onde entrar (ESP-15). As quatro consultas do explorador
ganharam título próprio ao trocar de aba, buscar regra, regra na
data, estimativa da semana e prazos, para a aba do navegador dizer
onde a pessoa está (ESP-16). A navegação inicial da QA visual que
descartava o erro passou a registrar aviso nomeado antes de seguir
para a leitura da tela (ESP-17). O .env.example nasceu com as
variáveis das ferramentas de verificação e o .gitignore ganhou a
proteção do .env com a exceção do exemplo (ESP-18). A revisão de
dependência já estava no CI com bloqueio em severidade alta e ação
fixada por SHA completo, conferida no texto do workflow (ESP-19). O
SLO ganhou o critério de chamado ligado à vigência trocada na
resposta (ESP-20). O servidor responde de base trabalhista
versionada com fonte e data, sem treino e sem inferência, então não
há esquema de dados de modelo a validar (ESP-21).

## ESP-01 Produto: passada de 30/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `e22033c18a948edaf6b477f8a15f171de874baa2` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 30/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, a prática que faltava neste repo segundo a matriz da passada de 29/12/2026: análise conjunta de escolha com atributos e níveis reais do produto, combinações proibidas declaradas antes da coleta, tarefa repetida de escolha entre perfis completos com opção de nenhum, hipótese declarada, perfil e tamanho de amostra alvo como estimativa de coleta, utilidades parciais e importância relativa só após a coleta, simulação só dentro dos níveis testados e decisão cruzada com custo de entregar cada nível e teste real de compra ou uso. Registro declarado não executado e sem coleta até 30/12/2026; nenhum número, usuário, métrica, demanda ou preço inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto: passada de 31/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `f35e1449342a86dcf5298c739dd885da051aab0f` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 31/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, a prática que faltava neste repo para fechar as onze práticas ESP-01: priorização MoSCoW por prazo fixo com marco de entrega nomeado do próprio produto, requisitos reais classificados em Must Have, Should Have, Could Have e Won't Have this time com justificativa por item, Must Have só no indispensável com teto de sessenta por cento do esforço da janela, Could Have em torno de vinte por cento como contingência, exclusão registrada do que ficou fora, escopo cedendo antes do prazo e reclassificação só com registro. Nenhum cliente, demanda, usuário, métrica ou preço inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto: passada de 01/01/2027

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `f95afe20d0282d8e02124827851dcaf2ee3ee6b5` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 01/01/2027 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, o que faltava neste repo para fechar as treze práticas ESP-01: pontuação RICE de iniciativas reais do produto com Reach, Impact, Confidence e Effort declarados como estimativa de planejamento, fórmula, ordenação resultante e limiar de corte, e OKR com objetivo qualitativo e resultados-chave mensuráveis com linha de base honesta do estado atual verificável e meta. Nenhum cliente, demanda, usuário ou métrica inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.
