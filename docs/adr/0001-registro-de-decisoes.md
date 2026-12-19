# ADR 0001: porta própria além da proteção do SDK

Data: 19/12/2026. Estado: aceito.

Contexto: o SDK MCP tem proteção anti DNS rebinding, mas desligada quando não declarada, e ela não cobre token do dono, CORS negado por padrão, teto de corpo na leitura, cabeçalho duplicado nem auditoria sem segredo.

Decisão: declarar a proteção do SDK e somar middleware próprio com decisão pura em `guard.py`, testável por unidade, propriedade, fuzz e mutação. HTTP só em loopback e só com token do dono no ambiente. Ferramentas de exemplo fechadas, sem comando, arquivo, rede ou segredo.

Consequência: mais código de borda para manter, em troca de cada conferência ter teste nomeado e motivo de recusa estável. Alternativa de confiar só no loopback foi rejeitada pelo caso CVE-2026-95855.
