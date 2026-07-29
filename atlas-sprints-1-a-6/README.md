# ATLAS — Produto e Engenharia

> **Construa o atleta que você quer ser.**

## Estado da implementação

Os Sprints 1–5 estão implementados. A fundação executável está em `backend/` (Django/DRF, JWT, perfil, metas, treinos, calendário, bem-estar e insights) e `mobile/` (Flutter, Riverpod, GoRouter, ativação, treino, rotina e progresso). Consulte `backend/README.md` para execução com Docker.

O Sprint 6 preparou essa base para um beta fechado. Veja o [checklist de prontidão](07-beta-readiness.md).

Esta é a documentação fundacional do Atlas. Ela precede qualquer implementação e deve ser atualizada por meio de ADRs (Architecture Decision Records) quando uma decisão relevante mudar.

## Princípios de execução

1. Entregar por sprint, com escopo fechado, métricas e critérios de saída.
2. Não lançar um módulo sem estados vazios, erro, carregamento, acessibilidade, analytics e testes compatíveis com o risco.
3. Construir primeiro o ciclo de valor: registrar → entender → agir → acompanhar.
4. IA é assistiva: explica recomendações, pede contexto e nunca diagnostica nem substitui profissional de saúde.
5. Privacidade de menores e dados de saúde é requisito de produto, não detalhe técnico.

## Índice

- [01 — Produto](01-produto.md)
- [02 — Requisitos e backlog](02-requisitos-backlog.md)
- [03 — Arquitetura e operação](03-arquitetura.md)
- [04 — Design System](04-design-system.md)
- [05 — Telas e fluxos](05-telas-fluxos.md)
- [06 — Roadmap e sprints](06-roadmap-sprints.md)

## Decisão de escopo inicial

O MVP atende atletas individuais de futebol, inicialmente maiores de 16 anos, em português (pt-BR), com foco em treino, rotina, metas, registro de jogos e evolução. Coach, clubes, League social, Vision e integrações de wearables são desenhados agora, mas chegam de forma progressiva. Isso preserva a ambição sem comprometer a qualidade do primeiro lançamento.

## Métricas norteadoras

| Métrica | Definição | Meta de MVP |
|---|---|---|
| Ativação | concluiu onboarding e registrou primeiro plano/treino em 48h | ≥ 55% |
| Retenção semanal | atleta ativo na semana seguinte à ativação | ≥ 35% |
| Aderência | treinos concluídos / treinos planejados | ≥ 60% |
| Valor percebido | atletas que visualizam insight ou progresso semanal | ≥ 50% |
| Segurança | incidentes graves de privacidade | 0 |
