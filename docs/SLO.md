# SLO

- Porta responde recusa em tempo de conferência local, sem rede: alvo p95 abaixo de 300 ms sob carga k6 local.
- Chamada legítima de ferramenta de exemplo: alvo p95 abaixo de 300 ms na mesma carga.
- Demonstração no Pages: disponibilidade do GitHub Pages, conferida pelo workflow de uptime.
- Base do caso dentro da validade: workflow de frescor falha quando vence, antes de virar dado velho silencioso.

## Capacidade da porta de loopback (29/12/2026, A190 e A192)

A demanda é local e de um dono só, e a capacidade sai dos tetos do código:
limite de 120 chamadas por minuto por ferramenta, com corrida paralela
provando o teto exato em 29/12/2026, corpo máximo configurado com teto
fechado, timeout de transporte entre 1 e 120 segundos e recusa de cabeçalho
duplicado antes de alcançar o aplicativo. Saturação vira recusa genérica
com código curto, sem fila e sem eco de cabeçalho. Perda do processo fecha
a porta, estado seguro para este produto. Kubernetes e carga replicada não
existem no repositório, buscado em 29/12/2026: PodDisruptionBudget é N/A
por superfície inexistente, e capacidade multi-instância não é prometida.
