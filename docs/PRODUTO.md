# Produto

Para quem roda servidor MCP local com transporte HTTP e quer a porta conferida por construção, sem montar proxy nem confiar que loopback basta. Dor real: site qualquer no navegador do dono alcançando ferramenta local por DNS rebinding, como no caso CVE-2026-95855.

Promessa: nenhuma requisição HTTP chega a uma ferramenta sem Host de loopback exato, Origin conferida, token do dono em tempo constante, CORS negado, teto de corpo e timeout. Gratuito, aberto, MIT, sem conta e sem telemetria.
