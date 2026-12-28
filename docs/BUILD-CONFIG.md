# Configuração aprovada de construção: jornada-mcp

Registro de 2026-12-28, prática PW.6 do NIST SSDF, para o servidor MCP em Python das regras trabalhistas em vigência.

## Configuração aprovada

- Python maior ou igual a 3.12, dependências de execução pinadas em requirements.txt com mcp 2.3.0 e pydantic 2.14.4, e conjunto de desenvolvimento em requirements-dev.txt com lock próprio.
- Ruff com regras E, F, W, I, UP, B e S, mypy sobre o pacote, pytest com cobertura de src e piso de 84 por cento registrado no pyproject.toml.
- Bandit exclui tests e fuzz por desenho, porque assert de teste não é código de produção; o pacote publicado passa pela varredura inteira.
- CI com Gitleaks, pip-audit, Trivy, Semgrep, CodeQL, Socket, Zizmor, SBOM via Syft, Scorecard, ZAP sobre a página de demonstração e mutmut restrito ao teste adversarial.
- Actions fixadas por SHA completo e lockfile de workflows conferido a cada push; release por tag com SBOM.
- O dado trabalhista é snapshot versionado em data/snapshot.json, validado na carga; construção não busca fonte externa nem embute credencial.

## Achados triados nesta passada

- Achado: o mutmut roda só sobre tests/test_adversarial.py, então a mutação não cobre tools.py inteiro. Decisão: registrado como limite conhecido, sem afrouxar o piso de cobertura.
- Achado: o transporte HTTP e SSE escuta só em localhost por trava do ponto de entrada. Decisão: exposição em rede continua exigindo proxy com autenticação, fora da configuração aprovada.
- Achado: nenhum pin foi alterado nesta passada; atualizar mcp ou pydantic exige rodar pip-audit e a suíte E2E do protocolo antes do merge.
