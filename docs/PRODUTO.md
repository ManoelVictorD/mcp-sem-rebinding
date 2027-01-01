# Produto

Para quem roda servidor MCP local com transporte HTTP e quer a porta conferida por construção, sem montar proxy nem confiar que loopback basta. Dor real: site qualquer no navegador do dono alcançando ferramenta local por DNS rebinding, como no caso CVE-2026-95855.

Promessa: nenhuma requisição HTTP chega a uma ferramenta sem Host de loopback exato, Origin conferida, token do dono em tempo constante, CORS negado, teto de corpo e timeout. Gratuito, aberto, MIT, sem conta e sem telemetria.

## ESP-01 Produto: práticas de 19 a 25/12/2026 (passada de 25/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem amostra, usuário ou métrica afirmada. Medição é local quando existir, sem telemetria de terceiros.

### Feature toggles com ciclo de vida

Fonte: Hodgson e Fowler, Feature Toggles. Todo toggle admitido tem tipo, dono, prazo ou condição de remoção e teste nos dois estados; experimento só liga com hipótese e métrica de guarda registradas antes.

| Toggle | Tipo | Dono | Remoção | Teste nos dois estados |
|---|---|---|---|---|
| transporte HTTP opcional | permissão | mantenedor | sem remoção, stdio continua padrão sem rede | HTTP ligado só em loopback conferido e desligado sem porta |
| limites MCP_SEM_REBINDING_CORPO_MAXIMO e TIMEOUT | ops | mantenedor | sem remoção, tetos revisados com teste de abuso | valor baixo corta e valor padrão atende, teste nos dois estados |

### Árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): requisições HTTP a servidor MCP local só chegando a ferramenta com Host de loopback exato, Origin conferida e token do dono. Definição registrada sem telemetria coletada hoje; medição local, sem inventar dado.

Oportunidades a partir da dor real:
- site qualquer no navegador do dono alcança ferramenta local por DNS rebinding
- loopback sozinho é tratado como prova de origem
- token comparado sem tempo constante vaza por temporização
- corpo gigante e requisição lenta prendem o servidor local

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| stdio por padrão sem rede e HTTP opcional só em loopback com Host, Origin, token, CORS negado, teto e timeout | adotada | porta conferida por construção |
| confiar que loopback basta | descartada | é exatamente a falha do rebinding |
| proxy genérico montado à mão | descartada | cada dono remontaria a fechadura errada |
| CORS aberto para facilitar integração | descartada | abre a porta para site qualquer |

Hipótese e teste de suposição com limiar antes de construir: verificar_requisicao com cabeçalhos hipotéticos faz o dono entender o veredito antes de expor HTTP. Teste: simulação de Host forjado e de requisição legítima; limiar hipotético de explicar os dois vereditos sem token de verdade. Sem amostra coletada.

### Kano (hipótese, sem amostra)

Classificação hipotética nas classes obrigatória, desempenho, atrativa, indiferente e reversa, sem questionário aplicado e sem coeficiente inventado. Regra de decisão: obrigatória incompleta reprova lançamento; indiferente e reversa só permanecem ou são recusadas com a justificativa registrada.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| stdio por padrão, sem rede | obrigatória | porta fechada é o padrão seguro |
| Host de loopback exato e Origin conferida no HTTP | obrigatória | é a fechadura contra rebinding |
| token do dono com comparação em tempo constante | desempenho | comparação firme sem vazar por tempo |
| teto de corpo e timeout configuráveis | desempenho | limite fino segura abuso sem travar uso |
| verificar_requisicao explicando veredito com cabeçalho hipotético | atrativa | aprende a porta sem expor token |
| auditoria das decisões da porta sem segredo | atrativa | prova bloqueio sem vazar credencial |
| eco_validado com resumo SHA-256 | indiferente | controle ajuda pouco na porta; mantido como ferramenta de conferência |
| consultar_valor_publico por chave fechada | indiferente | valor público não decide a porta; mantido com justificativa |
| CORS liberado por padrão | reversa | abre para site qualquer; recusado |
| aceitar Host qualquer em rede local | reversa | anula a conferência de loopback; recusado |

### CD3: custo de atraso dividido pela duração

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto, unidade relativa de 1 a 10, sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão; dependência obrigatória e item de data fixa não são substituídos pela razão.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| casos de Host forjado novos com teste por forma | 8 | 1 | 8,00 |
| checklist de exposição HTTP para revisão antes de ligar | 6 | 1 | 6,00 |
| guia de migração de servidor HTTP local existente para a porta | 9 | 2 | 4,50 |
| exemplo de integração com cliente MCP comum conferido | 7 | 2 | 3,50 |
| relatório de decisões da porta exportável sem segredo | 5 | 2 | 2,50 |

### Pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, cada uma convertida em mitigação, sinal de alerta precoce ou decisão registrada, com dono:

- Causa: dono liga HTTP e expõe além do loopback achando que o token basta. Resposta: mitigação: HTTP só em loopback por construção e aviso no guia; dono: mantenedor.
- Causa: forma nova de Host forjado passa pela conferência. Resposta: sinal precoce: dezenas de formas testadas no CI; decisão: forma nova entra com teste; dono: mantenedor.
- Causa: token vaza em log de auditoria. Resposta: mitigação: auditoria sem segredo e verificar_requisicao sem token de verdade; dono: mantenedor.
- Causa: CORS negado quebra integração legítima e o dono desliga a porta. Resposta: sinal precoce: preflight recusado registrado; decisão: guia de integração sem abrir CORS; dono: mantenedor.
- Causa: timeout curto corta ferramenta lenta legítima. Resposta: mitigação: limite configurável declarado; dono: mantenedor.

### Mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e evidência observável. O quadrante importante e sem evidência é testado primeiro; opinião sem observação conta como ausência de evidência.

| Suposição | Tipo | Importância | Evidência | Teste do quadrante importante sem evidência | Decisão registrada |
|---|---|---|---|---|---|
| dono de servidor local quer porta pronta, não montar proxy | desejabilidade | alta | baixa | guia seguido até a primeira requisição conferida | perseverar se a porta subir sem atalho |
| Host exato e Origin conferida barram rebinding | viabilidade | alta | média | suíte de rebinding e Host forjado no CI | perseverar com bloqueio provado |
| stdio por padrão não atrapalha o uso comum | factibilidade | média | média | cliente MCP comum conectado por stdio | HTTP opcional só para quem precisa |
| explicar veredito ajuda a configurar sem medo | desejabilidade | média | baixa | simulação de Host forjado lida por pessoa nova | manter explicação se for entendida |
| teto e timeout seguram corpo gigante e lentidão | viabilidade | média | média | corpo grande e requisição lenta plantados | perseverar com corte provado |
| auditoria sem segredo basta para revisar bloqueio | factibilidade | média | baixa | decisões da porta lidas sem token | perseverar sem registrar segredo |

### Mapa de impacto

Objetivo mensurável no centro, atores que podem ajudar ou bloquear, impacto como mudança de comportamento observável, entregável ligado a impacto nomeado e suposição testável, sem entrega órfã. Fonte: Gojko Adzic, Impact Mapping. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento.

Objetivo: requisições HTTP a servidor MCP local só chegando a ferramenta com Host de loopback exato, Origin conferida e token do dono.

| Ator | Impacto (comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| dono do servidor MCP local | liga HTTP só com a porta conferida | Host, Origin, token, CORS negado, teto e timeout | porta pronta muda o hábito de expor |
| site malicioso | não alcança ferramenta local pelo navegador do dono | conferência de Host de loopback exato | rebinding barrado na porta |
| mantenedor | adiciona forma de Host forjado sempre com teste | suíte de dezenas de formas no CI | forma nova vira regressão |
| auditor | revisa decisões da porta sem ver segredo | consultar_auditoria sem segredo | registro sem credencial sustenta revisão |

## Teste de porta falsa e sensibilidade de preço, 28/12/2026

### Teste de porta falsa

Funcionalidade candidata, ainda sem demanda provada: conferência guiada do servidor MCP local que a pessoa já tem, apontando qual das cinco conferências falta. Ponto de entrada real, no lugar onde a necessidade aparece: demonstração pública, ao lado da invariante das cinco conferências, sugerindo disponibilidade sem afirmar que já existe. Hipótese declarada antes de qualquer exposição: quem já expôs HTTP local quer saber se a porta dele está fechada sem trocar de servidor. Limiar de decisão definido antes da exposição: construir só se, numa janela de 14 dias, os pedidos de aviso forem pelo menos 15 e superarem metade dos cliques registrados, com expostos, cliques e pedidos de aviso contados na janela e anotados nesta seção antes de decidir. O clique leva a aviso honesto de que ainda não existe, com pedido de aviso opcional, sem cobrar por algo inexistente e sem coletar dado além do pedido. Registro do resultado: não executado até 28/12/2026, nenhum número de expostos, cliques ou pedidos é afirmado; quando a janela rodar, hipótese, limiar, contagens e decisão tomada entram nesta seção. Retirada: a porta sai do lugar de exposição ao fim da janela, construída ou não a funcionalidade, e não fica no ar como promessa.

### Sensibilidade de preço de Van Westendorp

Decisão de preço ainda sem faixa provada. Conceito precificado, declarado antes da coleta: revisão assistida da porta local, com a suíte de formas de Host forjado rodada contra o servidor da equipe. Unidade de cobrança: reais por servidor revisado, com relatório das cinco conferências. Perfil de quem responde: dono de servidor MCP local usado por uma equipe pequena. Tamanho da amostra planejado: estimativa de planejamento: 25 respostas válidas antes de ler qualquer faixa. As quatro perguntas abertas, nesta ordem de leitura: a que preço seria barato demais, a ponto de duvidar da qualidade; a que preço seria barato; a que preço seria caro; a que preço seria caro demais para considerar. Resposta fora da ordem crescente entre as quatro é contada como inválida, registrada com o motivo e fora das curvas, pelo critério declarado aqui antes da coleta. Com as respostas válidas, as curvas acumuladas das quatro respostas definem a faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal; o ponto de indiferença e o ponto ótimo entram só como referência de percepção, nunca como demanda provada. A decisão final cruza a faixa com custo, margem e teste real de compra antes de qualquer preço publicado. Registro: coleta não executada até 28/12/2026; conceito, unidade, perfil e amostra planejada ficam registrados aqui, e respostas inválidas, curvas, os quatro pontos e a decisão tomada entram nesta seção quando a coleta rodar. Nenhum preço, demanda ou resultado é afirmado sem essa prova.

## Análise conjunta de escolha, 30/12/2026
Decisão que esta análise sustenta: montar a revisão assistida da porta local do servidor MCP sem adivinhar se o dono paga pela conferência do servidor que já tem, pela suíte de Host forjado ou pelo relatório das cinco conferências. Em vez de perguntar atributo por atributo, a pessoa escolhe entre perfis completos combinados, e a troca que ela aceita em cada escolha é o que revela o peso de cada atributo.
Quem escolhe: dono de servidor MCP local usado por uma equipe pequena, com transporte HTTP local exposto ou em dúvida sobre a porta. Só entra na amostra quem vive a situação descrita, e a triagem é registrada junto das respostas.
Atributos e níveis, todos tirados do produto real e das candidatas já registradas neste documento:
- objeto da revisão: conferência guiada do servidor que a pessoa já tem, apontando qual das cinco conferências falta; ou só o servidor endurecido de referência para trocar; ou os dois, conferência e troca assistida.
- prova da fechadura: suíte de formas de Host forjado rodada contra o servidor da equipe, com o resultado de cada forma; ou só a leitura do código e da configuração; ou demonstração pública sem rodar no servidor da equipe.
- relatório entregue: relatório das cinco conferências com o que passou, o que faltou e a correção de cada falta; ou veredito único de porta fechada ou aberta; ou só a lista das faltas.
- transporte recomendado: stdio por padrão, sem rede, e HTTP só em loopback com Host e Origin validados; ou HTTP local liberado com token do dono; ou escolha livre sem recomendação registrada.
- preço por servidor revisado: menor, intermediário ou maior dentro da faixa que a coleta de sensibilidade de preço vier a indicar, sem valor fechado antes dela.
Proibição declarada antes de montar os perfis: nenhum perfil recomenda HTTP fora de loopback nem validação de Host e Origin como opcional, porque a fechadura contra DNS rebinding é a razão do projeto e transporte largo não vira nível negociável na escolha. Combinação proibida não entra em perfil nenhum, nem para testar limite.
Tarefa de escolha: em cada tarefa, dois ou três perfis completos lado a lado, mais a opção de não escolher nenhum, e a pessoa marca um. estimativa de planejamento: 9 tarefas por pessoa, com a ordem dos perfis variando entre pessoas para não premiar a primeira posição. Perfil repetido de conferência entra no meio sem aviso, e resposta incoerente com ela é marcada antes da leitura.
Hipótese declarada antes da coleta: a conferência do servidor que a pessoa já tem pesa mais que trocar pelo de referência, e a suíte de Host forjado rodada no servidor dela decide entre revisões com o mesmo relatório. Hipótese é aposta registrada, não resultado.
Amostra alvo: estimativa de planejamento: 25 pessoas válidas do perfil acima, antes de ler qualquer utilidade. É estimativa de planejamento declarada como estimativa, não contagem de gente já ouvida.
Leitura, só depois da coleta: utilidades parciais por nível de cada atributo e importância relativa de cada atributo calculadas das escolhas, com a incerteza declarada ao lado. Simulação de perfil novo só dentro dos níveis testados, nunca extrapolando nível que ninguém escolheu. A decisão final cruza utilidade e importância com custo de construir e manter cada nível e com teste real de compra, porque escolha declarada em tarefa não é compra.
Registro: análise NÃO executada até 30/12/2026, sem coleta, sem respondente e sem utilidade calculada. Nenhum número de demanda, preferência ou preço é afirmado aqui. Quando a coleta rodar, amostra real, tarefas aplicadas, utilidades parciais, importância relativa, simulações dentro dos níveis testados e a decisão tomada entram nesta seção, e a hipótese acima é conferida contra o resultado.

## Priorização MoSCoW por prazo fixo, 31/12/2026

Prazo fechado nomeado: o servidor MCP local endurecido contra DNS rebinding pronto para o dono rodar, com transporte padrão sem rede e HTTP opcional conferido, fechado em três semanas contadas da abertura do ciclo de entrega. A data desse marco não se move quando o trabalho aperta; quem cede é o escopo, rebaixando ou cortando requisito pelas categorias abaixo. Nenhuma data de cliente, demanda, usuário, métrica ou preço é afirmada aqui como fato: o marco é a entrega do próprio produto, e a classificação vale para esse prazo.

Repartição do esforço do prazo: Must Have com 56 por cento, abaixo do teto de sessenta por cento; Should Have com 24 por cento; Could Have com 20 por cento, em torno de vinte por cento como contingência que absorve atraso sem tocar no núcleo. Must Have só entra quando, sem o item, a entrega perde o sentido ou fica ilegal, insegura ou inviável.

### Must Have, sem o qual a entrega não sai neste prazo

- transporte padrão por entrada e saída local, sem escuta de rede, e HTTP somente em loopback quando ligado: sem essa base a ferramenta local nasce exposta, e a fechadura perde o sentido antes de começar.
- validação estrita de Host e de Origin em toda requisição HTTP, recusando nome externo e forma disfarçada antes da ferramenta: é essa conferência que barra o site qualquer falando com o servidor local pelo navegador do dono.
- token do dono comparado em tempo constante, com CORS negado por padrão e teto de corpo com tempo limite: sem token bem comparado e sem teto, a porta conferida ainda aceita abuso de quem alcança o loopback.

### Should Have, importante e cortável se o prazo apertar

- proteção anti rebinding do SDK declarada de forma explícita na configuração: padrão implícito desliga a conferência por compatibilidade, e declarar fecha a brecha silenciosa.
- auditoria das recusas sem registrar segredo nem token: mostra a tentativa de ataque ao dono, sem criar novo vazamento no registro.

### Could Have, contingência em torno de vinte por cento do esforço

- suíte de Host forjado rodada contra o servidor do próprio dono com relatório entregue: prova a fechadura no ambiente real e cabe na folga de contingência do ciclo.
- transporte recomendado declarado por cenário de uso no guia do dono: ajuda a escolher sem enfraquecer o padrão, embora o padrão seguro já proteja.

### Won't Have this time, exclusão registrada para este prazo

- escuta HTTP em endereço externo da rede local ou da internet: exclusão registrada para este prazo: abrir para fora do loopback muda o modelo de ameaça inteiro e exigiria outro desenho de autenticação.
- aceite de Origin qualquer para facilitar integração com página de terceiro: exclusão registrada para este prazo: Origin liberada é a porta do rebinding reaberta, e conveniência não paga esse risco.

Atalho de integração que peça afrouxar Host ou Origin fica fora até o marco, porque o escopo cede e o prazo fechado não negocia com a fechadura. Troca de categoria só com registro datado aqui, e exclusão registrada não volta por pedido informal.

## Pontuação RICE e OKR, 01/01/2027

### Pontuação RICE das iniciativas candidatas (A198)

Servidor local que escuta HTTP sem conferir Host e Origin pode ser alcançado por qualquer site aberto no navegador do dono. As candidatas foram ordenadas por prova da fechadura no ambiente real e por cobertura das formas de forjar a requisição.

Período nomeado: trimestre. Alcance em servidores locais estimados no cenário de planejamento: número declarado como estimativa de planejamento para comparar candidatas, nunca métrica de usuário, demanda ou receita afirmada como fato, porque não há medição de uso registrada neste documento. Impacto por pessoa na escala fixa de 3 maciço, 2 alto, 1 médio, 0,5 baixo e 0,25 mínimo. Confiança em 100, 80 ou 50 por cento conforme a evidência da estimativa. Esforço total de produto, design e engenharia em pessoas-mês, com mínimo de meio mês. Fórmula refeita em cada linha: pontuação igual a alcance vezes impacto vezes confiança, dividido pelo esforço.

| Iniciativa candidata | Alcance estimado | Impacto | Confiança | Esforço em pessoas-mês | Pontuação RICE |
|---|---|---|---|---|---|
| exportação da auditoria de recusas sem segredo, para o dono revisar tentativas | 350 | 1 | 80 por cento | 0,5 | 560 |
| formas novas de Host e Origin forjados a partir de casos públicos, com recusa provada | 520 | 2 | 50 por cento | 1 | 520 |
| suíte de Host forjado rodada contra o servidor do próprio dono, com relatório entregue | 480 | 2 | 80 por cento | 1,5 | 512 |
| guia de transporte por cenário de uso, declarando quando HTTP nem deve ligar | 600 | 0,5 | 80 por cento | 0,5 | 480 |
| verificador somente leitura da configuração de outro servidor MCP local | 700 | 2 | 50 por cento | 2 | 350 |

Motivo de cada estimativa, na mesma ordem da tabela:

- exportação da auditoria de recusas sem segredo, para o dono revisar tentativas: tentativa de ataque invisível não ensina o dono a endurecer o resto.
- formas novas de Host e Origin forjados a partir de casos públicos, com recusa provada: fechadura testada só na forma conhecida abre na forma seguinte.
- suíte de Host forjado rodada contra o servidor do próprio dono, com relatório entregue: prova no ambiente real vale mais que promessa de configuração.
- guia de transporte por cenário de uso, declarando quando HTTP nem deve ligar: a escolha mais segura muitas vezes é não abrir porta nenhuma.
- verificador somente leitura da configuração de outro servidor MCP local: dono com vários servidores precisa conferir todos, não só este.

Ordenação resultante: 1º exportação da auditoria de recusas sem segredo, para o dono revisar tentativas (560); 2º formas novas de Host e Origin forjados a partir de casos públicos, com recusa provada (520); 3º suíte de Host forjado rodada contra o servidor do próprio dono, com relatório entregue (512); 4º guia de transporte por cenário de uso, declarando quando HTTP nem deve ligar (480); 5º verificador somente leitura da configuração de outro servidor MCP local (350). Limiar de corte deste ciclo: pontuação de 505 ou mais entra no próximo ciclo, o que seleciona 3 de 5 candidatas; abaixo do limiar, a iniciativa fica na fila e só sobe com estimativa nova registrada. A ordem não é regra rígida diante de dependência obrigatória ou item indispensável: item fora da ordem exige motivo escrito e datado nesta seção, e a tabela é reavaliada quando qualquer estimativa mudar.

### OKR do ciclo (A202)

O objetivo é direto: site qualquer nunca fala com a ferramenta local do dono. Loopback sozinho não cumpre isso, e qualquer atalho que afrouxe Host, Origin ou token reprova o ciclo inteiro, sem meio-termo.

Ciclo declarado: primeiro trimestre de 2027. Objetivo qualitativo: site qualquer nunca alcança a ferramenta local do dono, com a porta conferida por construção em toda requisição.

Resultados-chave mensuráveis, cada um com valor de partida verificável no estado atual do produto, meta do ciclo e evidência fácil de conferir. Nenhum cliente, demanda ou métrica de uso é inventado como fato: partida é o que o repositório mostra hoje, e meta é compromisso de produto, não promessa a terceiro.

- Resultado-chave 1: ferramentas atrás da mesma porta de Host, Origin e token no transporte HTTP. Partida: 6 ferramentas nomeadas, com transporte padrão local sem rede. Meta: 6 de 6 ferramentas atrás da mesma conferência, provadas uma a uma. Evidência: testes por ferramenta com requisição válida e forjada.
- Resultado-chave 2: formas de Host forjado recusadas antes de qualquer ferramenta responder. Partida: testes de Host forjado em dezenas de formas já rodam no CI. Meta: 50 formas forjadas recusadas e contadas em relatório versionado. Evidência: relatório da suíte com as formas e os vereditos.
- Resultado-chave 3: escutas fora do loopback e preflights CORS aceitos na versão entregue. Partida: HTTP somente em loopback, CORS negado por padrão e teto de corpo com tempo limite. Meta: 0 escutas fora do loopback e 0 preflights aceitos na verificação da versão. Evidência: verificação de escuta e de CORS registrada por versão.

Conferência ao longo do ciclo registrada e datada nesta seção, sem transformar a lista em lista de tarefas: resultado-chave descreve resultado, não atividade. Ao fim do ciclo, nota de 0 a 1 por resultado a partir da evidência, com média em torno de 0,6 a 0,7 tratada como sinal de ambição saudável e nota cheia repetida tratada como meta pouco ambiciosa para o ciclo seguinte. A nota nunca avalia pessoa.
