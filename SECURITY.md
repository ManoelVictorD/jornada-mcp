# Política de Segurança — jornada-mcp

## Como reportar uma vulnerabilidade

Use o **Private Vulnerability Reporting** do GitHub (aba Security → Report a vulnerability) ou escreva para victorduarterabelo@gmail.com. Resposta inicial em até 5 dias úteis; correção de item crítico em até 24h após a confirmação.

## O que este projeto faz com dados

Nada: sem conta, sem dado pessoal, sem dado de trabalhador ou empresa. Nenhuma tool aceita CPF, nome, empresa ou matrícula. A base é pública e curada; a demo roda no navegador e não envia nada.

## Escopo

Servidor MCP local (stdio; HTTP/SSE só em localhost), base versionada em `data/` e demo estática em `docs/`. Expor o transporte HTTP na rede sem proxy com autenticação está fora do escopo suportado.

## Plano de resposta a incidente (A26)

Ver [`INCIDENT-RESPONSE.md`](INCIDENT-RESPONSE.md): quem age, como conter, prazos, comunicação e registro.

## Versões suportadas

A versão mais recente da base e do servidor (1.x).
