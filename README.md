# mcp-sem-rebinding: a fechadura da porta local do seu servidor MCP

![Tela inicial em desktop, baseline visual versionada](tests/visual-baselines/desktop.png)

Servidor MCP local endurecido por construção contra DNS rebinding. Transporte stdio por padrão, sem rede. Transporte HTTP opcional somente em loopback, com validação estrita de Host e Origin, token do dono com comparação em tempo constante, CORS negado por padrão, teto de corpo, timeout e auditoria sem segredo.

Demonstração: https://manoelvictord.github.io/mcp-sem-rebinding/

## A dor

Um servidor MCP que escuta em HTTP local sem validar Host e Origin pode ser alcançado por qualquer site aberto no navegador do dono. O site controla um nome, faz esse nome apontar primeiro para o servidor dele e depois para 127.0.0.1, e o navegador passa a falar com o servidor local achando que ainda fala com o site. É o DNS rebinding: as ferramentas do dono, com o contexto e o token dele, viram alvo de uma página qualquer. O caso de referência registrado é a CVE-2026-95855, do CircleCI MCP, em base versionada com fonte e validade em `data/caso.json`. O que a fonte não informa fica null e declarado.

Escutar só em loopback não resolve, porque o navegador do dono já está dentro da máquina. A defesa é conferir a identidade de quem chama em toda requisição.

## A invariante

Nenhuma requisição HTTP chega a uma ferramenta sem passar, nesta ordem, por cinco conferências:

1. Método aceito e CORS negado: preflight recebe recusa e nenhuma resposta carrega `Access-Control-Allow-Origin`.
2. Host de loopback exato: só `127.0.0.1`, `localhost` e `[::1]`, com a porta certa. Forma numérica alternativa, ponto final, userinfo, unicode disfarçado e nome externo recebem HTTP 421 antes de qualquer outra coisa.
3. Origin conferida quando presente: navegador sempre manda Origin em POST, e ela precisa ser exatamente a origem local. Cliente sem navegador, sem Origin, entra com Host e token conferidos.
4. Token do dono no esquema Bearer, comparado em tempo constante sobre resumos SHA-256, para o tempo de resposta não revelar quantos caracteres estavam certos.
5. Corpo dentro do teto de 65.536 bytes, conferido no Content-Length e durante a leitura, com timeout por requisição.

Além do middleware próprio, a proteção anti DNS rebinding do SDK MCP fica declarada de forma explícita. Sem declarar, o SDK desliga a conferência por compatibilidade, e padrão implícito não é proteção.

## Exemplo de ataque bloqueado

O site `banco.example` faz rebinding para a máquina do dono e tenta chamar a ferramenta com o token vazado:

```text
POST /mcp HTTP/1.1
Host: banco.example
Origin: https://banco.example
Authorization: Bearer <token do dono>
```

Resposta: HTTP 421, motivo `host_forjado`, antes de testar o token e antes de qualquer ferramenta. A tentativa fica na auditoria com veredito e resumo, sem segredo.

## Ferramentas (6)

- `consultar_valor_publico`: valor público versionado por chave de conjunto fechado (caso, limites, checklist, hosts aceitos).
- `eco_validado`: devolve o texto conferido, com contagem e resumo SHA-256. Controle e invisível de formatação são recusados.
- `verificar_requisicao`: simula a porta com cabeçalhos hipotéticos e explica o veredito. Não recebe token de verdade.
- `explicar_caso`: o caso registrado, com fonte, data e validade.
- `saude_transporte`: transportes, limites e hosts aceitos, sem segredo.
- `consultar_auditoria`: últimas decisões da porta, veredito e resumo, sem segredo.

Nenhuma ferramenta executa comando, lê arquivo arbitrário, acessa rede ou recebe segredo.

## Como usar

Requer Python 3.12 ou mais novo.

```bash
pip install .
mcp-sem-rebinding            # stdio, sem rede
```

HTTP local opcional, somente loopback e somente com token do dono:

```bash
mcp-sem-rebinding --gerar-token
MCP_SEM_REBINDING_TOKEN=seu-token mcp-sem-rebinding --transport streamable-http --port 8765
```

Sem token no ambiente, o modo HTTP nem sobe. Host fora de loopback é recusado na partida. Expor além do loopback exige proxy com autenticação na frente, fora do modo suportado direto.

Variáveis de ambiente: `MCP_SEM_REBINDING_TOKEN` (obrigatória no HTTP, 32 caracteres ou mais), `MCP_SEM_REBINDING_CORPO_MAXIMO`, `MCP_SEM_REBINDING_TIMEOUT`, `MCP_SEM_REBINDING_AUDITORIA` (arquivo opcional de auditoria, permissão 0600).

## Segurança e qualidade

- Testes de rebinding, Origin ausente, Origin externa, Host forjado em dezenas de formas, token errado, preflight CORS, corpo grande, cabeçalho duplicado e timeout, rodando no CI.
- Coverage com threshold medido e ratchet, mutação dirigida com break, fuzz, lint, typecheck, Bandit, pip-audit, CodeQL, Semgrep, Trivy, Gitleaks, SBOM e Zizmor.
- Demonstração com identidade própria, axe sem violação grave, regressão visual em desktop, tablet e mobile, console silencioso e orçamento de performance.
- Modelo de ameaças em `THREAT-MODEL.md`, matriz em `docs/MATRIZ-TESTES.md`, resposta a incidente em `INCIDENT-RESPONSE.md`.

Canário de detecção (A49): https://5nb1t42ajpgyq32kbv5afuz34.canarytokens.com/ plantado em 19/12/2026. Se esta URL for acessada, o mantenedor é alertado. Não acesse.

## Licença

MIT. Feito por Manoel Victor Duarte.
