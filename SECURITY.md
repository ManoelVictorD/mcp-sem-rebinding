# Política de Segurança: mcp-sem-rebinding

## Reportar vulnerabilidade

Use o relato privado do GitHub: https://github.com/ManoelVictorD/mcp-sem-rebinding/security/advisories/new

Não abra issue pública com detalhe explorável antes da correção. Descreva o caminho de reprodução, a versão e o impacto. Resposta inicial em até 7 dias.

## Escopo e desenho

Servidor MCP local: stdio sem rede por padrão, HTTP somente loopback com Host, Origin e token conferidos, CORS negado, teto de corpo e timeout. Token do dono só por variável de ambiente, nunca em log, auditoria ou resposta. Modelo completo em `THREAT-MODEL.md` e resposta a incidente em `INCIDENT-RESPONSE.md`.

## Versões suportadas

A versão mais recente publicada a partir da branch main recebe correção. Versão antiga não recebe backport.

## Integridade da fechadura publicada (29/12/2026, SSDF PS.2)

A release publica `sbom.spdx.json` com atestação de proveniência gerada no
workflow. Verificação de quem instala:
`gh attestation verify sbom.spdx.json --repo ManoelVictorD/mcp-sem-rebinding`.
Atestação que não confere, artefato que não entra na máquina do dono. A
revisão do processo de assinatura acompanha a rotação de especialistas,
conferindo permissões e assunto atestado.
