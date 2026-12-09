# volunteer-service (SolidaryTech)

Repositorio proprio do volunteer-service, porta 8083. Parte da plataforma SolidaryTech (FIAP Hackathon Fase 5), junto com ngo-service, donation-service e volunteer-service. A infra fica em `iac-hackaton`.

- Servico independente: banco/fila proprios, sem codigo compartilhado e sem acesso direto ao banco de outro servico.
- Config 12-factor por variaveis de ambiente (`.env` local, nunca commitado). Falhar no startup se faltar variavel obrigatoria.
- API JSON. Erros `{"error": "<mensagem>"}` com status correto; `GET /health` retorna `{"status":"ok","service":"volunteer-service"}`. Nao vazar detalhes internos.
- Mensagens e logs em portugues do Brasil. Documentacao no idioma do arquivo existente.
- Alteracoes de schema em `db/init.sql`, idempotentes (`CREATE TABLE IF NOT EXISTS`).
