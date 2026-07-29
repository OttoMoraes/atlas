# 07 — Prontidão para Beta Fechado

## O que está pronto

- Fluxos MVP: identidade, onboarding, metas, treinos, rotina, bem-estar e progresso.
- API versionada, JWT, autorização por proprietário, limites de requisição e identificador de correlação.
- Health checks: `GET /health/live/` e `GET /health/ready/`.
- Docker, CI com testes/lint e contrato OpenAPI navegável.
- Estados de carregamento/erro nas experiências principais e requisitos básicos de acessibilidade no Flutter.

## O que deve ocorrer antes de convidar atletas

1. Instalar/validar Python, Flutter e Docker e executar CI verde em uma máquina limpa.
2. Substituir todos os segredos de desenvolvimento por secrets manager e configurar domínio/TLS de staging.
3. Configurar Sentry/OTel, backup do PostgreSQL e alerta para indisponibilidade de readiness, p95 e erros 5xx.
4. Publicar Termos, Política de Privacidade, retenção de dados e canal de suporte; validar LGPD com assessoria jurídica.
5. Testar manualmente em iOS e Android físicos, redes lentas e leitor de tela; validar restauração de sessão/offline.

## Piloto fechado

- **Público:** 10–20 atletas, maiores de 16 anos, por 2 semanas; sem dados de terceiros.
- **Instrumentação:** ativação, primeira meta, primeiro treino, check-ins/semana, retenção D7 e erros por fluxo.
- **Sucesso:** ≥55% ativação, ≥35% retenção semanal, ≥60% aderência entre participantes ativos e nenhum incidente crítico de privacidade/segurança.
- **Ritual:** contato de suporte em até um dia útil, formulário de feedback após 7 dias e revisão semanal de métricas/erros.

## Critérios de bloqueio do lançamento

Não convidar usuários se houver falha de autorização entre atletas, exposição de dados de bem-estar, perda de dados de treino, crash recorrente, ausência de backup restaurável ou política de privacidade não publicada.

