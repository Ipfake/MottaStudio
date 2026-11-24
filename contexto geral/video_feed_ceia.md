# Vídeo de feed: Ceia do Senhor (Presb. Daniel)

Feito em 10/11/2026 com FFmpeg (cortes, cor e áudio) e HyperFrames (texto animado e tela final), no mesmo padrão do vídeo v2 aprovado (`video_feed_louvor_ministracao.md`).

| Versão | Arquivo | Formato | Projeto editável |
|---|---|---|---|
| Feed 16:9 | `videos_feed/feed_ceia_do_senhor.mp4` | 1280x720, 66,5 s, -14 LUFS | `motion/feed_ceia/` |
| Vertical (Reels/Stories) | `videos_feed/feed_ceia_vertical.mp4` | 1080x1920, mesmos planos e mesmo áudio | `motion/feed_ceia_vertical/` |

> **Correção do final (10/11, pedido do Matheus):** as frases gigantes de 0:51 a 1:00 agora entram no início real de cada fala ("Jesus me substituiu" 0:51,8; "Me substituiu" 0:54,2; "E eu vivo" 0:56,2; "Pra glória dele" 0:57,6). Depois da última frase entra a vibração da igreja, e o som ao vivo do cálice cruza com a música em 1,2 s. O Matheus aprovou manter a referência "Lucas 22".

> **Revisão humana obrigatória antes de postar.** Assista e ouça o vídeo inteiro, confira a sincronia das legendas e a autorização de imagem das pessoas.

## Roteiro (tempo no vídeo → tempo no culto)

| No vídeo | Parte | Trecho do culto | Texto na tela |
|---|---|---|---|
| 0:00–0:05 | Abertura | Flashes P&B da Ceia + música 1:23:56 | "A CEIA / DO SENHOR" |
| 0:05–0:17 | Fala do Daniel | 1:10:33–1:10:46 | "Um lembrete constante / do custo da nossa redenção... foi moído / para nos dar redenção." |
| 0:17–0:20 | Respiro musical | "A morte vencestes" | (sem texto) |
| 0:20–0:35 | Pão (som ao vivo) | 1:24:51–1:25:06 | "Isto é / o meu corpo... Façam isso / em memória de mim." + LUCAS 22.19 |
| 0:35–0:48 | Cálice (som ao vivo) | 1:26:13–1:26:27 | "Esse cálice é / a nova aliança / no meu sangue" + LUCAS 22.20 |
| 0:49–0:59 | Fala do Daniel | 1:13:40–1:13:52 (sem o "Fala assim:") | "Jesus me / substituiu. ... E eu vivo / pra glória dele." |
| 0:59–1:06 | Encerramento | Música 1:25:38–1:25:57 | Tela final com a logo e o @ (a partir de 1:01) |

## Música
"A morte vencestes", cantada pelo ministério de louvor na própria Ceia. A cama musical usa só trechos cantados **sem fala** (1:23:56 e 1:25:38) e abaixa sozinha quando o Daniel fala. No pão e no cálice entra o som original, que já tem a música por baixo.

## Pontos para conferir
1. **Sincronia no pão e no cálice:** nesses trechos a música toca junto com a fala. Medi as pausas isolando a voz pelo canal central, então a precisão é menor que nas outras falas (cerca de 0,3 s).
2. **Referência bíblica:** "Lucas 22.19" e "Lucas 22.20" foram adicionados por mim, porque o texto lido é dessas passagens. O Daniel não citou a referência. Se preferir, tiro.
3. **Direito autoral:** a música é uma canção conhecida, cantada ao vivo. O Instagram pode silenciar ou limitar o alcance.
4. **Uso de imagem (LGPD):** aparecem as irmãs servindo e tomando a Ceia, as cantoras e a igreja. Confirme a autorização. A irmã de branco sentada na frente do púlpito ficou fora do quadro.
5. **Resolução:** a gravação é 640x360. Os planos fechados no pregador ampliam bastante e ficam mais suaves.

## Scripts (pasta temporária da sessão, cópia da lógica aqui)
- `edl_ceia.py`: planos, cor, recortes e mixagem (voz + cama com sidechain + som ao vivo).
- `comp_ceia.py`: composição HyperFrames (16:9 ou `v` para vertical).
- `edl_vertical_ceia.py`: versão vertical com quadrado por plano (recorte fixo no pregador).
