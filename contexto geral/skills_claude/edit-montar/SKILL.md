---
name: edit-montar
description: "Monta a base de cada corte: enquadramento 9:16 ou janela 4:5 no pregador, cenas da igreja (b-roll), cor e áudio com a música no nível certo, e confere os quadros antes de qualquer render. Use em /edit-montar, após a edit-estilo, corte a corte."
---

# edit-montar

Gera a base (`base_v2.mp4` + áudio + tempos) de um corte e confere. Não renderiza o vídeo final.

- **Lê:** `_CLAUDE/<id>.json`, `_CLAUDE/mapa.md`, perfil (`estilo-camera.md`, `estilo-cortes.md`, `estilo-som.md`).
- **Escreve:** `motion/<projeto>/<id>/midia/` (fala_src, broll, audio_v2.wav, base_v2.mp4), `tempos_v2.json`; atualiza o JSON do corte.
- **Próximo passo:** `/edit-entregar` (mesmo corte)

Se a `edit-estilo` não estiver `concluido`, pare e sugira terminá-la.

## Scripts (testados em 17/11)
| Script | O que faz | Chaves do JSON |
|---|---|---|
| `scripts/emendar_trechos.py <json> <pasta>` | junta vários trechos em `fala_src.mp4` (corte seco + cruzamento de áudio 0,3 s) | `trechos` |
| `scripts/corte_culto_louvor.py <json> <pasta>` | base: recorte, zoom, b-roll, cor, áudio, tempos por palavra | `ini/fim/extra`, `linhas`, `planos` ou `seguir`+`cx_mao`, `broll` [ini,fim,tempo_no_culto,cx], `louvor` {ini,dif_db,insertos} ou `musica` {arquivo,ini,dif_db} ou nada (áudio ao vivo), `estilo`, `grade`, `abertura`, `titulos`, `destaque`, `refs`, `sobre` |
| `scripts/cortes_plano.py` / `cortes_prontos.py` | estilo claro / vídeo já cortado pelo Matheus | ver cabeçalho |
| `scripts/smv_base_vertical.py` | SMV: recorte 9:16 por saliência | `SMV/edicao/planos.json` |

## Ofício
- **Enquadramento:** pregador parado → `planos` [t, cx] por troca de câmera. Pregador que anda, luz azul ou pele escura → `seguir: true` + `cx_mao` medido à mão (quadros de 384 px, régua 5%, ponto 0,3 s depois do segundo redondo; a cada 1 s onde ele anda; a cada 0,2 s se ele cruza o palco rápido). Documentário usa janela 4:5 (mais folga).
- **B-roll:** só congregação adorando, conferindo o `cx` nos quadros do **próprio trecho extraído** (a folha de amostras errou). Música de estúdio → nenhuma boca cantando. Trecho fora de foco do feed → cobrir com b-roll.
- **Música:** voz -16 LUFS antes de misturar; música 13 dB abaixo (o script calibra e imprime `louvor vol`); sidechain leve.
- **Música de estúdio:** encaixar a entrada forte da faixa no clímax da fala (ex.: banda cheia no 1º "você é").
- Não rodar duas bases ao mesmo tempo (CPU e RAM).

## Passo a passo
1. Status. Escolher o corte (o 1º da série primeiro).
2. Folha de quadros do trecho (a cada 2 s, 384 px, régua) → `planos`/`cx_mao` e b-roll. Gravar no JSON por Python.
3. Base em segundo plano (~6–9 min; dizer o prazo).
4. Composição + **snapshot em 8–12 pontos** (`py -3.12 scripts/comp_cortes_4443.py motion/<projeto> . <id>` e `npx --prefix ../.. hyperframes snapshot . --at …` dentro da pasta do corte). Conferir rosto, texto, foco, b-roll.
5. Erro achado → corrigir o JSON, refazer a base, novo snapshot. Só passar adiante com os quadros certos.
6. Marcar o corte como `montado` no estado; sugerir `/edit-entregar`.

## Regras comuns
Antes de começar, leia `~/.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Nunca renderizar sem snapshot conferido.
