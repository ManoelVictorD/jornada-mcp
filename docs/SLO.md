# SLO e recuperação — jornada-mcp — Regras trabalhistas que mudam em sequência, para agentes de IA

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Encerramento gracioso, registro de 2026-12-28, ESP-10

SIGTERM e SIGINT interrompem a espera do transporte e encerram o processo de forma limpa, sem matar a chamada no meio do caminho de saída: o manipulador levanta a exceção própria de encerramento, o laço do servidor desmonta o transporte e o processo sai com código zero. Segundo sinal durante o encerramento não reinicia o processo nem trava a saída.

Números próprios: 8 ferramentas de leitura sobre snapshot em memória, nenhuma escrita em disco para drenar e nenhuma fila para esvaziar. Gatilho de revisão: se alguma ferramenta passar a gravar estado, o encerramento ganha etapa de descarga desse estado antes de sair.
