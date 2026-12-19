# Matriz de testes: mcp-sem-rebinding (A65)

Ferramenta real com comando, nunca só menção. Threshold e orçamento são ratchet medido no nascimento: sobem em passadas seguintes, nunca descem abaixo do já alcançado.

| Camada | Ferramenta real | Comando | Nascimento |
|---|---|---|---|
| Unidade e propriedade | pytest e hypothesis | `pytest -q` | 158 testes, incluindo Host e Origin arbitrários |
| E2E MCP real | cliente MCP por stdio | `pytest -q tests/test_e2e_mcp.py` | lista e chama ferramentas |
| HTTP no fio | middleware ASGI chamado direto | `pytest -q tests/test_http_guard.py` | rebinding 421, Origin 403, token 401, corpo 413 |
| Coverage com threshold | pytest-cov e coverage | `pytest -q --cov=mcp_sem_rebinding` | 92,73% medido no nascimento, `fail_under` 92, ratchet para cima |
| Mutação com break | mutação dirigida da porta | `python scripts/mutation_check.py` | 5 mutantes, todos precisam morrer, workflow agendado |
| Fuzz | atheris | `python fuzz/fuzz_validate.py` | Host e Origin arbitrários, workflow agendado |
| Lint, formato e tipos | ruff, mypy, bandit | comandos no CI | bloqueante |
| Segredo | Gitleaks e TruffleHog | workflows no CI | histórico completo |
| Dependência | pip-audit, Trivy, Dependabot com cooldown de 7 dias | workflows no CI | bloqueante |
| SAST | CodeQL security-extended e Semgrep | workflows no CI | SARIF no code scanning |
| SBOM | Syft SPDX | workflow no CI | artefato de 30 dias |
| Axe | axe-core com jsdom | `node scripts/axe-check.mjs` | zero critical e serious |
| Regressão visual | Playwright, 3 viewports | `python scripts/visual_regression.py` | baselines versionadas, tolerância 2% entre ambientes |
| Console silencioso | Playwright ouvindo console e pageerror | `python scripts/check_console.py` | zero mensagens nos 3 viewports |
| Performance | orçamento de bytes da demonstração | `node scripts/perf-budget.mjs` | medido e teto em `scripts/perf-budget.json` |
| Carga | k6 contra instância local | `k6 run tests/carga.k6.js` | p95 abaixo de 300 ms, erro abaixo de 5% |
| Frescor de dados | validade da base e workflow agendado | `python scripts/check_frescor.py` | base 2026.12.19 válida até 18/01/2027 |
| Adversarial de IA | fixtures de injeção e exfiltração | `python scripts/ia_adversarial_check.py` | injeção tratada como dado |
| Canário A49 | trava por leitura de arquivo | workflow `canary-trava` | URL no README e no THREAT-MODEL, nunca acessada |

Camadas sem superfície: firmware e HIL são N/A, não há hardware. Banco de dados e migração são N/A, não há banco. Mobile nativo é N/A, a demonstração é web responsiva conferida nos 3 viewports. Pagamento é N/A, nada é cobrado.

## Gate dos 9 auditores (AUD-01–AUD-09, nascimento)

Veredito registrado em `docs/AUDITORIA-ESPECIALIZADA.md`, especialistas ESP-01 a ESP-21 em `docs/ESPECIALISTAS.md`, arsenal em `docs/ARSENAL-2026-12-19.md`. Push novo invalida o veredito do que mudou e pede reauditoria do afetado.
