# Como contribuir

Obrigado pelo interesse. Este projeto segue um padrão alto de segurança e qualidade, e toda contribuição passa pelo mesmo gate.

1. Abra uma issue descrevendo a dor real antes de código grande.
2. Rode localmente: `pip install -r requirements-dev.txt`, `pip install -e .`, `pytest -q --cov=mcp_sem_rebinding`.
3. Lint e tipos: `ruff check src tests fuzz scripts`, `ruff format --check src tests fuzz scripts`, `python -m mypy src`.
4. Mudança na porta exige teste novo de ataque ou de chamada legítima. Relaxar conferência de Host, Origin, token ou CORS não é aceito sem justificativa de ameaça escrita.
5. Texto em português do Brasil, sem travessão. Nada de segredo real em código, teste ou documento.
6. Pull request pequeno, com o motivo, o teste e o impacto no modelo de ameaças.
