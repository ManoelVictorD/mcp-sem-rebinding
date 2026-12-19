# Modelo de ameaças: mcp-sem-rebinding

## Ativo e fronteira

Ativo: as ferramentas MCP do dono e o contexto que elas alcançam. Fronteira: o transporte. Por stdio, quem chama é o processo pai local. Por HTTP, quem chama pode ser qualquer processo da máquina e, via navegador, qualquer site que o dono abrir. O projeto trata o HTTP local como fronteira hostil até prova em contrário: Host, Origin e token conferidos em toda requisição, antes de qualquer ferramenta.

Caso de referência: CVE-2026-95855, CircleCI MCP, transporte HTTP local sem validar Host e Origin permitindo DNS rebinding com o token do dono. Base versionada em `data/caso.json`, fonte e validade registradas, campos sem fonte em null declarado.

## Ameaças e controles

| Ameaça | Controle | Teste |
|---|---|---|
| DNS rebinding: site externo resolve para 127.0.0.1 e chama o servidor local | Host de loopback exato conferido primeiro, HTTP 421 para nome externo, proteção do SDK declarada | `test_rebinding_morre_no_host_antes_do_token`, `test_http_rebinding_recusado_421` |
| Host forjado em forma alternativa: 127.1, 0x7f000001, decimal, ponto final, userinfo, unicode | Expressão fechada de três formas exatas, ASCII obrigatório, porta conferida | `test_host_forjado_recusado` com dezenas de formas |
| Página de outra origem com token vazado | Origin presente precisa ser loopback exato, HTTP 403 | `test_site_externo_com_token_vazado_ainda_morre_na_origin` |
| Leitura da resposta por outra origem | CORS negado por padrão, preflight recusado, nenhum `Access-Control-Allow-Origin` | `test_cors_negado_por_padrao`, `test_http_preflight_cors_negado` |
| Token adivinhado por tempo de resposta | Comparação em tempo constante sobre resumos SHA-256 | `test_token_errado_nao_confere` |
| Token ausente, curto ou fora do Bearer | HTTP nem sobe sem token de 32 caracteres ou mais no ambiente, esquema Bearer estrito | `test_run_http_sem_token_nao_sobe` |
| Corpo gigante ou lento esgotando o servidor | Teto de 65.536 bytes antes e durante a leitura, timeout, limite de concorrência | `test_http_corpo_grande_cortado_na_leitura`, `test_http_timeout_registrado` |
| Cabeçalho duplicado de proxy forjado | Host, Origin, Authorization e Content-Length duplicados recusados com HTTP 400 | `test_http_cabecalho_duplicado_recusado` |
| Exposição acidental fora do loopback | Partida recusa host que não seja 127.0.0.1, localhost ou ::1 | `test_run_http_fora_de_loopback_recusado` |
| Ferramenta abusada pelo agente: comando, arquivo, rede, segredo | Ferramentas de exemplo fechadas, sem shell, sem arquivo arbitrário, sem rede, simulação sem token real | `test_ferramenta_nao_aceita_caminho_nem_url`, testes adversariais |
| Prompt injection pelo conteúdo devolvido | Saída marcada como dado, eco validado, controle e invisível recusados | `tests/test_adversarial.py` |
| Segredo vazando em log ou auditoria | Auditoria guarda veredito e resumo de Host e Origin, token nunca entra, arquivo 0600 com O_NOFOLLOW | `test_auditoria_guarda_veredito_sem_token` |
| XSS na demonstração | Texto só por textContent, sem innerHTML, teste trava | `test_sem_inner_html_na_demo` |

## Fora de escopo / N/A justificado

- Autenticação de usuário final e sessão web: N/A por superfície inexistente, o servidor é local do operador.
- Exposição em rede local ou internet: fora do modo suportado. Quem precisar expõe atrás de proxy com autenticação, e a porta continua conferindo Host, Origin e token.
- Escrita em sistema externo: N/A, nenhuma ferramenta escreve fora da auditoria opcional.
- Processo local já comprometido com o token do dono: fora do modelo, quem tem o token e a máquina já é o dono para fins práticos. A auditoria ajuda a perceber o abuso.

## Cobertura por catálogo (A57–A64)

- **A57 catálogo de ameaças:** superfície é servidor MCP local por stdio e HTTP loopback, mais demonstração estática. Linhas aplicáveis na tabela acima. Cobertura absoluta não é declarada; gap nomeado vira correção na mesma passada.
- **A58 ASVS:** validação fechada de cabeçalho, segredo só por ambiente, limite de corpo e de chamadas, loopback fail-closed. Sessão web e login de usuário final são N/A por superfície inexistente.
- **A59 LLM, agente e MCP:** superfície central. Agente não recebe ferramenta de comando, arquivo ou rede; simulação não aceita token real; saída é dado; testes adversariais e de propriedade cobrem a porta.
- **A60 KEV e inventário:** SBOM SPDX no CI, Dependabot com cooldown, pip-audit e Trivy sobre o inventário Python e npm da demonstração.
- **A61 SLSA e proveniência:** pacote Python a partir do commit e demonstração via Pages, SBOM como artefato do CI e atestação no workflow de release.
- **A62 cloud, K8s, IoT, mobile e desktop:** N/A por superfície inexistente, servidor local do operador e página estática.
- **A63 humano:** operador sob pressão pode colar o token onde não deve. Token só por ambiente, nunca em log, auditoria, resposta ou página. Contato em `SECURITY.md` e `security.txt`.
- **A64 detecção e resposta exercitada:** `INCIDENT-RESPONSE.md`, auditoria de cada decisão da porta, uptime e ZAP agendados, canário A49 plantado em 19/12/2026 com trava, base do caso sob frescor agendado. Rebinding é o cenário exercitado número 1.

## Canário A49

Canário de detecção plantado em 19/12/2026: https://5nb1t42ajpgyq32kbv5afuz34.canarytokens.com/ presente também no README, conferido por leitura de arquivo pela trava `canary-trava`. A URL nunca é acessada pela automação. Acesso indica leitura indevida fora do fluxo esperado e alerta o mantenedor.
