# 03 — Arquitetura, Dados e Operação

## Decisões estruturais

| Área | Decisão | Motivo |
|---|---|---|
| Cliente | Flutter + Riverpod + GoRouter + Material 3 | uma base iOS/Android, estado testável e navegação declarativa |
| Backend | Django + DRF, monólito modular | velocidade e transações consistentes sem acoplamento caótico de microserviços |
| Dados | PostgreSQL + Redis | fonte relacional confiável; cache, rate limits e filas no Redis |
| Assíncrono | Celery + workers | relatórios, notificações, processamento de mídia e eventos sem bloquear API |
| Mídia | Supabase Storage como padrão; Cloudinary para transformação de mídia | URLs assinadas, políticas e otimização de imagem/vídeo |
| Contrato | REST versionado + OpenAPI | cliente tipável e evolução explícita |
| IA | serviço interno mediado por backend | proteção de contexto, auditoria, guardrails e troca de fornecedor |

**ADR-001:** iniciar como monólito modular. Serviços separados só quando houver fronteiras de escala, equipe e operação comprovadas. O monólito é organizado para extração futura por domínio, sem simular microserviços prematuramente.

## Visão de contexto

```mermaid
flowchart LR
  A["Atlas Mobile — Flutter"] --> G["API Django/DRF"]
  C["Atlas Web/Coach — futuro"] --> G
  G --> P[("PostgreSQL")]
  G --> R[("Redis")]
  G --> S["Storage de mídia"]
  G --> Q["Fila Celery"]
  Q --> N["Notificações"]
  Q --> I["Orquestrador Atlas IA"]
  I --> M["Modelo/serviço de IA"]
  G --> O["Observabilidade"]
```

## Modularização

```text
atlas/
  apps/
    identity/        # contas, sessão, consentimentos, perfis
    athletes/        # atleta, posição, preferências
    training/        # planos, sessões, exercícios, carga
    matches/         # partidas e eventos
    wellbeing/       # sono, recuperação, dor; sem prontuário clínico
    goals/           # metas e calendário
    insights/        # agregados, índices e relatórios
    timeline/        # eventos e mídia
    league/          # XP, conquistas, temporadas
    coach/           # relação atleta-coach, posterior
    ai/              # contexto, políticas, conversas e avaliações
    notifications/   # preferências, templates e entrega
    common/          # erros, auditoria, permissões, idempotência
  config/
  tests/
mobile/
  lib/
    core/            # tema, rede, erros, analytics, DI
    features/<dominio>/
      data/ domain/ presentation/
```

Cada módulo expõe portas de aplicação e repositórios; regras de negócio vivem no domínio/serviços de aplicação, nunca em views, serializers ou widgets. No mobile: `presentation → application/domain → data`; dependências apontam para dentro. DI por providers Riverpod; navegação centralizada no GoRouter.

## Modelo de dados (núcleo)

| Entidade | Campos essenciais | Relações |
|---|---|---|
| User | id, email, password_hash, status, last_login | 1:1 AthleteProfile; N Consent |
| AthleteProfile | user_id, nome, nascimento, posição, nível, unidade | 1:N Goal, TrainingSession, Match, CheckIn |
| Consent | subject, tipo, versão, concedido_em, revogado_em | pertence a User |
| TrainingPlan | atleta, período, origem, status, versão | 1:N PlannedSession |
| TrainingSession | atleta, plano/opcional, início/fim, status, RPE | N:N Exercise via SessionExercise |
| Match | atleta, data, minutos, posição, avaliação | 1:N MatchEvent |
| WellbeingCheckIn | atleta, data, sono, recuperação, dor, notas | 1:1 diário por atleta |
| Goal | atleta, tipo, alvo, unidade, prazo, status | 1:N GoalProgress |
| TimelineEvent | atleta, tipo, ocorrido_em, visibilidade | 1:N MediaAsset |
| XPEvent | atleta, regra_versão, pontos, origem, idempotency_key | alimenta Level/Achievement |
| AiConversation/Message | atleta, propósito, retenção, conteúdo protegido | N mensagens; contexto mínimo |
| AuditLog | ator, ação, recurso, timestamp, IP minimizado | imutável/retido por política |

Todos os recursos mutáveis têm `created_at`, `updated_at`, `deleted_at` quando aplicável, `version` para concorrência otimista e `id` UUID/ULID. Dados clínicos não são modelados como diagnóstico; dor e bem-estar são dados sensíveis com acesso restrito.

## API e convenções

Base: `/api/v1`. Autenticação `Authorization: Bearer <access_token>`. Paginação cursor-based. Datas em ISO-8601 UTC; o perfil define exibição local. Erros seguem RFC 9457 (`type`, `title`, `status`, `detail`, `instance`, `errors`). Escritas aceitam `Idempotency-Key`.

| Grupo | Exemplos |
|---|---|
| Identidade | `POST /auth/register`, `/auth/token`, `/auth/refresh`, `DELETE /me` |
| Perfil | `GET/PATCH /me/profile`, `GET/POST /me/consents` |
| Treinos | `GET/POST /training/plans`, `POST /training/sessions`, `PATCH /training/sessions/{id}` |
| Bem-estar | `GET/POST /wellbeing/check-ins`, `GET /wellbeing/summary` |
| Jogos | `GET/POST /matches`, `POST /matches/{id}/events` |
| Metas | `GET/POST /goals`, `POST /goals/{id}/progress` |
| Insights | `GET /insights/dashboard`, `/insights/weekly-report` |
| IA | `POST /ai/conversations`, `/ai/conversations/{id}/messages` |
| Privacidade | `POST /privacy/export`, `POST /privacy/deletion-request` |

## Autorização, privacidade e IA

- Access JWT curto (15 min) + refresh rotativo, revogável e armazenado de forma segura; senha com Argon2id; MFA preparado para Coach/Clubes.
- RBAC + autorização por objeto: atleta só acessa seus recursos; coach somente relação ativa e consentida; administradores não leem conteúdo sensível por padrão.
- TLS ponta a ponta, chaves fora do repositório, criptografia em repouso, URLs assinadas para mídia, CSP/rate limit e validação estrita de entrada.
- LGPD: mapa de dados, base legal e finalidade por campo; consentimento granular para IA, mídia e compartilhamento; exportação portátil; retenção definida; DPA com fornecedores.
- Atlas IA recebe contexto mínimo, filtra PII desnecessária, registra versão de prompt/política e não executa ações irreversíveis. Classificador de risco encaminha sintomas graves para orientação de urgência local; não prescreve tratamento.

## Qualidade, CI/CD e deploy

Pipeline GitHub Actions: lint/format → testes unitários → testes de integração com Postgres/Redis efêmeros → SAST/dependency scan → build de imagem → contrato OpenAPI → deploy em staging → smoke/E2E → promoção manual para produção. Branch protection, revisão obrigatória e migrations revisadas.

Docker local reproduz API, worker, Postgres e Redis. Produção em containers gerenciados, banco com backup diário/PITR, storage com lifecycle, ambientes isolados, secrets manager e infraestrutura como código. Observabilidade: Sentry, logs estruturados sem segredos, OpenTelemetry, dashboards de RED/USE e alertas com runbooks. Definir RPO de 24h e RTO de 4h no MVP; revisar antes de escalar.

