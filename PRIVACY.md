# Privacidade — jornada-mcp — Regras trabalhistas que mudam em sequência, para agentes de IA

- **Telemetria de terceiros: nenhuma.** Sem analytics, pixel ou fonte
  externa rastreável na demonstração.
- **Dado local fica local.** O que a interface guarda no navegador
  (localStorage/IndexedDB, quando usa) serve só ao funcionamento no
  próprio dispositivo, com expiração e caminho de apagar/exportar na
  própria interface quando há dado do usuário.
- **Minimização:** só o campo necessário à tarefa; nada de CPF, senha
  ou dado sensível em log, URL ou armazenamento em claro.
- **Base legal e finalidade:** execução da tarefa pedida pelo usuário;
  nenhum compartilhamento com terceiros além do serviço que o próprio
  usuário configurar explicitamente.
- **Direitos:** apagar os dados locais do navegador encerra o
  tratamento local; dúvidas pelo canal do SECURITY.md.

## Encarregado pelo tratamento, artigo 41 da LGPD, registro de 2026-12-28

O fluxo real deste servidor é consulta a regra trabalhista versionada: as ferramentas recebem tema, data, horas semanais e folgas como números, sem campo para nome, CPF ou empresa, e devolvem o registro da base com fonte e data. Não há persistência de consulta nem telemetria; o limite de taxa conta chamadas em memória e some com o processo.

Encarregado indicado para este repositório: o mantenedor do projeto, conta ManoelVictorD no GitHub, no papel de canal de comunicação com titulares e com a ANPD para este produto. Canal real já existente: issue pelos templates do repositório, conforme o SUPPORT.md, sem dado pessoal nem segredo. Falha de segurança segue o canal privado do SECURITY.md.

Se quem opera o servidor atrás de proxy registrar dado pessoal no proxy, esse registro é do operador e não deste código; a dúvida sobre este repositório chega pelo canal acima.
