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

## Correção 2026-12-19 (AUD-02)

- HEAD base auditado: `afe5f92d9a6a5274d59ccc992460cf210b9b30d6`.
- Erro: overflow horizontal real na captura ao vivo, +118px no tablet e +496px no mobile, com a seção do simulador fora da tela. A coluna da grade de `main` era dimensionada pelo conteúdo mínimo do cartão, puxada pelo formulário e pelo bloco `pre`.
- Correção na geometria, sem esconder conteúdo: coluna `minmax(0, 1fr)`, `min-width: 0` no cartão e nos filhos do formulário, trilhas do formulário com `minmax(min(220px, 100%), 1fr)`, `pre` com `max-width: 100%` e título com quebra de palavra longa.
- Evidência depois, servindo `docs/` localmente nos 3 tamanhos: overflow horizontal zero, console com zero erros e screenshot mobile olhado com a rubrica de sobreposição, corte e overflow: limpo.
- Regressão nomeada pelo erro: `tests/test_regressao_overflow_2026_12_19.py`.

## Revisão de baseline visual 2026-12-19 (AUD-02)

- Causa do gate visual vermelho no HEAD `f9c5e81`: a correção de
  overflow `dbfa028` mudou a geometria, mas as baselines de tablet e
  mobile continuaram com 886px de largura, a largura antiga com
  overflow. Com a página corrigida, a captura sai com 768px no tablet
  e 390px no mobile, o tamanho difere da baseline e a diferença
  calculada é 100%. O desktop não mudou e seguiu dentro da tolerância.
- Revisão visual registrada: capturas novas geradas com o mesmo
  Playwright, Chromium e fonte DejaVu do CI e olhadas uma a uma.
  Tablet 768x2176 e mobile 390x3442 sem overflow, sem sobreposição e
  sem corte, formulário em duas colunas no tablet e empilhado no
  mobile. Desktop regenerado saiu byte a byte igual ao anterior,
  provando o mesmo ambiente de renderização.
- Baselines de tablet e mobile atualizadas para as capturas revistas.
  Tolerância de 2% e script de regressão sem alteração.
