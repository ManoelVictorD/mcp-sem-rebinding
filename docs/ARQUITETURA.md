# Arquitetura

```text
cliente MCP
  stdio ----------------------> servidor MCP -> ferramentas
  HTTP loopback -> porta -----> servidor MCP -> ferramentas
                   metodo/CORS, Host, Origin, token, corpo, timeout
                   auditoria sem segredo de cada decisao
```

- `guard.py`: decisão pura da porta, sem rede e sem estado, testável por propriedade e fuzz.
- `middleware.py`: ASGI na frente do aplicativo MCP, teto de corpo na leitura e timeout.
- `server.py`: ferramentas registradas, proteção do SDK declarada, partida fail-closed.
- `tools.py`: ferramentas de exemplo fechadas, sem comando, arquivo, rede ou segredo.
- `auditoria.py`: veredito e resumo, memória limitada e arquivo opcional 0600.
- `caso.py`: base versionada do caso que viaja no pacote.
- `docs/`: demonstração estática com o mesmo simulador da porta.
