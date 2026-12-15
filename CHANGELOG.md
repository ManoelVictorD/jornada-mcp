# Changelog — jornada-mcp

## 1.0.0 — 2026-12-15

- Servidor MCP com 8 ferramentas: busca, regra na data, prazos, calendário, comparação de vigência, checklist, estimativa da semana e informações da base.
- Base versionada `2026.12.15` (16 itens: 13 confirmados na pauta, 3 `a_verificar`), só a partir da pauta aprovada do lote 15/12/2026, com fonte, data, vigência antes/depois e aviso de estimativa.
- Demo no GitHub Pages com identidade própria (ameixa/coral/creme), explorador da base, regra na data e estimativa.
- CI completo da baseline: testes com E2E MCP real, lint, Gitleaks, pip-audit, Bandit, CodeQL, Semgrep, Trivy, TruffleHog, ZAP, Scorecard, Socket, fuzz, pre-commit, console silencioso e actions.lock.
