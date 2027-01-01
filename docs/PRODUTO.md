# Produto — jornada-mcp — Regras trabalhistas que mudam em sequência, para agentes de IA



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## ESP-01 Produto: feature toggles com ciclo de vida (2026-12-25)

Nenhum toggle de experimento ativo hoje, sem hipótese de experimento ligada e sem métrica de guarda coletada. Todo toggle novo nasce registrado com tipo (release, experimento, operação com kill switch ou permissão), dono, prazo de remoção e teste nos dois estados antes de ligar. Experimento só liga com hipótese e métrica de guarda escritas antes. Fonte: Hodgson e Fowler, Feature Toggles, martinfowler.com.

Toggle candidato nomeado: virada nova de regra na base, tipo release, dono mantenedor, remoção após a vigência entrar como padrão datado, teste nos dois estados (antes e depois da data). Kill switch de operação: voltar o item para a verificar se a confirmação cair.

## ESP-01 Produto: árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): respostas de regra trabalhista na data do fato, com fonte, data e aviso de estimativa, definição registrada sem telemetria coletada hoje e medição apenas local quando houver.

Oportunidades a partir da dor real:
- regras trabalhistas mudam em sequência e o agente responde com a regra velha
- data do fato não é separada da data da pergunta, e antes e depois da vigência se misturam
- item sem confirmação vira fato na resposta do agente
- trabalhador e PME recebem conselho sem fonte nem aviso de estimativa

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| servidor MCP com base versionada, vigência antes e depois e fonte, data e aviso em cada resposta | adotada | separa a data do fato e mantém item sem confirmação fora das respostas como fato |
| documento solto de regras para o agente ler | descartada | sem vigência estruturada, a regra velha continua respondendo |
| busca na web em tempo real a cada pergunta | descartada por enquanto | sem fonte estável, prometeria atualidade que não confirma |
| campo livre de dado pessoal para personalizar a resposta | descartada | nenhuma ferramenta aceita CPF, nome, empresa ou matrícula, por desenho |

Hipótese: responder pela data do fato, com antes e depois lado a lado, impede o agente de aplicar a regra nova a fato antigo. Teste de suposição: pergunta com data anterior a 16/12/2026 recebe a regra anterior rotulada; limiar hipotético de nenhuma resposta trocando a vigência nos casos da suíte. Sem amostra de uso coletada.

## ESP-01 Produto: Kano (hipótese, sem amostra)

Classificação hipotética de produto, sem questionário aplicado, sem par funcional e disfuncional coletado e sem coeficiente inventado. Regra de decisão: funcionalidade da classe obrigatória incompleta reprova o lançamento; item das classes indiferente e reversa só permanece ou é recusado com a justificativa registrada na tabela. Fonte: Kano, Seraku, Takahashi e Tsuji, Attractive Quality and Must-Be Quality, 1984.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| regra na data separando antes e depois da vigência | obrigatória | é o erro que o servidor existe para impedir |
| item a verificar fora das respostas como fato | obrigatória | sem confirmação, não é fato |
| fonte, data e aviso de estimativa em cada resposta | desempenho | resposta rastreável gera decisão melhor |
| checklist por perfil de trabalhador, PME e RH ou DP | desempenho | mais perfil coberto, menos passo esquecido |
| comparação de vigência lado a lado por tema | atrativa | mostra a virada sem o agente resumir de cabeça |
| base info com versão, fontes e diff antes de responder | atrativa | o agente confere a base antes de aconselhar |
| calendário de marcos em período de até 366 dias | indiferente | conveniência de consulta; mantida dentro da base versionada |
| estimativa aritmética da semana contra 42 horas e 2 folgas | indiferente | apoio de conta; justificada com aviso de estimativa |
| aceitar dado pessoal para personalizar conselho | reversa | criaria superfície de dado sensível sem necessidade; recusado |
| inventar artigo ou fonte oficial não confirmada | reversa | destruiria a confiança na base; recusado |

## ESP-01 Produto: CD3 (custo de atraso dividido pela duração)

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto (unidade relativa de 1 a 10), sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão, com recálculo quando escopo ou prazo mudar. Fonte: Donald G. Reinertsen, The Principles of Product Development Flow, 2009.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| revisão da base a cada virada confirmada de regra | 10 | 1 | 10,00 |
| aviso de base vencida quando a revisão atrasar | 9 | 1 | 9,00 |
| exemplos de pergunta por data do fato | 6 | 1 | 6,00 |
| novos temas só com pauta confirmada e vigência declarada | 8 | 2 | 4,00 |
| diff legível entre versões da base | 5 | 2 | 2,50 |

## ESP-01 Produto: pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, escritas antes da discussão, agrupadas e convertidas em mitigação, sinal de alerta precoce ou decisão registrada com dono. Fonte: Gary Klein, Performing a Project Premortem, Harvard Business Review, setembro de 2007.

- Causa: agente aplica a jornada de 42 horas a fato anterior a 16/12/2026. Resposta: mitigação: regra na data com antes e depois rotulados; dono: mantenedor.
- Causa: item a verificar é citado como fato por resumo do agente. Resposta: mitigação: item fora das respostas como fato e rotulado na base info; dono: mantenedor.
- Causa: licença paternidade de 10 dias é antecipada para dezembro. Resposta: mitigação: vigência de 01/01/2027 declarada na resposta; dono: mantenedor.
- Causa: estimativa da semana é lida como regra oficial. Resposta: mitigação: aviso de estimativa em cada resposta; dono: mantenedor.
- Causa: base envelhece e o agente volta a responder com regra velha. Resposta: sinal precoce: versão e data na base info; decisão: revisar a cada virada; dono: mantenedor.

## ESP-01 Produto: mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e por evidência observável. Opinião sem observação conta como ausência de evidência. O quadrante importante e sem evidência é testado primeiro, e a decisão de perseverar, pivotar ou encerrar fica registrada com o resultado do teste quando ele rodar. Fonte: David J. Bland e Alexander Osterwalder, Testing Business Ideas, Strategyzer.

| Suposição | Tipo | Importância | Evidência observável | Teste | Decisão registrada |
|---|---|---|---|---|---|
| agente que aconselha trabalhador e PME precisa da regra na data do fato | desejabilidade | alta | sem evidência observável | teste do quadrante importante sem evidência: pergunta anterior à virada recebe regra anterior | perseverar se nenhuma resposta trocar a vigência; corrigir na mesma passada se trocar |
| viradas são confirmáveis na pauta aprovada sem inventar fonte | factibilidade | alta | parcial, dados só da pauta do lote de 15/12/2026 | revisar a base a cada virada confirmada | perseverar mantendo a verificar fora das respostas |
| servidor local gratuito sustenta manutenção sem receita | viabilidade | média | sem evidência observável | medir esforço de atualização da base por virada | perseverar enquanto couber em uma passada |
| checklist por perfil muda o passo seguinte de quem pergunta | desejabilidade | média | sem evidência observável | teste de leitura do checklist por perfil | pivotar o checklist se não gerar ação |

## ESP-01 Produto: mapa de impacto

Objetivo mensurável: toda resposta pela data do fato, com fonte, data e aviso, e nenhum item a verificar como fato, conferido na base versionada e na suíte. Sem entrega órfã de objetivo, ator e impacto. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento. Fonte: Gojko Adzic, Impact Mapping, gojko.net.

| Ator | Impacto (mudança de comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| agente de IA Aplicada | responde com a regra vigente na data do fato, não com a regra velha | ferramenta de regra na data com antes e depois | suposição testável: fato anterior à virada recebe regra anterior |
| trabalhador e PME | recebem conselho com fonte e aviso de estimativa | resposta com fonte, data e aviso | suposição testável: nenhuma resposta sai sem os três |
| mantenedor | atualiza a base só com virada confirmada | base versionada com diff e a verificar rotulado | suposição testável: item sem confirmação nunca vira fato |
| RH ou DP | usa checklist do perfil antes da virada | checklist por perfil | suposição testável: o checklist cita a data da virada |

## ESP-01 Produto: teste de porta falsa e sensibilidade de preço de Van Westendorp (passada de 28/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem exposição feita, sem amostra coletada e sem demanda, clique ou preço afirmado como fato. As duas práticas desta passada completam as nove do catálogo ESP-01 neste repo.

### Teste de porta falsa

Candidata ainda sem demanda provada: consulta da regra trabalhista na data do fato com linha do tempo das mudanças já anunciadas para o ano seguinte. Ponto de entrada real na demonstração, junto ao explorador da base e à consulta de regra na data, sugerindo disponibilidade sem cobrar por algo inexistente. Fonte: Testing Business Ideas, seção 2.5 Fake Door.

- Hipótese declarada antes da exposição: quem liga o agente às regras que mudam em sequência quer perguntar pela data do fato e ver o que ainda vai mudar, sem receber a regra velha como atual.
- Limiar de decisão definido antes da exposição: construir só se, na janela registrada, os pedidos de aviso forem a maioria dos cliques e houver pedidos sobre pelo menos 2 mudanças distintas da sequência; expostos, cliques e pedidos anotados antes de decidir.
- Clique leva a aviso honesto de que ainda não existe, com pedido de aviso opcional, sem cobrança e sem coleta além do pedido.
- Registro do resultado: hipótese, limiar, expostos, cliques e pedidos anotados nesta seção ao fim da janela; sem exposição feita até 28/12/2026, nenhum número é afirmado e a decisão fica pendente da janela.
- Retirada do artefato: a porta sai do ar ao fim da janela do teste, construída ou não a candidata, sem manter promessa no lugar onde a necessidade aparece.

### Sensibilidade de preço de Van Westendorp

Decisão de preço ainda sem faixa provada. Conceito precificado declarado antes da coleta: base trabalhista versionada com vigência antes e depois de cada mudança, fonte, data e aviso de estimativa em cada resposta do agente. Unidade de cobrança declarada: reais por mês, por agente atendido. Perfil e tamanho da amostra: desenvolvedor de agente que aconselha trabalhador e PME e hoje responde com a regra velha; amostra alvo declarada como estimativa de coleta: 25 respondentes desse perfil, sem amostra coletada até 28/12/2026. Fonte: CRAN, pacote pricesensitivitymeter, Van Westendorp Price Sensitivity Meter Analysis.

Quatro perguntas abertas, nesta ordem, sem valor sugerido na pergunta:
1. Barato demais a ponto de duvidar da qualidade: abaixo de que valor mensal por agente você duvidaria que cada regra carrega fonte, data e vigência conferidas?
2. Barato: a partir de que valor a base pareceria barata diante de aconselhar com a jornada antiga depois da virada?
3. Caro: a partir de que valor ela começaria a parecer cara, mas ainda cogitável a cada mudança anunciada da sequência?
4. Caro demais para considerar: acima de que valor você nem cogitaria assinar e voltaria a colar a regra no prompt do agente?

- Respostas fora da ordem crescente entre as quatro perguntas são contadas como inválidas, registradas com a contagem e excluídas das curvas por critério declarado antes da coleta, sem correção silenciosa do valor respondido.
- Leitura: curvas acumuladas das quatro respostas sobre a mesma escala de preço; faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal; ponto de indiferença e ponto ótimo lidos só como referência de percepção, nunca como demanda provada.
- Decisão final cruzada com custo de manter o conceito, margem necessária e teste real de compra antes de qualquer preço virar oferta; percepção de preço sozinha não autoriza cobrar.
- Registro do resultado: conceito, unidade, perfil, tamanho da amostra, respostas inválidas, curvas, os quatro pontos e a decisão tomada anotados nesta seção quando a coleta rodar; sem coleta feita até 28/12/2026, nenhuma faixa é afirmada.

## ESP-01 Produto: análise conjunta de escolha (passada de 30/12/2026)

Decisão que a análise precisa sustentar: escolher o pacote da base versionada de regras trabalhistas para agentes, com vigência antes e depois de cada mudança em sequência. Registro sem número inventado: atributo e nível abaixo são do produto real já descrito neste documento, hipótese aparece como hipótese e nenhum respondente, escolha, demanda ou preço é afirmado como fato. Fonte: Stanford Graduate School of Business, Conjoint Analysis in Marketing Research: A Review of New Developments, Working Paper 1070.

Atributos poucos e independentes, com níveis realistas e concretos:
- resposta da regra: regra atual com fonte e data; regra na data do fato com antes e depois da mudança; os dois mais linha do tempo das mudanças já anunciadas.
- confiança do dado: aviso de estimativa quando o item não está confirmado; aviso mais item sem confirmação fora da resposta afirmativa; os dois mais fonte oficial citada por regra.
- entrega: servidor MCP local em Python; local mais explorador da base na demonstração; hospedado com atualização da base a cada mudança publicada.
- preço: três níveis em reais por mês por equipe que liga o agente, fixados antes da coleta a partir da faixa de percepção quando ela existir, sem valor afirmado nesta seção.

Combinações impossíveis ou proibidas declaradas antes da coleta: perfil que responda com a regra velha como se fosse atual é proibido, assim como nível que invente artigo ou fonte oficial fora da pauta aprovada. Perfil combinado fora dessas proibições é montado só com os níveis acima, sem nível novo criado na hora da tarefa.

Tarefa de escolha repetida: em cada tarefa, escolher entre três perfis completos da base ou nenhum deles, imaginando o agente aconselhando trabalhador e pequena empresa numa data de virada. A opção de nenhum fica sempre visível, porque recusar todos os perfis é resposta real e não erro de coleta. A ordem dos perfis e das tarefas varia entre respondentes para a posição não virar atributo escondido.

- Hipótese declarada antes da coleta: quem liga o agente troca hospedagem pronta por vigência na data do fato e por item não confirmado nunca virar afirmação.
- Perfil e tamanho da amostra: desenvolvedor de agente que aconselha trabalhador e pequena empresa sobre jornada, férias e licença; amostra alvo declarada como estimativa de coleta: 25 respondentes desse perfil, sem coleta até 30/12/2026.
- Leitura só após a coleta: utilidades parciais estimadas por nível e importância relativa de cada atributo lida pela amplitude entre seus níveis, com a contagem de escolhas de nenhum relatada junto, sem transformar preferência declarada em demanda provada.
- Simulação de preferência só dentro dos níveis testados, nunca extrapolada para nível, preço ou combinação fora da tarefa, e nunca lida como receita ou venda provada.
- Decisão final cruzada com o custo de entregar cada nível escolhido e com teste real de compra ou uso antes de qualquer perfil virar oferta, plano ou preço público.
- Registro do resultado: NÃO executado e sem coleta até 30/12/2026. Quando rodar, atributos, níveis, proibições, tarefas, perfil, tamanho da amostra, utilidades parciais, importâncias relativas, simulações dentro dos níveis testados e decisão tomada serão anotados nesta seção; até lá nenhuma utilidade, importância ou preferência é afirmada.

## ESP-01 Produto: priorização MoSCoW por prazo fixo (passada de 31/12/2026)

Prazo que manda nesta classificação: o prazo fixo é a entrada em vigência da próxima mudança de regra trabalhista já anunciada na pauta aprovada, janela declarada desta base versionada, porque agente que aconselha com regra velha no dia da virada erra justamente quando a pergunta aparece. A data é o marco declarado do produto, não promessa a cliente nomeado, e nenhum requisito abaixo inventa usuário, demanda, métrica ou preço. Fonte: Agile Business Consortium, What is MoSCoW Prioritization.

Must Have, só o que sem ele a entrega perde o sentido ou fica ilegal, insegura ou inviável, somando no máximo sessenta por cento do esforço da janela:
- resposta da regra na data do fato, com antes e depois da mudança e vigência declarada, porque sem vigência na data do fato a base responde certo para o dia errado.
- item não confirmado fora da resposta afirmativa, com aviso de estimativa quando couber, porque afirmação inventada sobre jornada, férias ou licença vira conselho errado.
- fonte oficial citada por regra, sem artigo fora da pauta aprovada, porque citação fabricada destrói a confiança de quem liga o agente.

Should Have, importante e esperado, mas a entrega ainda se sustenta sem ele se a janela apertar:
- linha do tempo das mudanças já anunciadas, porque ajuda a planejar a próxima virada, sem bloquear a resposta de hoje.
- explorador da base na demonstração, porque mostra o conteúdo a quem avalia, embora o servidor já responda.

Could Have, desejável e primeiro a sair, reservado em torno de vinte por cento do esforço como contingência da janela:
- aviso quando uma regra da pauta mudar de estado de confirmação, porque mantém a equipe ciente, entra com a contingência da janela.
- exemplos de pergunta e resposta por tema da pauta, porque acelera a integração do agente, não muda a regra.

Won't Have this time, fora desta entrega com exclusão registrada para não voltar de forma informal:
- aconselhamento jurídico individualizado ao trabalhador: exclusão registrada: base de regras informa, não advoga caso concreto.
- cobertura de convenção coletiva por categoria nesta versão: exclusão registrada: cada categoria pede fonte própria e estouraria a janela da vigência.

Na véspera da vigência, explorador e exemplos cedem; vigência na data do fato, item não confirmado fora da afirmação e fonte citada não cedem. O escopo encolhe para a data caber, e troca de categoria só com registro nesta seção.

## ESP-01 Produto: pontuação RICE e OKR (passada de 01/01/2027)

Pontuação RICE das iniciativas reais deste produto, na fórmula Reach vezes Impact vezes Confidence dividido por Effort. Reach é alcance estimado por trimestre, Impact segue a escala de 0,25 a 3, Confidence é percentual de confiança na estimativa e Effort é semanas-pessoa. Todos os números são estimativa de planejamento declarada para ordenar o trabalho, nunca métrica de usuário coletada, porque nenhuma telemetria de uso existe hoje neste produto. Fonte do método: Intercom, RICE scoring model.

| Iniciativa | Reach | Impact | Confidence | Effort | RICE | Leitura |
|---|---|---|---|---|---|---|
| linha do tempo das mudanças já anunciadas na pauta | 450 | 2 | 90% | 1 | 810 | quem liga o agente planeja a próxima virada em vez de ser surpreendido por ela |
| exemplos de pergunta e resposta por tema da pauta | 550 | 1 | 90% | 1 | 495 | exemplo por tema mostra a fronteira entre fato, estimativa e silêncio |
| aviso quando regra da pauta mudar de estado de confirmação | 400 | 3 | 70% | 2 | 420 | item que sai de a verificar para confirmado muda a resposta do agente |
| explorador da base na demonstração | 500 | 1 | 90% | 2 | 225 | avaliar a base antes de ligar o agente reduz integração às cegas |
| resposta comparando regra anterior e nova na mesma consulta | 380 | 2 | 60% | 3 | 152 | antes e depois lado a lado é a pergunta real no mês da virada |

Ordenação resultante: 1º linha do tempo das mudanças já anunciadas na pauta (810); 2º exemplos de pergunta e resposta por tema da pauta (495); 3º aviso quando regra da pauta mudar de estado de confirmação (420); 4º explorador da base na demonstração (225); 5º resposta comparando regra anterior e nova na mesma consulta (152). Limiar de corte deste ciclo: RICE de pelo menos 322; acima dele a iniciativa entra na fila do ciclo, abaixo espera a próxima rodada de pontuação, sem entrar por entusiasmo informal. Recalcular qualquer número pede registro nesta seção com motivo, para a ordenação não mudar em silêncio.

OKR do ciclo. Objetivo: Agente respondendo regra trabalhista na data do fato, com fonte citada e item não confirmado fora da afirmação.
Resultados-chave: (1) linha de base hoje, base versionada com vigência entregue, sem linha do tempo das mudanças anunciadas; meta, linha do tempo publicada só com itens da pauta aprovada, cada um com estado de confirmação. (2) linha de base hoje, nenhuma contagem publicada de regras por estado; meta, contagem publicada e 100% das respostas afirmativas com fonte oficial citada e vigência declarada. (3) linha de base hoje, zero iniciativas acima do corte RICE entregues; meta, as duas primeiras da ordenação entregues com CI verde e nenhuma convenção coletiva fora da pauta entrando pela porta dos fundos.
Sem coleta de consultas do agente, o OKR mede a base e a proveniência, que são o produto, e não uso inventado.
