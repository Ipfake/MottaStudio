# Vídeo Dra. Bia 2: "Crise de birra intensa" (cliente à parte)

Pedido de 23/11/2026: "vamos colocar sem som de fundo e vamos deixar os espaços para os B-rolls igual o último que fizemos para ela". Feito pelo fluxo `/editar` (bia02). Perfil `contexto geral/perfis/bia/perfil.md`.

> **Revisão humana obrigatória antes de postar.** Assistir com fone, conferir a legenda (tema de saúde infantil) e a autorização de uso de imagem (LGPD).

## Arquivos
- **Entrega:** `BIA/cortes/bia02_crise_de_birra.mp4` (1080x1920, 9:16, 30 fps, H.264 + AAC), 2:40,9, só a voz, -14,0 LUFS, pico -2,2 dBFS, 311 MB. Render 20 min na pasta limpa.
- Bruto: `BIA/20261116_171233.mp4` (3:07, em pé no celular, rotação -90, VFR).
- Estado: `BIA/_CLAUDE/projeto.json` (corte `bia02`); corte: `BIA/_CLAUDE/bia02.json`; mapa: `BIA/_CLAUDE/mapa.md` (seção bia02); transcrição: `transcricao_colada_bia02.txt` → `transcricao_limpa_bia02.txt`.
- Composição: `motion/bia/bia02/` (render feito na pasta limpa `motion/bia/bia02_render/`). Prévias de estilo: `motion/previas_bia02/previas_estilo_bia02.jpg`.

## Trechos (tempo no bruto)
| Trecho | Bruto | O que tem |
|---|---|---|
| 1 | 0:02,5 – 0:40,2 | gancho até "…mantenha os limites com tranquilidade." |
| 2 | 1:03,0 – 3:06,0 | **2ª tomada** de "Mas se ela começa a gritar…" até o fim |

Fora: mão desfocada no começo; 1ª tomada de "Mas se ela começa a gritar… tensão" (0:40–1:00, achada por correlação do espectro, deslocamento ~20,5 s); pausas e inclinação para a câmera (1:00–1:03); silêncio final. Emenda: fusão de 0,25 s + pausa congelada de 0,45 s (igual ao bia01) em 0:37,9.

## Estilo (escolhido entre 3 prévias: B · karaokê)
- Gancho 0:00–0:08,7: tela dividida com **espaço vazio no topo** (para o B-roll do Matheus) + "a forma como você reage" (Outfit 300 branco) / "FAZ TODA A DIFERENÇA" (Archivo 900 coral). Sai num movimento só de 0,45 s.
- Legenda **karaokê** em uma linha (≤ ~26 letras), a 1330 px: frase em creme 42%, palavra falada acende em creme; palavras-tema em coral com sublinhado (calma, limites, segurança, sentimento, acolhimento, frustração, controle, crise).
- Nome em 2:17: "eu sou a / Dra. Beatriz / PEDIATRA E NEURODESENVOLVIMENTO INFANTIL" a 1260 px.
- Recorte 760x1351 (x 55, y 170), zoom 1,0/1,12 nas pausas (a partir de 0:08), cor do perfil. Sem trilha, sem cartão final.

## Espaços de B-roll (tempo no vídeo final; fica só ela, o Matheus encaixa no editor)
| Espaço | Tempo | Duração | Tipo | Fala |
|---|---|---|---|---|
| Gancho | 0:00,0–0:08,7 | 8,7 s | área 1080x~850 no topo (sobe em 0:08,7–0:09,2) | "Se o seu filho começar a ter uma crise de birra intensa…" |
| 1 | 0:38,9–0:42,3 | 3,4 s | tela cheia | "gritar intensamente, chorar sem conseguir parar, se jogar no chão" |
| 2 | 1:08,8–1:12,0 | 3,2 s | janela | "reduza os estímulos ao redor" |
| 3 | 1:13,3–1:16,5 | 3,2 s | tela cheia | "priorize a segurança" |
| 4 | 1:46,4–1:49,6 | 3,2 s | janela | "converse sobre o que aconteceu" |
| 5 | 1:57,7–2:01,2 | 3,5 s | tela cheia | "evite gritar, ameaçar ou humilhar" |
| 6 | 2:14,0–2:17,0 | 3,0 s | tela cheia | "a maneira como a família enfrenta esses momentos" (termina antes do nome) |

B-roll em tela cheia por cima cobre a legenda desses trechos.

## Conferir antes de postar
- **Fala sem transcrição** (vídeo final ~0:55,6–1:00, bruto 1:20,7–1:25): sem legenda; o Matheus vai dizer a frase.
- Corrigidos na legenda: "nem **atender**" (transcrição: "tender"), "orientações **fundamentadas**" ("fundamentais"). "não ensinam estratégia saudável" ficou como ela disse.
- Emenda em 0:37,9 (fone e imagem): fusão no mesmo enquadramento.
- Tempos dos espaços foram estimados pela fala; confira no editor se a imagem cobre a frase certa.

## Feito no caminho
- `bia_base.py`: caminho sem trilha (`musica` não-objeto → só a voz em -14 LUFS) e limiar de pausa por vídeo (`estilo.pausas_db`; aqui -30 dB, o piso de ruído deste celular é alto).
- `comp_bia.py`: eventos, gancho só texto, karaokê e espaços com tempo direto lidos do JSON (o bia01 continua igual).
- Quadros: legenda de 2 linhas caía no broche com o zoom → uma linha; nome encostava no queixo → desceu para 1260 px; espaço 6 invadia o nome → termina em 2:17,0.
