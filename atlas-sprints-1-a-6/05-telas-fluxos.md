# 05 — Telas, Fluxos e Jornada

## Navegação do aplicativo

```text
Inicialização → Autenticação → Onboarding → Dashboard
Dashboard ↔ Treinos ↔ Calendário ↔ Insights ↔ Perfil
                         ↘ check-in / jogo / meta / IA / configurações
```

Barra inferior no MVP: **Hoje**, **Treinar**, **Progresso**, **Calendário**, **Perfil**. Ações de registro contextual aparecem como FAB/ação primária na tela correspondente, nunca como menu sobrecarregado.

## Jornada do atleta

| Etapa | Necessidade | Experiência Atlas | Sinal de sucesso |
|---|---|---|---|
| Descoberta | confiar que o app é para futebol e sua realidade | proposta clara, privacidade e desafio inicial | instala e inicia cadastro |
| Ativação | começar sem planejamento complexo | onboarding de 3–5 min e primeira meta | registra primeira atividade |
| Rotina | manter constância | agenda, check-ins e replanejamento | 2+ ações úteis/semana |
| Reflexão | entender progresso | resumo semanal e tendências explicadas | abre insight e ajusta plano |
| Evolução | celebrar e decidir próximo passo | metas concluídas, história e novos ciclos | cria novo objetivo |
| Comunidade (opt-in) | pertencer sem pressão | desafio privado/coach e League equilibrada | participa voluntariamente |

## Especificação de telas

| Tela | Objetivo e componentes | Estados/validações |
|---|---|---|
| Splash/boot | restaurar sessão, migrar cache, checar manutenção | offline: permite cache e mostra status; sessão inválida: login |
| Cadastro e login | email/senha, SSO futuro, recuperação, termos | senha forte, rate limit, erros não enumeram contas |
| Consentimentos | finalidade, política, IA/mídia opcionais | obrigatório só o necessário; revogação explicada |
| Onboarding | nome, data nascimento, posição, nível, objetivo, agenda | idade dentro de política; salvar progresso; pular apenas campos opcionais |
| Hoje (dashboard) | saudação, treino/recuperação de hoje, meta, check-in, resumo | primeiro uso: guia; sem plano: CTA para criar; dados atrasados destacados sem culpa |
| Perfil | posição, preferências, evolução, linha do tempo | edição com confirmação ao descartar; visibilidade por item |
| Lista de treinos | semana, filtros, templates, status | vazia: criar plano/template; sincronização pendente visível |
| Detalhe de treino | objetivo, exercícios, instruções, duração, adaptações | conteúdo indisponível/arquivado; aviso de contraindicação informativa |
| Sessão ativa | cronômetro, série, descanso, esforço, pausar/finalizar | saída pede confirmação; duração e RPE obrigatórios na conclusão; fila offline |
| Resumo pós-treino | carga, esforço, sensação, próxima ação | dor alta: orientação de prudência e possibilidade de cancelar plano |
| Jogos | lista e filtros por temporada | vazio: registrar primeiro jogo |
| Registrar jogo | data, minutos, posição, eventos, avaliação e nota | minutos 0–180; eventos consistentes; campos sensíveis opcionais |
| Calendário | agenda, treinos, jogos, metas e check-ins | conflito mostra alternativas; mover não apaga sessão concluída |
| Metas | ativas/concluídas, progresso, criar/editar | alvo positivo, unidade coerente, prazo futuro; confirmar arquivamento |
| Check-in bem-estar | sono, recuperação, dor, humor opcional | máximo uma vez/dia editável; dor crítica oferece orientação de emergência local |
| Progresso/estatísticas | cartões, gráficos, período e explicações | período sem dados: explica como gerar dados; toggle de privacidade |
| Linha do tempo | marcos, fotos/vídeos e filtros | upload com tamanho/formato; visibilidade padrão privada |
| Atlas IA | chat, sugestões de pergunta, contexto usado, fontes internas | aviso de limites; bloqueio para urgência; apagar conversa; feedback 👍/👎 |
| League (P2) | nível, XP, desafios e conquistas | opt-in, regra/temporada versionada, sem ranking global no lançamento |
| Notificações | caixa de entrada, configurações por categoria | deep link seguro; desativar categoria; horários silenciosos |
| Configurações | conta, aparência, unidades, privacidade, exportar/apagar | confirmação e autenticação recente em ações sensíveis |

## Fluxos críticos

### Concluir treino

1. Atleta abre sessão planejada ou inicia avulsa.
2. Marca progresso e pode ajustar volume; alterações são registradas.
3. Informa RPE e check-in pós-treino; dor é opcional, mas campos são explicados.
4. App grava localmente, exibe resumo imediatamente e sincroniza em segundo plano.
5. Servidor aceita uma única vez pela chave de idempotência, atualiza meta/insights e agenda resumo quando adequado.

### Sinal de bem-estar preocupante

1. Atleta registra dor elevada/sinal relevante.
2. App mostra linguagem segura: parar se houver risco, procurar atendimento apropriado em caso de sintomas graves.
3. Sessões futuras recebem sugestão de revisão, nunca uma imposição médica.
4. Não há diagnóstico, rótulo clínico ou compartilhamento automático com coach.

### Atlas IA

1. Atleta dá consentimento específico e faz pergunta.
2. Backend seleciona apenas dados necessários e aplica políticas de conteúdo/risco.
3. Resposta explica que dados foram considerados, sugere ação segura e permite avaliação.
4. Conversa é retida conforme política escolhida e pode ser excluída pelo atleta.

