# 02 — Requisitos, Casos de Uso e Backlog

## Limites do MVP

Inclui: conta, onboarding, perfil, plano e registro de treinos, jogos, metas, calendário, check-ins de sono/recuperação/dor, estatísticas pessoais, linha do tempo, notificações e Atlas IA em modo de orientação geral. Não inclui diagnóstico clínico, marketplace, vídeo por visão computacional, ranking público global, gestão completa de clubes ou prescrição por IA sem revisão.

## Requisitos funcionais

| ID | Requisito |
|---|---|
| RF-01 | criar conta, entrar, renovar sessão, sair e excluir conta |
| RF-02 | coletar perfil esportivo, posição, objetivos, disponibilidade e consentimentos no onboarding |
| RF-03 | criar, agendar, iniciar, pausar, concluir e avaliar treino |
| RF-04 | registrar jogo, minutos, posição, eventos e avaliação subjetiva |
| RF-05 | registrar sono, recuperação, dor e carga percebida; exibir orientação de prudência |
| RF-06 | criar metas com prazo, métrica, progresso e lembretes |
| RF-07 | exibir calendário consolidado e permitir replanejamento |
| RF-08 | mostrar tendências e comparações com o próprio histórico |
| RF-09 | manter linha do tempo de eventos e mídia autorizada |
| RF-10 | oferecer chat Atlas IA com contexto consentido, fontes de dados usadas e feedback |
| RF-11 | calcular XP e conquistas com regras versionadas; permitir saída da League |
| RF-12 | gerir preferências, privacidade, notificações, exportação e exclusão de dados |

## Requisitos não funcionais

| Categoria | Critério |
|---|---|
| Disponibilidade | API mensal ≥ 99,9% no lançamento público; jobs críticos com reprocessamento |
| Desempenho | p95 de leitura API < 400 ms e escrita < 700 ms, excluindo mídia/IA |
| Offline | registrar treino em fila local; sincronizar idempotentemente ao reconectar |
| Acessibilidade | WCAG 2.2 AA como referência, alvo de toque ≥ 44 px, contraste e leitor de tela |
| Privacidade | LGPD: finalidade, consentimento granular, exportação e exclusão verificável |
| Segurança | OWASP ASVS, TLS, criptografia em repouso, RBAC e trilha de auditoria |
| Observabilidade | logs estruturados, métricas, traces e alertas de erro/latência |
| Qualidade | cobertura orientada a risco: domínio/autorização críticos ≥ 90%; E2E dos fluxos essenciais |
| Localização | pt-BR no MVP; textos externalizados e unidades configuráveis |

## Casos de uso principais

| Caso | Ator | Fluxo de sucesso |
|---|---|---|
| UC-01 Ativar jornada | Atleta | cria conta → consente → completa perfil → escolhe meta → vê plano da semana |
| UC-02 Concluir treino | Atleta | inicia sessão → marca exercícios → registra esforço/dor → conclui → recebe resumo |
| UC-03 Registrar jogo | Atleta | cria partida → informa participação/eventos → avalia jogo → atualiza histórico |
| UC-04 Replanejar | Atleta | arrasta sessão no calendário → confirma conflito → plano é atualizado |
| UC-05 Consultar IA | Atleta | pergunta → IA informa contexto e limite → responde → atleta avalia utilidade |
| UC-06 Acompanhar grupo | Coach (futuro) | seleciona atleta autorizado → vê adesão → envia feedback → atleta recebe notificação |

## User stories e critérios de aceitação

| Prioridade | História | Aceitação |
|---|---|---|
| P0 | Como atleta, quero concluir meu onboarding para receber uma semana inicial adequada. | Dados obrigatórios validados; consentimentos separados; plano respeita disponibilidade; é possível editar depois. |
| P0 | Como atleta, quero registrar um treino em poucos passos. | Treino concluído com duração, RPE e status; duplicidade não cria duas sessões; funciona offline e sincroniza. |
| P0 | Como atleta, quero indicar dor ou fadiga para decidir com mais prudência. | Escala clara; sinais de alerta mostram orientação para interromper/procurar profissional; sem diagnóstico. |
| P0 | Como atleta, quero acompanhar uma meta para manter consistência. | Meta tem métrica, prazo e progresso; não permite data passada nem alvo inválido. |
| P0 | Como atleta, quero controlar meus dados. | Exportação e exclusão exigem autenticação recente; status de solicitação é rastreável. |
| P1 | Como atleta, quero registrar um jogo e refletir sobre ele. | Campos mínimos: data, adversário/opcional, minutos e avaliação; eventos são opcionais. |
| P1 | Como atleta, quero ver minha evolução sem ser comparado injustamente. | Gráficos têm período, unidade e baseline; sem ranking público por padrão. |
| P1 | Como atleta, quero perguntar à IA sobre minha rotina. | Resposta mostra dados considerados; recusa diagnóstico; conversa pode ser apagada. |
| P2 | Como coach, quero acompanhar atletas que me autorizaram. | Acesso por convite + consentimento; revogação remove acesso imediatamente. |

## Backlog priorizado

| Épico | P | Itens |
|---|---:|---|
| Fundação | P0 | design tokens, navegação, analytics, feature flags, tratamento de erro, acessibilidade |
| Identidade | P0 | cadastro/login, JWT, recuperação, perfil, consentimento, exclusão |
| Jornada inicial | P0 | onboarding, disponibilidade, posição, objetivo, primeiro plano |
| Treinos | P0 | catálogo, sessão, RPE, histórico, fila offline |
| Rotina e metas | P0 | calendário, metas, lembretes, check-ins de sono/recuperação/dor |
| Insights | P1 | dashboard, tendências, resumo semanal, índice explicável |
| Jogos e história | P1 | jogo, eventos, timeline, mídia com moderação/privacidade |
| Atlas IA | P1 | chat com RAG/guardrails, relatórios e feedback de resposta |
| League | P2 | XP, níveis, conquistas, desafios privados, temporadas |
| Coach | P2 | convite, grupo, planos, adesão, feedback |
| Vision e Clubes | P3 | análise de vídeo, administração, papéis organizacionais, dados agregados |

