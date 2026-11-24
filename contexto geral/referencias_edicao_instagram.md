# Referências de edição para Instagram (base/videos inst)

Análise de 4 vídeos de referência enviados pelo Matheus em 10/11/2026, para não repetir a "edição porca" do primeiro vídeo de feed. Medições feitas com ffmpeg (detecção de corte e loudness) e folhas de quadros.

## Números
| Vídeo | Formato | Duração | Cortes | Tempo médio por plano | Volume |
|---|---|---|---|---|---|
| 10.15.55 | 9:16 (720x1280) | 58 s | 17 | 3,2 s | sem trilha de áudio |
| 10.15.56 | 16:9 (1276x718) | 53 s | 30 | 1,7 s | -14 LUFS |
| 10.15.57 (1) | 16:9 (1280x712) | 30 s | 25 | 1,1 s | -14 LUFS |
| 10.15.57 | 9:16 (720x1280) | 72 s | 47 | 1,5 s | -14 LUFS |

## O padrão que se repete
1. **Ritmo:** um plano a cada 1,1 a 3,2 segundos. Nunca 15 a 20 segundos parados na mesma imagem.
2. **Voz sobre imagens:** a fala do pregador continua enquanto a imagem corta para o louvor, para a igreja adorando, para mãos, instrumentos e Bíblia. O pregador só aparece em parte do tempo.
3. **Música por baixo da voz:** o louvor fica de fundo, abaixa quando a voz entra e sobe nas pausas e no final.
4. **Imagem cheia:** tela cheia, sem faixa sobre fundo. Muitos closes (instrumentos, mãos, rostos) misturados com planos abertos.
5. **Cor:** cinematográfica, com azul nas sombras e pele quente. Trechos em preto e branco na abertura e em alguns momentos.
6. **Texto:**
   - frase-chave **gigante**, em letra condensada pesada, branca com uma palavra colorida (amarelo ou vermelho), às vezes atrás da pessoa;
   - no resto da fala, legenda **pequena**, quase palavra por palavra, centralizada embaixo.
7. **Abertura e final:** abre com uma sequência rápida de flashes, muitos cortes em menos de 2 segundos, e fecha com a logo.
8. **Volume:** -14 LUFS.

## O que eu fazia errado no vídeo v1
Eram trechos longos e inteiros, um depois do outro (louvor de 16 s, depois fala de 22 s, depois louvor). O vídeo ficava numa faixa pequena sobre fundo azul, só com legenda comum. Não havia b-roll, não havia música por baixo da voz e não havia texto cinético.

## Como aplicar (vídeo v2)
Script `edl_feed2.py`, que monta a lista de planos e o áudio, e `comp_feed2.py`, que faz a composição no HyperFrames. Projeto em `motion/feed_v2/`.
- Abertura com 8 flashes em P&B de 0,4 s, depois a cantora.
- Fala A e fala B com cortes a cada 1,6 a 2,8 s, alternando o pregador (com a boca sincronizada) e o louvor.
- Cama de louvor contínua, abaixada por sidechain cerca de 8 dB sob a voz.
- Frases gigantes em Archivo condensada (NÃO É POLÍTICO / É ESPIRITUAL / A CRUZ / DE SALVAÇÃO) e legenda pequena em Outfit.
- Formato 16:9 em 1280x720. A gravação de 640x360 não aguenta tela cheia vertical.

## Referências novas (IMG_4441 a IMG_4444, 10/11/2026): menos "dark"
O Matheus pediu para focar nestas e **sair do visual escuro** dos últimos vídeos.
- **Tela cheia 9:16, pregador bem fechado** (do peito para cima), sem painel nem fundo desfocado.
- **Cor clara e quente**, com pretos levantados e leve granulação de filme (4441, 4442). O fundo do palco aparece colorido, não preto.
- **Legenda palavra a palavra** (1 a 4 palavras), no meio da tela, na altura do peito. É pequena, branca e sem caixa.
- **Destaque** em serifada itálica maior (4444: "motivo", "nasceu") ou em cor (4442: azul; 4441: amarelo; 4443: caixa verde-oliva).
- **Gancho no início** com título de 2 a 3 linhas e uma palavra em destaque (4443: "A melhor *resposta* pro tolo").
- **Final:** assinatura ou cartão de perfil (4441: assinatura; 4444: cartão do Instagram e notificação "aproveita pra me seguir").
- **Abertura com b-roll** de paisagem e frase (4442: "Processo é preparação").
- **Como aplicar com a gravação 640x360:** cortar 202x360 no pregador e ampliar para 1080x1920. Granulação e cor clara disfarçam a ampliação. Centralizar no rosto de cada plano (detecção de rosto), porque o pregador anda pelo palco.
