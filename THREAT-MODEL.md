# THREAT-MODEL.md — jornada-mcp

## 1. O que é (e o que não é)

Servidor MCP local, somente leitura, com base versionada das regras trabalhistas em mudança (42h/2 folgas em 16/12/2026, licença-paternidade de 10 dias em 01/01/2027, férias coletivas e eSocial em dezembro), montada só da pauta aprovada do lote 15/12/2026. Não é consultoria trabalhista, não coleta dado pessoal, não escreve em sistema externo, não tem conta nem autenticação.

## 2. Atores e superfícies

- **Agente/cliente MCP** (stdio local; HTTP/SSE só em localhost): chama as 8 tools com argumentos não confiáveis.
- **Base em `data/`**: conteúdo curado; adulteração muda a resposta — hashes no meta e validação de esquema na carga.
- **Demo estática (Pages)**: HTML/CSS/JS próprios, CSP via meta, sem dependência externa, sem innerHTML com dado da base.
- **CI/GitHub**: workflows com Actions pinadas por SHA, permissões mínimas, actions.lock verificado.

## 3. Decisões de desenho

- **M1 validação:** Pydantic em toda tool; categoria/tema/perfil são listas fechadas; datas em faixa; período máximo de 366 dias.
- **M2 rate limit:** 120 chamadas/minuto por tool, em memória.
- **M3 teto de resposta:** 1 MB, com corte rotulado.
- **M4 saída é dado:** cabeçalho explícito + neutralização de linhas que parecem instrução (prompt injection/LogLurking).
- **Sem dado pessoal por desenho:** nenhuma tool tem campo para CPF, nome, empresa ou matrícula (testado na unidade e no E2E).
- **Procedência:** fonte, data, versão e aviso de estimativa em toda resposta; `a_verificar` fora das respostas como fato; nenhum artigo/fonte inventados.
- **Localhost:** transporte HTTP/SSE recusa host fora de localhost; expor na rede exige proxy com autenticação.
- **Pages sem header:** CSP via meta (sem diretiva só-de-header), frame-buster em JS, nenhuma dependência externa.

## 4. Baseline — evidência

CI com build+testes (E2E MCP real stdio e Streamable HTTP), ruff, Bandit, Gitleaks com trava A51, pip-audit, CodeQL security-extended com SARIF, Semgrep com SARIF, Trivy, dependency review, SBOM, console silencioso (A39), Zizmor, actions.lock, TruffleHog (`--results=verified,unknown`), ZAP baseline, Scorecard, Socket Firewall, fuzz (Atheris), pre-commit e monitoramento de uptime. Matriz de testes em `docs/MATRIZ-TESTES.md`.

- **Canary token (A49):** ainda **não plantada**: em 15/12/2026 a rota web do canarytokens.org (formulário do site e rota alternativa) foi bloqueada pela política de aprovação de upload do ambiente antes de gerar token — nenhuma URL canary foi acessada e nenhuma URL falsa foi plantada. Plantar token web bug + trava de CI na primeira geração bem-sucedida.

## 5. Cobertura A57–A64 (catálogo de ameaças)

| Item | Cobertura neste repo |
|---|---|
| A57 catálogo autoritativo | Superfícies mapeadas acima; ameaças por superfície com controle ou N/A justificado por superfície inexistente (sem auth, sem banco, sem upload, sem pagamento). |
| A58 ASVS por risco | Validação de entrada, saída marcada, erro sem detalhe interno e localhost são os controles proporcionais ao risco (leitura pública local). |
| A59 LLM/agente | M4 contra prompt injection; tools somente leitura; nenhum campo de dado pessoal; rate limit e teto de resposta. |
| A60 KEV diário | Dependências pinadas + pip-audit/Trivy/Dependabot; alerta novo entra no ciclo de atualização. |
| A61 SLSA/proveniência | SBOM no CI, Actions por SHA, actions.lock; sem artefato de release publicado. |
| A62 superfícies | stdio, HTTP localhost, demo Pages e CI tratados separadamente; sem superfície de rede pública do servidor. |
| A63 humano | Fonte/data/estimativa em cada resposta contra resposta confiante com regra velha; checklist por perfil. |
| A64 resposta exercitada | INCIDENT-RESPONSE.md com contenção, prazos e post-mortem; uptime abre issue quando a demo cai. |

## 6. Riscos aceitos (gatilho de revisita)

| Risco | Gatilho |
|---|---|
| Base só da pauta, sem fonte oficial | Entrar fonte oficial datada por item; fechar os 3 `a_verificar`. |
| Canário A49 não plantado | Primeira geração liberada no canarytokens.org: plantar + trava de CI. |
| HTTP sem autenticação (localhost) | Qualquer exposição em rede: proxy com autenticação antes. |

## 7. Auditoria

Método adversarial (reconhecimento, caça por cobertura, validação cética) aplicado na construção: testes adversariais de injection, snapshot adulterado, fuzz de validação e E2E real. Achado confirmado corrige na mesma passada e vira teste de regressão.

## Canary token (A49)

Tripwire de deteccao plantado neste repositorio (URL unica no README e no
THREAT-MODEL). Nunca acessar para testar — acessar dispara o alarme.

https://canarytokens.com/about/0lbvaxoajxxi9smzkm20hg1kf/post.jsp
