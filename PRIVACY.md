# Privacidade

Este servidor roda na máquina do dono e não envia dado para serviço nenhum. Não há telemetria, conta, cookie ou rastreamento.

A auditoria opcional guarda veredito, código, motivo e resumo SHA-256 de Host e Origin. Token nunca é guardado. Texto do eco validado não é guardado. O arquivo de auditoria, quando ligado pelo dono, fica onde ele apontar, com permissão 0600.

A demonstração pública é página estática que carrega a base versionada do caso do próprio site. Ela não recebe token, não manda formulário para servidor e não guarda nada no navegador.

## Retenção da auditoria da porta (29/12/2026, A190 e A192)

A auditoria opcional guarda veredito, código, motivo e resumo SHA-256 de
Host e Origin, sem token e sem texto do eco, em arquivo 0600 onde o dono
apontar. Finalidade: o dono provar tentativas de rebinding contra a própria
porta. Prazo: enquanto o dono mantiver o arquivo para essa prova, com
eliminação por ele ao fim da finalidade, incluindo cópias e backups no
mesmo ciclo; o servidor não cria segunda cópia nem envia o registro. Não há
conservação pelo artigo 16 da LGPD declarada, porque não há dado pessoal
identificável no registro, só resumos de cabeçalho. Impacto (artigos 5,
XVII, e 38): sem coleta sobre pessoa, sem larga escala e sem decisão sobre
pessoa, não há operação de risco alto neste fluxo; o relatório passaria a
ser exigido se a auditoria passasse a identificar pessoas.
