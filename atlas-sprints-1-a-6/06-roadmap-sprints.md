# 06 — Roadmap, Sprints e Governança

## Roadmap por horizontes

| Horizonte | Resultado | Critério para avançar |
|---|---|---|
| 0 — Fundação (0–6 semanas) | sistema de design, arquitetura executável, identidade e jornada base | segurança, acessibilidade e fluxos P0 validados em staging |
| 1 — MVP fechado (7–14 semanas) | treino, rotina, metas, calendário e histórico individual | beta com ativação/retencão mensuráveis e nenhum incidente crítico |
| 2 — Inteligência (15–22 semanas) | insights e Atlas IA com consentimento/guardrails | avaliações qualitativas positivas e auditoria de risco aprovada |
| 3 — Comunidade (23–30 semanas) | League privada e Coach inicial | regras anti-abuso e autorização por objeto comprovadas |
| 4 — Plataforma (após validação) | Web, Clubes, Vision e integrações | capacidade, conformidade e modelo comercial validados |

## Plano de sprints (duas semanas)

| Sprint | Objetivo | Entregáveis / saída |
|---:|---|---|
| 0 | Descoberta e alicerce | ADRs, mapa LGPD, threat model, métricas, protótipo navegável e backlog refinado |
| 1 | Identidade confiável | auth, perfil, consentimentos, design tokens, CI mínimo; testes de autorização |
| 2 | Ativação | onboarding, disponibilidade, meta inicial, dashboard vazio/primeiro valor; analytics de funil |
| 3 | Treino | catálogo mínimo, sessão, RPE, histórico e offline; E2E concluir treino |
| 4 | Rotina segura | calendário, metas, check-ins, notificações; revisão de linguagem de saúde |
| 5 | Entendimento | dashboard de métricas, tendência, resumo semanal e exportação de dados |
| 6 | Beta de qualidade | hardening, performance, acessibilidade, observabilidade, suporte e piloto fechado |
| 7 | Jogos e história | registro de partidas, timeline e mídia privada |
| 8 | Atlas IA beta | contexto mínimo, guardrails, feedback e auditoria de prompts |
| 9 | League privada | XP por hábitos, níveis, conquistas e desafios; análise anti-gaming |
| 10 | Coach alpha | convite, consentimento, painel de adesão e feedback |

## Definition of Ready / Done

**Ready:** problema e métrica definidos; design aprovado; regras e exceções mapeadas; eventos de analytics; dependências resolvidas; riscos de privacidade avaliados.

**Done:** implementação revisada; testes pertinentes passando; critérios de aceitação validados; estados loading/erro/vazio; acessibilidade conferida; observabilidade e documentação atualizadas; migração reversível ou plano de rollback; Product Manager aprovou em staging.

## Riscos e decisões de gestão

| Risco | Mitigação |
|---|---|
| Escopo enciclopédico | MVP com ciclo de valor; módulos P2/P3 atrás de feature flags |
| IA alucinar ou aconselhar indevidamente | guardrails, contexto mínimo, explicabilidade, avaliação humana e limites explícitos |
| Dados sensíveis/menores | DPIA, consentimento, RBAC, retenção e revisão jurídica antes de abrir a faixa etária |
| Gamificação gerar excesso | XP com teto, pontos para recuperação e mensagens que desencorajam sobrecarga |
| Dependência de fornecedor | interfaces de storage/IA/notificação, exportação e contratos auditados |
| Métricas de vaidade | decisões guiadas por ativação, retenção, aderência e segurança |

## Próximo passo recomendado

Executar o **Sprint 0** antes de escrever produção: validar as personas com 8–12 atletas e 3–5 treinadores, testar o protótipo dos fluxos de onboarding/treino/check-in, finalizar o mapa de dados LGPD e registrar ADRs de autenticação, IA e storage. Ao final, congelar o escopo de Sprints 1–3 e só então iniciar o primeiro incremento técnico.

