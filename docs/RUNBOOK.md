# RUNBOOK de operação: mcp-sem-rebinding: a fechadura da porta local do seu servidor MCP

Procedimento operacional derivado do README, dos workflows,
do SLO, do plano de rollback e da resposta a incidentes deste
repositório (ESP-20, registrado em 2026-12-23). Nada aqui
substitui esses documentos; em conflito, eles vencem.

## O que é

Servidor MCP local endurecido por construção contra DNS rebinding. Transporte stdio por padrão, sem rede. Transporte HTTP opcional somente em loopback, com validação estrita de Host e Origin, token do dono com comparação em tempo constante, CORS negado por padrão, teto de corpo, timeout e auditoria sem segredo.

## Subida e verificação local

Sem comando de subida no README: o site é estático e a
publicação sai pelo workflow de Pages listado abaixo.

Antes de publicar: suíte de testes verde, CI verde no HEAD
novo e página publicada conferida como visitante (título,
conteúdo e console sem erro).

## Saúde e monitoramento

Workflows que guardam a operação:
- `canary-trava.yml` (Canary trava (A49)): push, pull request, manual
- `ci.yml` (CI): push, pull request, manual
- `frescor-dados.yml` (Frescor de dados): agendado, manual
- `fuzz.yml` (fuzz): agendado, manual
- `ia-adversarial.yml` (ia-adversarial): agendado, push, pull request, manual
- `mutacao.yml` (Mutação (dirigida)): agendado, manual
- `pages.yml` (Pages): push, manual
- `pre-commit.yml` (pre-commit): push, pull request, manual
- `release.yml` (release): push, manual
- `scorecard.yml` (Scorecard): agendado, push, manual
- `secret-scan.yml` (Secret scan (TruffleHog)): agendado, manual
- `socket.yml` (socket): agendado, manual
- `uptime.yml` (Monitoramento (uptime)): agendado, manual
- `zap.yml` (ZAP DAST (baseline)): agendado, manual

Alvos do SLO (`docs/SLO.md`):
- Porta responde recusa em tempo de conferência local, sem rede: alvo p95 abaixo de 300 ms sob carga k6 local.
- Chamada legítima de ferramenta de exemplo: alvo p95 abaixo de 300 ms na mesma carga.
- Demonstração no Pages: disponibilidade do GitHub Pages, conferida pelo workflow de uptime.

Sinal de problema: workflow vermelho no HEAD, página fora do
ar ou conteúdo divergente do publicado. A primeira ação é
confirmar o sintoma na página publicada e no último run do
workflow, sem republicar por cima no escuro.

## Incidente

Registrar o incidente com horário, sintoma, causa e correção;
a correção entra na mesma passada, com teste que reprova se o
problema voltar, e a página é conferida de novo ao vivo.

## Rollback

- Rollback

Caminho curto: voltar para a última release boa conhecida,
republicar pelo workflow normal, conferir a página ao vivo e
só então corrigir a causa com calma. Nunca forçar histórico
nem apagar release sem registro.

## Contatos

- Dúvida de uso e defeito: abra uma issue no GitHub com versão, sistema, transporte usado (stdio ou HTTP) e o motivo devolvido pela porta, sem colar token.
- Vulnerabilidade: relato privado, ver SECURITY.md. Nunca cole token real em issue, log ou captura de tela.
- Reportar vulnerabilidade
- Use o relato privado do GitHub: https://github.com/ManoelVictorD/mcp-sem-rebinding/security/advisories/new

Mantenedor: Manoel Victor Duarte (conta ManoelVictorD no
GitHub). Vulnerabilidade: seguir o `SECURITY.md` do repo.
A URL do canário de segurança nunca deve ser acessada.
