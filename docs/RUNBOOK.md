# Runbook de operacao: jornada-mcp

O que se opera aqui: servidor MCP trabalhista local em Python, entrada
python -m jornada_mcp ou comando jornada-mcp, ferramentas
jornada_buscar_regra, jornada_regra_na_data, jornada_prazos,
jornada_calendario, jornada_comparar_vigencia, jornada_checklist,
jornada_estimativa_semana e jornada_base_info em
src/jornada_mcp/tools.py. As regras mudam em sequencia, com vigencia
antes e depois, e cada resposta carrega fonte, data e aviso de
estimativa quando cabe. Demonstracao no GitHub Pages.

## Sintomas

- Regra respondida com a vigencia errada para a data perguntada, por
  exemplo jornada de 42 horas e 2 folgas aplicada antes de valer.
- Licenca-paternidade de 10 dias citada para nascimento anterior a
  vigencia de 01/01/2027.
- Estimativa de semana tratada como certeza, sem o aviso de estimativa.
- Prazo de ferias coletivas ou de eSocial de dezembro faltando.
- Base declarada vencida, ou cliente MCP sem subir o servidor.

## Diagnostico com comandos do repo

```bash
python3 -m pip install -e ".[dev]"
python -c "import jornada_mcp"
python scripts/check_data.py
python -m pytest -q
curl -I https://manoelvictord.github.io/jornada-mcp/
```

- Vigencia errada: reproduza com jornada_regra_na_data em tres datas,
  vespera, dia da virada e dia seguinte, e confira
  jornada_comparar_vigencia. O defeito costuma estar no dado de
  vigencia do snapshot, nao no texto da resposta.
- Base velha: jornada_base_info mostra fonte e data que o processo
  carregado enxerga. Processo antigo nao ve snapshot novo em disco.
- Estimativa sem aviso: confira jornada_estimativa_semana em
  src/jornada_mcp/tools.py e o teste que cobre o aviso. Estimativa
  trabalhista sem aviso vira promessa indevida para quem escala equipe.

## Mitigacao

- Regra nova ou vigencia corrigida: atualize a base com
  python scripts/update_snapshot.py, revise fonte, data e vigencia
  antes e depois, rode python scripts/sync_demo_data.py e publique
  pacote e demonstracao juntos.
- Data de virada errada: corrija o dado e adicione teste nas tres
  datas da fronteira. Nunca corrija so a frase da resposta, porque
  calendario, prazos e checklist leem a mesma base.
- Aviso de estimativa sumido: trate como bloqueante, corrija com
  teste e so entao volte a recomendar a ferramenta de estimativa.
- Departamento pessoal continua sendo a autoridade final: divergencia
  com a norma oficial se resolve a favor da norma, com a base
  corrigida na mesma passada.

## Rollback

Volte com pacote e snapshot juntos a tag boa anterior, reinicie o
servidor no cliente MCP e confira jornada_base_info mais uma regra na
data da virada. A demonstracao volta com o redeploy do commit
anterior no Pages, conforme docs/ROLLBACK.md. Rollback nao muda
vigencia de lei: regra que ja virou continua virada na resposta.

## Subida e verificacao de saude

Saude exige pytest verde, check_data passando, servidor subindo no
cliente, jornada_base_info vigente, regra conferida nas tres datas de
uma virada conhecida e demonstracao em HTTP 200. O workflow
uptime.yml confere a demonstracao.

## Limiares do SLO

Neste servidor trabalhista, docs/SLO.md reserva 1% mensal de erro
das verificacoes de
uptime da demonstracao. Vigencia errada nao espera orcamento: escala
de equipe montada sobre regra errada e dano imediato, e a correcao
entra na mesma passada com teste de fronteira.

## Escalacao e contato

Dono: ManoelVictorD. Regra ou vigencia divergente entra por issue com
o template do repo (SUPPORT.md), citando regra, data e fonte oficial,
sem dado de funcionario real. Falha de seguranca segue o relato
privado do SECURITY.md. Pos-incidente sem culpa: causa, impacto,
correcao e trava nova no CHANGELOG na mesma passada.
