# Plano de resposta a incidente — jornada-mcp

1. **Quem age:** o mantenedor (Manoel Victor Duarte), acionado por Private Vulnerability Reporting, e-mail, alerta do GitHub ou issue de monitoramento.
2. **Conter:** segredo vazado é rotacionado de imediato; dependência comprometida é pinada na versão anterior ao incidente; base adulterada volta à última versão íntegra (hashes em `data/snapshot.meta.json`); demo comprometida é republicada do commit íntegro.
3. **Prazo:** item crítico em até 24h após a confirmação; alto em até 5 dias úteis; demais no próximo ciclo, sempre com correção e re-verificação na mesma passada.
4. **Comunicar:** usuários afetados pelo README/CHANGELOG e, se houver dado pessoal envolvido (não há por desenho), pelos canais oficiais aplicáveis.
5. **Registrar:** post-mortem curto no repositório (o que aconteceu, causa, correção, trava de regressão criada) e atualização do THREAT-MODEL/baseline quando a lição for geral.
