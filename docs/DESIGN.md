# Design: mcp-sem-rebinding

## Identidade: fechadura de porta local

A página é a porta da casa do dono vista de perto: fundo papel quente, grafite de ferro, cobre de fechadura antiga e verde de aprovado. Anéis concêntricos no topo são o miolo da fechadura e também as conferências em camadas: método, Host, Origin, token e corpo. Nada de paleta de outro projeto, nada de visual genérico de painel.

## Tokens (versionados em `docs/styles.css`)

- Fundo `#f2ede4`, superfície `#fbf8f1`, grafite `#23272e`, cobre `#b87333`, cobre escuro `#8a5524`, verde aprovado `#1e7a4f`, vermelho de recusa `#a02c22`.
- Título em serifada, corpo em sans, código em mono, fontes do sistema para render determinístico na regressão visual.
- Escala de espaçamento, raio de 14px e sombra única, consumidos por todos os componentes.

## Estados e dados extremos

Aguardando simulação, permitido em verde, bloqueado em vermelho com código HTTP, carregando a base do caso, erro de carga com botão de tentar de novo, foco visível, hover, active e desabilitado. Host e Origin longos quebram sem estourar o cartão, formulário empilha no mobile, toque mínimo de 44px, movimento reduzido respeitado.

## QA visual

Screenshots desktop 1440x900, tablet 768x1024 e mobile 390x844 olhados no nascimento, zero sobreposição, corte ou overflow. Gate conjunto: regressão visual com baseline versionada, axe sem critical e serious, console silencioso, orçamento de bytes. Evidência amarrada ao HEAD na auditoria especializada.
