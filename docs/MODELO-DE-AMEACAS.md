# Modelo de ameaças (resumo)

O modelo completo fica em `THREAT-MODEL.md` na raiz, com tabela de ameaça, controle e teste, cobertura A57 a A64 e o canário A49. Resumo: HTTP local é fronteira hostil, Host e Origin e token conferidos antes da ferramenta, CORS negado, corpo e tempo limitados, auditoria sem segredo.
