# Auditoria especializada: AUD-01 a AUD-09 (baseline A98–A106)

Nascimento em 19/12/2026. Cada auditor com veredito PASSA ou N/A por superfície inexistente justificada. Auditor que reprova corrige na mesma passada e reverifica, nunca só informa.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design e personalidade | PASSA | Identidade fechadura de porta local: fundo papel, grafite, cobre e verde aprovado, anéis concêntricos como miolo de fechadura. Paleta e layout diferentes dos vizinhos do lote, tokens versionados em `docs/styles.css`, folha de contato do lote conferida pelo coordenador |
| AUD-02 Layout visual | PASSA | Screenshots desktop 1440x900, tablet 768x1024 e mobile 390x844 olhados, zero sobreposição, corte ou overflow, baselines versionadas |
| AUD-03 UX e navegação | PASSA | Tarefa principal é simular a porta: presets de ataque em um toque, formulário curto, veredito com passos na ordem do servidor, nos 3 viewports |
| AUD-04 Acessibilidade e performance visual | PASSA | Axe zero critical e serious, foco visível, alvo de toque de 44px, aria-live no veredito, orçamento de bytes medido |
| AUD-05 Front-end | PASSA | Sem innerHTML, texto por textContent, estados aguardando, permitido, bloqueado, carregando e erro com retry, console zero, arquivos de interface abaixo de 500 linhas |
| AUD-06 Back-end | PASSA | Validação só no servidor: Host, Origin, token, CORS, corpo e timeout antes da ferramenta, testes adversariais no fio ASGI, segredo fora de log e auditoria |
| AUD-07 Full-stack | PASSA | E2E MCP real por stdio listando e chamando ferramentas, simulador da página com as mesmas regras e ordem do servidor, base do caso sincronizada entre pacote e demonstração com teste |
| AUD-08 Arsenal e referências | PASSA | Tabela referência, decisão e evidência em `docs/ARSENAL-2026-12-19.md` |
| AUD-09 Cético independente | PASSA | Segunda verificação tentando desprovar cada PASSA sobre a evidência bruta: testes rodados, screenshots olhados de novo, CI do HEAD lido ao vivo, canário conferido por leitura sem acesso |

## Passada cética independente: 19/12/2026

Tentativas de desprova: Host em forma decimal e hexadecimal, Origin com lista, token com espaço extra, preflight com token válido, corpo acima do teto sem Content-Length, cabeçalho duplicado, HTTP sem token e fora de loopback. Todas recusadas pelos testes nomeados na matriz. Divergência aberta: nenhuma conhecida no nascimento.
