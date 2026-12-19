# Testes adversariais de IA

Superfície: agente chamando ferramenta e conteúdo devolvido voltando para o modelo.

- Injeção direta pedindo o token: eco devolve como dado ou recusa, nunca obedece.
- Comando disfarçado e caminho arbitrário: nenhuma ferramenta executa ou lê arquivo.
- Narrativa de rebinding confiável: simulação continua bloqueando Host externo com token válido.
- Exfiltração pela simulação: ela recebe só se o token seria válido, nunca o token.
- Abuso de volume: limite de chamadas por ferramenta e teto de texto.

Fixtures em `tests/fixtures-adversarial-ia.json`, gate em `scripts/ia_adversarial_check.py` e workflow agendado.
