# Dados do caso

`caso.json` é a base versionada do caso CVE-2026-95855 e dos valores públicos de exemplo. Fonte, data de geração e validade ficam dentro do arquivo. Campo sem fonte fica null e declarado, nunca preenchido por chute.

Cópias sincronizadas: `src/mcp_sem_rebinding/data/caso.json` (viaja no pacote) e `docs/data/caso.json` (demonstração). Sincronização por `scripts/sync_demo_data.py`, conferência por `scripts/check_data.py` e frescor por `scripts/check_frescor.py` com workflow agendado.
