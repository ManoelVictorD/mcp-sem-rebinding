# Especialistas por disciplina: mcp-sem-rebinding (ESP-01 a ESP-21)

Nascimento em 19/12/2026. Numeração conferida contra o ROSTER oficial em 19/12/2026, na passada ESP-01 a ESP-07: cada código abaixo é o departamento do ROSTER, sem disciplina inventada. Veredito por especialista: PASSA ou N/A por superfície inexistente com motivo. Referência, decisão e evidência em `docs/ARSENAL-2026-12-19.md`.

| Especialista | Disciplina | Veredito | Evidência ou motivo |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | dor do servidor MCP local exposto por DNS rebinding, produto em `docs/PRODUTO.md`, caso de referência versionado com validade |
| ESP-02 | Arquitetura de software | PASSA | porta separada em guard, middleware, ferramentas e servidor, decisão registrada em `docs/ARQUITETURA.md` e ADR |
| ESP-03 | UX/UI/design system | PASSA | identidade própria de fechadura com tokens em `docs/styles.css`, hierarquia e contraste AA, `docs/DESIGN.md` |
| ESP-04 | Front-end | PASSA | demonstração sem innerHTML, CSP restritiva, estados completos, console zero, interface sem monolito |
| ESP-05 | Back-end/API | PASSA | contrato em `docs/API.md`, loopback fail-closed, Host, Origin e token em tempo constante, CORS negado, teto de corpo, timeout e carga em `tests/carga.k6.js` |
| ESP-06 | Dados/BI | PASSA | base do caso versionada com fonte e validade, dicionário em `docs/DICIONARIO-DE-DADOS.md` e workflow de frescor; sem banco, estado é auditoria em memória e arquivo opcional do dono |
| ESP-07 | Mobile/PWA | PASSA | demonstração web responsiva nos três viewports, toque de 44px e safe-area; aplicativo nativo e PWA instalável N/A em `docs/MOBILE.md` |
| ESP-08 | Desktop | N/A | sem app desktop: superfície inexistente, servidor local do operador com demonstração estática no Pages |
| ESP-09 | IoT/embarcados | N/A | sem firmware nem hardware: superfície inexistente |
| ESP-10 | Cloud/DevOps/SRE | PASSA | workflows por SHA com actions.lock e concurrency, SLO em `docs/SLO.md`, rollback em `docs/ROLLBACK.md` |
| ESP-11 | Segurança ofensiva | PASSA | ferramenta sem comando, arquivo, rede ou segredo, testes adversariais de IA e canário A49 |
| ESP-12 | Segurança defensiva/AppSec | PASSA | Host, Origin, token com compare_digest e secrets, CORS negado, teto de corpo, timeout, ZAP com fail_action e regras documentadas |
| ESP-13 | Privacidade/LGPD/governança de IA Aplicada | PASSA | sem telemetria, auditoria sem segredo e sem texto livre, `PRIVACY.md` |
| ESP-14 | QA/testes | PASSA | unidade, propriedade, E2E, coverage com ratchet, mutação, fuzz e matriz em `docs/MATRIZ-TESTES.md` |
| ESP-15 | Performance | PASSA | orçamento de bytes medido, carga k6 com p95 e erro sob teto, `lighthouserc.json` |
| ESP-16 | Acessibilidade | PASSA | axe, skip link com âncora, foco visível, aria-live, alvo de toque, movimento reduzido e teclado em `scripts/teclado-check.py` |
| ESP-17 | Código limpo/higiene | PASSA | lint, formato, tipos e Bandit no CI, módulos pequenos por responsabilidade, português do Brasil conferido no render |
| ESP-18 | Documentação/DX | PASSA | README com screenshot, modelo de ameaças, matriz, API, arquitetura e design no repositório |
| ESP-19 | Release/supply chain | PASSA | pins por versão e SHA, lock de workflows, SBOM, Dependabot com cooldown e release fechada em `.github/workflows/release.yml` |
| ESP-20 | Observabilidade/incidente | PASSA | auditoria de cada decisão, `INCIDENT-RESPONSE.md` exercitado, canário A49 e SLO |
| ESP-21 | Dados/ML/IA Aplicada | PASSA | superfície de agente e MCP com testes adversariais de IA, saída de modelo tratada como não confiável e segunda verificação sobre evidência bruta |

## Onda G5: classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA: Onda G5, 2026-12-19.

## ESP-01 Produto: passada de 25/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `d825f41da0fd7fd51ff47618eff2d037ccdaea48` e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo F da passada de 25/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`: feature toggles com ciclo de vida ou N/A nomeado, árvore de oportunidade e solução com North Star sem telemetria afirmada, Kano com 10 itens nas classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3 com 5 candidatos ordenados, pré-mortem com 5 causas com mitigação, sinal ou decisão e dono, mapeamento de suposições em desejabilidade, viabilidade e factibilidade e mapa de impacto de Gojko Adzic com ator, impacto, entregável e suposição testável. Nenhum número, usuário, métrica ou amostra inventado; hipótese registrada como hipótese. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto, passada de 28/12/2026

Base relida no remoto antes da edição: `46ca724970e8` (`46ca724970e8759bfe7de13ab916dfb788a41546`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: teste de porta falsa com funcionalidade candidata específica deste produto, ponto de entrada honesto, hipótese e limiar de decisão definidos antes da exposição, registro do resultado declarado como não executado até a janela rodar e retirada da porta ao fim da janela; e sensibilidade de preço de Van Westendorp com conceito precificado e unidade de cobrança declarados antes da coleta, as quatro perguntas abertas, critério para resposta inválida, curvas acumuladas e faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal, com ponto de indiferença e ponto ótimo só como referência de percepção e decisão cruzada com custo, margem e teste real de compra. Nenhum número, usuário, métrica, amostra ou preço inventado como fato; estimativa declarada como estimativa e coleta não executada registrada como tal. Vereditos existentes das demais disciplinas preservados sem alteração.

## Porta de loopback, passada de 29/12/2026 (ESP-08 a ESP-14)

Base relida: `17fb5e2a99c2bf595327608a90719a4f1471dc51`. A pergunta desta
passada foi se a fechadura aguenta disputa e forja ao mesmo tempo.

ESP-08 N/A: nenhum Electron, nenhuma janela, nenhum preload; o transporte é
stdio por padrão e HTTP opcional em loopback. ESP-09 N/A: sem firmware ou
dispositivo, nada de energia, rede de aparelho ou senha de fábrica. ESP-10
PASSA: capacidade da porta declarada em `docs/SLO.md` com limite por
ferramenta, corpo com teto e timeout fechado; PodDisruptionBudget N/A sem
Kubernetes no repositório. ESP-11 PASSA: 24 chamadas paralelas contra o
limite já cheio são todas recusadas sem travar outra ferramenta, e Host
duplicado na mesma requisição morre no middleware com 400 antes de alcançar
o aplicativo, que é a poluição de parâmetro desta superfície. ESP-12
PASSA: token de outro dono recebe 401 com Host e Origin corretos, o token
do dono passa, e a release tem verificação em `SECURITY.md`. ESP-13 PASSA:
retenção da auditoria por resumo e ausência de risco alto em `PRIVACY.md`.
ESP-14 PASSA: caso de uso do dono com fluxo legítimo, alternativo sem
Origin e exceção de Host e Origin forjados, em
`tests/test_esp08_14_20261229.py`.

## ESP-01 Produto, passada de 30/12/2026

Base relida no remoto antes da edição: `e87bdf0ebd08` (`e87bdf0ebd089dc3382c7d079076cd1126e0f249`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: análise conjunta de escolha com atributos e níveis reais deste produto, perfis completos combinados, proibição declarada antes de montar os perfis, tarefa de escolha com opção de não escolher nenhum, hipótese registrada antes da coleta, amostra alvo declarada como estimativa, utilidades parciais e importância relativa só após a coleta, simulação só dentro dos níveis testados e decisão cruzada com custo e teste real de compra. Registro declarado NÃO executado e sem coleta até rodar; nenhum número, demanda, preferência ou preço inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-15 a ESP-21 (2026-12-30)

Matriz da passada: ESP-15 N/A, ESP-16 PASSA, ESP-17 PASSA, ESP-18 PASSA, ESP-19 PASSA, ESP-20 PASSA, ESP-21 N/A.

Este servidor promete que a porta local não atende estranho: Host e Origin conferidos, token do dono em tempo constante e transporte sem rede por padrão. ESP-16 já passava, com título descritivo único na página de apresentação, conferido sem alteração. ESP-15 é N/A nomeado com busca executada por `img`, `picture`, fundo raster e `new Image`: nenhuma imagem de conteúdo na página, só baselines visuais de teste e a captura que vive no README, fora da interface. ESP-17 declarou o arquivo ilegível pulado pelo `check-links.py` no próprio `except OSError`; era a única captura silenciosa da varredura. ESP-18 criou o `.env.example` com `MCP_SEM_REBINDING_TOKEN` vazio de propósito, teto de corpo, tempo limite, caminho de auditoria e `CI`, levantados do código, incluindo o nome do token que vive na constante `TOKEN_ENV`, e fechou o `.gitignore` para `.env` e variantes com exceção do exemplo. ESP-19 já estava conforme: dependency review só em `pull_request`, `fail-on-severity: high` e action fixada por SHA completo, relido no workflow. ESP-21 é N/A nomeado: busca por biblioteca de modelo, treino, inferência e embedding sem superfície encontrada; a defesa é validação determinística de transporte, sem resposta de modelo para esquematizar.

## ESP-01 Produto, passada de 31/12/2026

Base relida no remoto antes da edição: `cb70ef4684df` (`cb70ef4684df9b83e4721d00483c9001ef110293`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: priorização MoSCoW por prazo fixo (A194) com o marco de entrega deste produto nomeado e fechado, Must Have limitado a transporte padrão por entrada e saída local, sem escuta de rede, e HTTP somente em loopback quando ligado; validação estrita de Host e de Origin em toda requisição HTTP, recusando nome externo e forma disfarçada antes da ferramenta; token do dono comparado em tempo constante, com CORS negado por padrão e teto de corpo com tempo limite, esforço de Must Have em 56 por cento do prazo, abaixo do teto de sessenta por cento, Could Have em 20 por cento como contingência, e Won't Have this time com exclusão registrada para escuta HTTP em endereço externo da rede local ou da internet; aceite de Origin qualquer para facilitar integração com página de terceiro. Escopo cede e prazo não, reclassificação só com registro datado, e nenhum número de demanda, usuário ou preço afirmado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto, passada de 01/01/2027

Base relida no remoto antes da edição: `a75c9e7e2d5e` (`a75c9e7e2d5e568886b7e10b840a59215e8b480a`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: pontuação RICE (A198) das iniciativas candidatas deste produto com alcance declarado como estimativa de planejamento, impacto na escala fixa, confiança por evidência, esforço em pessoas-mês, fórmula refeita, ordenação resultante com exportação da auditoria de recusas sem segredo, para o dono revisar tentativas no topo e limiar de corte de 505 pontos, e OKR (A202) do ciclo primeiro trimestre de 2027 com objetivo de site qualquer nunca alcança a ferramenta local do dono, com a porta conferida por construção em toda requisição, três resultados-chave com partida verificável no estado atual, meta e evidência, nota de 0 a 1 ao fim do ciclo e nenhum número de cliente, demanda ou uso afirmado como fato. Com RICE e OKR, as 13 práticas ESP-01 ficam registradas neste produto. Vereditos existentes das demais disciplinas preservados sem alteração.
