# Montagem do fluxo de edição (Matheus · Livres em Cristo + SMV360°)

Fase atual: 7 (concluída) · Atualizado em 17/11/2026

> Base: `COMECE_AQUI.md`, `aprendizados.md`, `layouts_usados.md`, `referencias_edicao_instagram.md`. Não reinventar: os scripts testados em `scripts/` e o estilo aprovado são o ponto de partida.

## Ambiente (conferido em 17/11/2026)
- Windows 11 · Python 3.12.10 (`py -3.12`; cv2 5.0, numpy 2.5, Pillow 13) · FFmpeg 9.0.2 · Node 24.15 · Git 2.55 · HyperFrames em `motion/node_modules` · **sem GPU NVIDIA**
- Rede da empresa bloqueia huggingface.co: **sem Whisper / modelos baixados**. GitHub e PyPI funcionam.
- OpenCV sem haarcascade nem YuNet: seguir pessoa pela **cor de pele**.
- Instalado nesta montagem: nada.

## Decisões (propostas a partir do histórico; confirmar com o Matheus)
- Revisão: **vídeo pronto** (render FFmpeg + HyperFrames), ajustes pelo chat com print/tempo. ✅ confirmado 17/11
- Perfis: **dois** — `perfil-livres` e `perfil-smv`. ✅ confirmado 17/11
- Tipo e formato: Reels 9:16 de pregação (cortes), vídeo de feed 16:9/vertical (louvor + ministração), vídeos do cliente SMV (manter formato original, ex. 4:3).
- Pastas: cada vídeo na pasta do evento (ex. `convidado_otho/`) com `_CLAUDE/` (JSONs, transcrição limpa) e `cortes/`; ferramentas = `scripts/` + `motion/`; `.md` sempre em `contexto geral/`.
- Transcrição: transcrição colada do YouTube + `silencedetect`/espectrograma para prender as frases na voz real; palavra distribuída por letras. Sem Whisper.
- Notas faladas: não se aplica (material é culto gravado).
- Animação: HyperFrames (abertura tipográfica, legenda marca-texto, títulos, cartão final) — estilo IMG_4443.
- Câmera: zoom alternado 1,0/1,12 por troca de plano, punch na declaração final, enquadramento 9:16 por plano.
- Som: voz normalizada -16 LUFS antes da mistura; trilha `trilha_pad.py` ou louvor ao vivo do mesmo culto **13 dB abaixo**; sem faixa comercial.
- Revisões: Matheus aprova o 1º corte/estilo antes dos demais.
- **Variação obrigatória (17/11):** cada vídeo novo troca legenda e jeito de editar (`estilos_video_usados.md`). Na fase 5, o perfil guarda um **cardápio de estilos** (não um estilo único) e a etapa de motion escolhe um não usado recentemente; o script de composição precisa aceitar estilos de legenda diferentes.
- Nomes: skill mestra **/editar**, etapas com prefixo **edit-**. ✅ confirmado 17/11
- ⚠️ O Matheus quer mudar algo nas decisões de transcrição/motion/câmera/som/aprovação: aguardando o quê.

## Perfil (fase 3 concluída em 17/11)
- **Livres** → `contexto geral/perfis/livres/`: `identidade.md`, `cardapio-estilos.md` (4 estilos prontos + ideias), `estilo-camera.md`, `estilo-cortes.md`, `estilo-som.md`, `estilo-motion.md`. Tirado das referências já analisadas (`referencias_edicao_instagram.md`) e dos vídeos aprovados; sem nova coleta de referências.
- **SMV360°** → `contexto geral/perfis/smv/perfil.md` (inicial, 1 vídeo).

## Fluxo aprovado (fase 4, 17/11)
1. `/edit-iniciar` — pasta do vídeo, perfil (Livres/SMV), lê aprendizados e estilos usados, cria `_CLAUDE/projeto.json`.
2. `/edit-preparar` — transcrição do YouTube limpa, mapa do culto (louvor, oferta, pregação), folhas de quadros.
3. `/edit-trechos` — escolhe os trechos com o texto, bordas no espectrograma; Matheus aprova a lista.
4. `/edit-estilo` — escolhe estilo não usado + música; prévia em quadro parado com 2–3 opções; Matheus escolhe.
5. `/edit-montar` — base: enquadramento (cabeça/`cx_mao`), b-roll, cor, áudio; snapshot de conferência.
6. `/edit-entregar` — composição, conferência, render, LUFS, entrega e registro (estilos usados, aprendizados, ficha .md).
- Mais: `/editar` (skill mestra) e as regras comuns. SMV pula a etapa 3 quando o vídeo já vem cortado.

## Skills escritas
- [x] regras comuns → `~/.claude/skills/editar/regras-comuns.md`
- [x] skill mestra **/editar** → `~/.claude/skills/editar/SKILL.md`
- [x] edit-iniciar · edit-preparar · edit-trechos · edit-estilo · edit-montar · edit-entregar (`~/.claude/skills/edit-*/SKILL.md`)
- [ ] `scripts/ver.py` (script de estado): será escrito pela `edit-iniciar` no primeiro vídeo novo, como manda a skill.
- Fase 6 (teste) foi feita antes das skills, com os cortes do Otho; o primeiro vídeo novo pelo `/editar` serve de teste das skills.

## Fase 6 (teste) — andamento
- 17/11: corte 1 do Otho reprovado ("horrível": abertura vazando, cenas do louvor ruins). Refeito como `convidado_otho/cortes/corte_01_voce_e_herdeiro_v2.mp4`: abertura com tamanho automático, b-roll só de congregação adorando, música "Cristo + Tudo É Teu" (Fhop) 13 dB abaixo da voz, banda cheia entrando no 1º "você é". Aguardando aprovação antes dos cortes 2 e 3.
- 17/11: corte só do louvor (ministra de jardineira, 23:40–26:37): `convidado_otho/cortes/louvor_01_aonde_esta_o_sacrificio.mp4` (90,9 s). 5 trechos emendados (`scripts/emendar_trechos.py`), áudio do próprio louvor, 7 cenas da igreja nos planos abertos/fora de foco, ROMANOS 12.1. Config: `convidado_otho/_CLAUDE/louvor_01.json`. Aguardando o Matheus assistir. → **Aprovado** ("gostei"), com o pedido de variar estilo.
- 17/11: cortes 2 e 3 do Otho no **estilo documentário + karaokê** (escolhido entre 3 prévias): `convidado_otho/cortes/corte_02_carteira_de_identidade.mp4` (64 s) e `corte_03_investir_no_corpo_morto.mp4` (71,6 s). Novidades nos scripts: `"estilo": "documentario"` (janela 4:5, cor, zoom lento, karaokê), `"seguir"` + `"cx_mao"` (enquadramento com pontos à mão), `"louvor"` sem insertos. Lição da fase de teste: **prévia de estilo em quadro parado antes de montar** economiza render; enquadramento de pregador que anda é a parte mais trabalhosa.

## Próximo passo
Cortes de teste do Otho aprovados em 17/11 (1 v2, louvor, 2 e 3). Retomar a montagem: fase 3 (perfis Livres e SMV, com cardápio de estilos de `estilos_video_usados.md`) → fase 4 (plano de etapas) → fase 5 (escrever skills a partir dos scripts que já funcionam: `emendar_trechos.py`, `corte_culto_louvor.py`, `comp_cortes_4443.py`).
