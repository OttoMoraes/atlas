# 04 — Design System Atlas

## Direção visual

O Atlas deve parecer um parceiro de alto desempenho: calmo, preciso, energético em momentos de conquista e nunca agressivo. Interface escura como padrão opcional, superfícies limpas, dados legíveis e feedback humano.

## Tokens fundamentais

| Token | Claro | Escuro | Uso |
|---|---|---|---|
| `primary` | #126B5A | #50D5B4 | ação principal, progresso |
| `secondary` | #1D4ED8 | #8AB4FF | links, dados informativos |
| `accent` | #F59E0B | #FBBF24 | conquista/atenção positiva |
| `danger` | #B42318 | #FFB4AB | erro e risco; nunca para “fracasso” |
| `background` | #F7F8F7 | #101513 | fundo |
| `surface` | #FFFFFF | #19201D | cards e campos |
| `on-surface` | #18201C | #E7ECE8 | texto principal |
| `outline` | #718078 | #89958E | bordas e estados desabilitados |

Aplicar contraste mínimo 4,5:1 em texto normal e não depender somente de cor. Os valores serão implementados como `ColorScheme` Material 3 e tokens semânticos — nunca cores soltas em telas.

## Tipografia, layout e ícones

- Fonte: **Inter** para UI e números; fallback de sistema. Numerais tabulares em tabelas/gráficos.
- Escala: Display 32/40 semibold; H1 24/32 semibold; H2 20/28; title 16/24 medium; body 14/20; label 12/16 medium.
- Grid de 4 px: 4, 8, 12, 16, 24, 32, 48. Margem móvel 16, desktop 24–32; raio 12 (card), 10 (campo), 999 (chip).
- Ícones Material Symbols Rounded, 24 px padrão, rótulo textual em ações ambíguas; não desenhar ícones de marca sem licença.

## Componentes e estados

| Componente | Variações/estados |
|---|---|
| Button | primary, secondary, tonal, text, destructive; default/pressed/loading/disabled |
| Input | label sempre visível, ajuda, erro textual, sucesso; foco com anel 2 px |
| Card | resumo, ação, métrica, treino; pressionável apenas quando navega |
| Progress | linear, circular e meta; valor textual acessível |
| Chart | linha, barras, radar apenas quando justificável; tooltip + tabela/descrição alternativa |
| Bottom sheet | confirmação, seleção e ações contextuais; foco preso e fechamento explícito |
| Empty state | ilustração leve, causa clara e uma ação primária |
| Snackbar | feedback breve sem conter erro crítico ou ação única irreversível |

## Movimento e conteúdo

Animações de 150–250 ms, curva standard; reduzir/remover em “reduzir movimento”. Use movimento para continuidade de navegação e confirmação de conclusão, não para atrasar tarefas. Linguagem direta, sem promessas de performance, evitando tom punitivo: “Você pode ajustar o plano” em vez de “Você falhou”.

## Regras de gráficos

Sempre indicar período, unidade, fonte e dado ausente. Tendência não é causalidade. Mostrar comparação com a própria linha de base; permitir ocultar dados de bem-estar. Cada gráfico precisa de alternativa em lista ou texto para leitor de tela.

