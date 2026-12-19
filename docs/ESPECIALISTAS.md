# Especialistas por disciplina: mcp-sem-rebinding (A110)

Nascimento em 19/12/2026. Veredito por especialista: PASSA ou N/A por superfície inexistente com motivo. Referência, decisão e evidência em `docs/ARSENAL-2026-12-19.md`.

| Especialista | Veredito | Evidência ou motivo |
|---|---|---|
| ESP-01 Arquitetura de software | PASSA | Porta separada em guard, middleware, ferramentas e servidor, decisão registrada em ADR |
| ESP-02 Engenharia de software e código limpo | PASSA | Lint, formato, tipos e Bandit no CI, módulos pequenos por responsabilidade |
| ESP-03 Segurança de aplicação | PASSA | Host, Origin, token em tempo constante, CORS negado, teto de corpo, timeout |
| ESP-04 Segurança de agentes e MCP | PASSA | Ferramenta sem comando, arquivo, rede ou segredo, testes adversariais de IA |
| ESP-05 Transporte e rede local | PASSA | Loopback fail-closed, proteção do SDK declarada, middleware próprio na frente |
| ESP-06 Criptografia aplicada | PASSA | Resumo SHA-256 com compare_digest, token gerado com secrets, sem criptografia caseira |
| ESP-07 Banco de dados | N/A | Sem banco, estado é auditoria em memória e arquivo opcional do dono |
| ESP-08 Cloud e infraestrutura | N/A | Servidor local do operador, demonstração estática no Pages |
| ESP-09 Mobile nativo | N/A | Sem aplicativo nativo, web responsiva nos 3 viewports |
| ESP-10 Front-end | PASSA | Sem innerHTML, estados completos, console zero, interface sem monolito |
| ESP-11 Design de produto | PASSA | Identidade própria com tokens, hierarquia e contraste AA |
| ESP-12 Acessibilidade | PASSA | Axe, foco visível, aria-live, alvo de toque, movimento reduzido |
| ESP-13 Performance | PASSA | Orçamento de bytes medido, carga k6 com p95 e erro sob teto |
| ESP-14 Testes e qualidade | PASSA | Unidade, propriedade, E2E, coverage com ratchet, mutação, fuzz |
| ESP-15 Dados e frescor | PASSA | Base versionada com fonte, validade e workflow de frescor |
| ESP-16 Privacidade e LGPD | PASSA | Sem telemetria, auditoria sem segredo e sem texto livre, PRIVACY.md |
| ESP-17 Cadeia de suprimentos | PASSA | Pins por versão e SHA, lock de workflows, SBOM, Dependabot com cooldown |
| ESP-18 Observabilidade e incidente | PASSA | Auditoria de cada decisão, INCIDENT-RESPONSE.md exercitado, canário A49 |
| ESP-19 Documentação | PASSA | README, modelo de ameaças, matriz, API, arquitetura e design no repositório |
| ESP-20 Acessibilidade de conteúdo e português | PASSA | Português do Brasil conferido no render, termo técnico explicado onde o olho bate |
| ESP-21 Cético e revisão independente | PASSA | Segunda verificação sobre evidência bruta registrada na auditoria especializada |

## Onda G5 — classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA — Onda G5, 2026-12-19.
