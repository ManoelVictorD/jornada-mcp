# Matriz de testes por camada — jornada-mcp

Cada camada com teste/evidência, N/A por superfície inexistente ou GAP nomeado com dono e prazo. Cobertura absoluta não é declarada.

| Camada | Evidência / N/A / GAP |
|---|---|
| Unidade | pytest tests/test_tools.py + test_validation.py (fronteiras e erros) |
| Componente | tools isoladas sobre a base real, rate limit e sanitização |
| Integração | SnapshotStore + tools + validação juntos |
| Contrato/API | schema das 8 tools conferido no E2E (list_tools, sem campo pessoal) |
| Sistema | servidor MCP completo via stdio e Streamable HTTP |
| E2E/UI | E2E MCP real + demo com console silencioso (scripts/check_console.py, A39) |
| Acessibilidade | demo com labels, abas com aria-selected, aria-live no resultado; axe automatizado: GAP nomeado (dono Pôti, prazo 2026-12-21) |
| Visual/regressão | identidade própria conferida na construção; screenshot diff: GAP nomeado (dono Pôti, prazo 2026-12-21) |
| Performance | GAP nomeado (dono Pôti, prazo 2026-12-21): teto de 1 MB existe, mas latência não é medida |
| Carga | rate limit de 120/min por tool testado |
| Estresse | entradas no limite (termo 200, período 366 dias) rejeitadas/aceitas por teste |
| Soak | GAP nomeado (dono Pôti, prazo 2026-12-21): transporte HTTP é processo de longa duração, sem teste de soak |
| Spike | rate limit absorve rajada por tool |
| Segurança SAST | CodeQL security-extended + Semgrep ERROR + Bandit no CI |
| Segurança DAST | ZAP baseline contra a demo publicada (gate HIGH) |
| Segurança IAST | N/A por superfície: sem servidor web público instrumentável |
| SCA | pip-audit + Trivy + Dependabot + SBOM no CI |
| Secret scan | Gitleaks histórico completo + TruffleHog verified,unknown + push protection |
| Fuzz | Atheris em fuzz/fuzz_validate.py + hypothesis nos testes |
| Pentest | teste adversário de injection/snapshot adulterado; pentest externo: GAP nomeado (dono Pôti, prazo 2026-12-21 (pentest externo)) |
| Mutação | GAP nomeado (dono Pôti, prazo 2026-12-21) — módulos críticos cobertos por fronteiras |
| Property-based | hypothesis: sanitização, busca e validador de registro |
| Snapshot | base versionada com hashes e diff no meta; check_data no CI |
| Compatibilidade | Python 3.12 pinado; stdio e Streamable HTTP testados; SSE sem teste: GAP nomeado (dono Pôti, prazo 2026-12-21) |
| Dispositivo | N/A por superfície: sem sensor/hardware; demo responsiva |
| Responsivo | breakpoints da demo (hero e números) sem overflow |
| Offline/PWA | N/A por superfície: demo estática sem service worker nem dado pessoal |
| Migração/dados | update_snapshot versiona com diff; sem banco |
| Backup/restore | base no Git com hashes verificados na carga; restore = checkout da versão íntegra; drill datado: GAP nomeado (dono Pôti, prazo 2026-12-21) |
| Caos/resiliência | base inválida falha alto na carga; erro de argumento vira resposta tratada |
| Observabilidade | uptime horário abre issue; logs sem dado pessoal por desenho |
| Aceitação/UAT | critérios da pauta: vigência antes/depois, fonte/data/estimativa por resposta |
| Regressão | suíte completa no CI a cada push |
| Smoke/sanidade | uptime + Pages 200 + CI no HEAD |
| Exploratório | sessão de construção com buscas e datas de fronteira (15/12, 16/12, 01/01) |
| i18n | pt-BR em toda a superfície; datas ISO nas tools |
| Usabilidade | demo com busca, regra na data e estimativa em um clique |
| Conformidade LGPD | minimização total: nenhum dado pessoal coletado ou aceito |
| Firmware/HIL | N/A por superfície inexistente: sem firmware/hardware |
