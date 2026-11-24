---
name: edit-entregar
description: "Renderiza o corte final no HyperFrames (legenda, abertura, títulos, cartão final), mede o volume, entrega em cortes/ e registra o estilo usado, a ficha e os aprendizados. Também aplica as correções do Matheus em versão nova. Use em /edit-entregar, após a edit-montar, ou quando ele pedir ajuste num corte entregue."
---

# edit-entregar

Do corte montado e conferido ao MP4 entregue. Também é onde entram as revisões.

- **Lê:** `motion/<projeto>/<id>/` (base e tempos), `_CLAUDE/<id>.json`, `contexto geral/perfis/<perfil>/estilo-motion.md` e `identidade.md`.
- **Escreve:** `<pasta>/cortes/<id>_<titulo>.mp4` (versões `_v2`, `_v3`…), ficha em `contexto geral/<nome>.md`, linha em `contexto geral/estilos_video_usados.md`.
- **Próximo passo:** próximo corte (`/edit-montar`) ou fim do vídeo.

Se o corte não estiver `montado` com snapshot conferido, pare e volte à `edit-montar`.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `scripts/comp_cortes_4443.py <pasta_motion> . <ids>` | gera `index.html`: estilo IMG_4443 (marca-texto, abertura, títulos "VOCÊ É", `refs`) ou `"estilo": "documentario"` (faixas, karaokê) + cartão final | `.ref` precisa `align-items:flex-start`; linha da abertura com tamanho por nº de letras |
| `npx --prefix ../.. hyperframes render . -q standard -w 2 -o <saida>` | render final | ~8–10 min por minuto; um render por vez |
| `scripts/smv_comp.py` (`FORMATO=43`) | composição SMV | `#veu` precisa `top:auto` |
| medição | `ebur128` no arquivo final e no cartão | alvo -14 LUFS; cartão ~-21 |

Estilo novo do cardápio que ainda não existe: programar na composição, testar com snapshot e anotar aqui e no `cardapio-estilos.md`.

## Passo a passo
1. Status. Dizer o prazo realista (render + conferência + uma correção).
2. Render em segundo plano. Enquanto isso, nada pesado em paralelo.
3. Conferir: duração, 1080x1920 (ou o formato escolhido), LUFS total e do cartão.
4. Entregar no chat: caminho, duração, o que mudou, o que conferir de fone (emendas, música x voz), termos a conferir, **lembrete de revisão humana e LGPD**.
5. Registrar: linha em `estilos_video_usados.md`; ficha `.md` do vídeo em `contexto geral/` (trechos, arquivos, como foi feito, erros corrigidos); `layouts_usados.md` não (é de post).
6. Marcar o corte `aguardando_aprovacao`. 1º corte da série: esperar o "aprovado" antes de montar os outros (exceto se ele disser "pode fazer todos").

## Revisão
- O Matheus devolve com print ou tempo ("em 0:12 a legenda…"). Corrigir exatamente o ponto, conferir de perto, render novo com versão nova. Agrupar pedidos antes de renderizar.
- Pedido vago ("ficou estranho", "horrível"): diagnosticar pelos quadros e, se a direção não estiver clara, mostrar 2–3 opções antes de refazer.
- Todo erro ou acerto que vale para outros vídeos → `aprendizados.md` na hora.

## Aprovação
Marcar o corte `aprovado`; quando todos estiverem, a etapa vira `concluido`. Atualizar `COMECE_AQUI.md` §6 (pendências). Sugerir `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `~/.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca sobrescrever um vídeo entregue.
- Nunca mover, renomear ou apagar arquivos do projeto.
