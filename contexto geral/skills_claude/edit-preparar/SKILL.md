---
name: edit-preparar
description: "Prepara o vídeo para o Claude ler: inventário (duração, fps, resolução), transcrição do YouTube limpa com tempo, mapa do culto (louvor, avisos, oferta, pregação) e folhas de quadros com as melhores cenas. Use em /edit-preparar, após a edit-iniciar."
---

# edit-preparar

Transforma o bruto em material legível. Não escolhe trechos nem estilo.

- **Lê:** `_CLAUDE/projeto.json`, `_CLAUDE/pedido.md`, o vídeo e a transcrição colada do YouTube.
- **Escreve:** `_CLAUDE/transcricao_limpa.txt`, `_CLAUDE/mapa.md` (mapa do culto + cenas boas), folhas em `_CLAUDE/folhas/`, bloco `midia` no estado.
- **Próximo passo:** `/edit-trechos` (ou `/edit-estilo` se for SMV já cortado)

Se a `edit-iniciar` não estiver `concluido`, pare e sugira terminá-la.

## Ofício
- **Sem Whisper** (rede bloqueia o huggingface). A base é a transcrição colada do YouTube. Os tempos dela vêm 0,2–1 s fora da voz: as etapas seguintes prendem as frases na voz real (silencedetect ou espectrograma).
- **Inventário (ffprobe):** duração, fps real, resolução, áudio. Material típico do culto: 1280x720 (ou 640x360, que não aguenta 9:16 tela cheia — usar quadro 1080 ou janela). Áudio quase mono: a banda toca por baixo da fala.
- **Mapa do culto:** onde está cada bloco (louvor, avisos, oferta com faixa na tela — não usar, Ceia, pregação). Use as linhas da transcrição + folha de quadros a cada 20 s.
- **Cenas boas para b-roll** (anotar tempo e posição): congregação adorando (braço erguido, mão no peito, mãos levantadas, silhuetas), ministra/cantora em plano médio, planos abertos bonitos. Marcar também o que evitar: plano fora de foco, faixa de oferta, pessoa vetada (lista em `aprendizados.md` "Fotos que NÃO podem mais ser usadas").
- **Erros prováveis da transcrição** (ex.: "seia"/ceia, "leia"/lenha, nomes) vão para uma lista de conferência no `mapa.md`.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `scripts/limpar_transcricao.py` | transcrição do YouTube → linhas `[HH:MM:SS] texto`, checa a ordem dos tempos | rótulos de acessibilidade ("1 hora, 1 minuto…") misturados no texto |
| folha de quadros (inline, ver `aprendizados.md`) | quadros a cada N s com o tempo escrito | `-ss` antes do `-i` (rápido); nome de arquivo com acento: ler saída com `encoding="utf-8", errors="replace"` |

## Passo a passo
1. Status (`py -3.12 scripts/ver.py <pasta> status`).
2. Inventário e transcrição limpa.
3. Mapa do culto e folhas de quadros (louvor e pregação). Mostrar as folhas só se o Matheus quiser.
4. Resumo no chat: blocos do culto com horários, onde está a pregação, 5–10 cenas boas de b-roll, termos a conferir. Marcar `concluido` (etapa sem aprovação de estilo) e sugerir `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `~/.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Português, curto.
