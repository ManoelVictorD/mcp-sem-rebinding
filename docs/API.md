# API: ferramentas e transporte

## Ferramentas MCP

| Ferramenta | Argumentos | Devolve |
|---|---|---|
| `consultar_valor_publico` | `chave` em conjunto fechado | valor, versão da base e validade |
| `eco_validado` | `texto` até 500 caracteres | texto, contagem e SHA-256 |
| `verificar_requisicao` | `metodo`, `host`, `origin`, `token_valido`, `corpo_bytes` | permitido, código HTTP, motivo e detalhe |
| `explicar_caso` | nenhum | caso, fonte, validade e defesa |
| `saude_transporte` | nenhum | transportes, limites e hosts aceitos |
| `consultar_auditoria` | `limite` de 1 a 200 | decisões recentes sem segredo |

Toda resposta é JSON com `ferramenta` e `ok`. Erro de argumento volta com `ok` falso e mensagem clara, sem eco de segredo.

## Transporte HTTP

`POST /mcp` em loopback, com `Host` de loopback exato, `Origin` de loopback quando presente e `Authorization: Bearer <token do dono>`. Recusas: 421 Host, 403 Origin ou CORS, 401 token, 413 corpo, 405 método, 400 cabeçalho duplicado. Nenhuma resposta carrega `Access-Control-Allow-Origin`.
