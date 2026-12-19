# Resposta a incidente: mcp-sem-rebinding

## Cenário exercitado número 1: tentativa de DNS rebinding

Sinais: auditoria com motivo `host_forjado` ou `origin_externa`, código 421 ou 403, em sequência ou vindos de nome que o dono reconhece como site aberto no navegador.

Passos:

1. Confirmar na auditoria (`consultar_auditoria` ou arquivo de `MCP_SEM_REBINDING_AUDITORIA`) horário, motivo e resumo de Host e Origin. Token nunca aparece ali.
2. Se alguma tentativa foi permitida de forma inesperada, tratar o token como vazado: parar o servidor HTTP, gerar token novo com `--gerar-token`, trocar no ambiente e no cliente, e só então subir de novo.
3. Revisar quais ferramentas foram chamadas no período e o que elas devolveram. As ferramentas de exemplo não escrevem nem acessam rede, então o impacto direto é leitura de valor público e eco. Se você ligou ferramentas próprias atrás desta porta, o impacto é o delas.
4. Fechar a aba ou o site de origem, registrar o nome no seu bloqueio de DNS se tiver um, e manter o servidor em stdio até entender a origem.
5. Registrar o incidente com data, motivo e decisão. Gap novo vira teste na mesma passada.

## Token vazado

Parar o HTTP, gerar token novo, trocar em todo cliente, revisar auditoria do período e considerar o que as ferramentas ligadas atrás da porta alcançam. Token antigo não volta a ser usado.

## Canário acionado

O canário A49 do README e do THREAT-MODEL alerta o mantenedor quando a URL é acessada. Tratar como leitura indevida fora do fluxo: revisar acessos ao repositório e não acessar a URL para confirmar.

## Contato

Relato privado: https://github.com/ManoelVictorD/mcp-sem-rebinding/security/advisories/new
