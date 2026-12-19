# Privacidade

Este servidor roda na máquina do dono e não envia dado para serviço nenhum. Não há telemetria, conta, cookie ou rastreamento.

A auditoria opcional guarda veredito, código, motivo e resumo SHA-256 de Host e Origin. Token nunca é guardado. Texto do eco validado não é guardado. O arquivo de auditoria, quando ligado pelo dono, fica onde ele apontar, com permissão 0600.

A demonstração pública é página estática que carrega a base versionada do caso do próprio site. Ela não recebe token, não manda formulário para servidor e não guarda nada no navegador.
