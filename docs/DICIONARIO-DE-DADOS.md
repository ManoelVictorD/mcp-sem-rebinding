# Dicionário de dados

| Campo | Onde | Significado |
|---|---|---|
| `cve.id` | `data/caso.json` | Identificador do caso de referência |
| `cve.versao_corrigida` | `data/caso.json` | Null enquanto a fonte não informar |
| `versao` | `data/caso.json` | Versão da base, ano, mês e dia da geração |
| `validade_ate` | `data/caso.json` | Data em que a base precisa de revisão de fonte |
| `motivo` | auditoria e recusa HTTP | Código curto da decisão, sem eco de cabeçalho |
| `host_hash`, `origin_hash` | auditoria | Resumo SHA-256 truncado, sem valor original |
