# Cortes: "A urgência de uma reforma" (Presb. Daniel Alves)

Pregação de 12/11/2026 (vídeo em `presb_daniel_reforma/videoplayback.mp4`, 2h01, 640x360; pregação de 1:05:43 a 1:51). Cortes feitos em 13/11/2026.

> **Revisão humana obrigatória antes de postar.** Assista e ouça cada corte inteiro, confira as legendas contra a fala e a autorização de uso de imagem.

## Reels (pasta `presb_daniel_reforma/cortes/`), estilo claro do "Deus tem um plano"
| Corte | Trecho | Duração | Gancho |
|---|---|---|---|
| `corte_01.mp4` | 1:21:21–1:22:20 | 61,8 s | A reforma começa em *você* |
| `corte_02.mp4` | 1:29:35–1:30:22 | 49,3 s | Doa quem *doer* |
| `corte_03.mp4` | 1:27:22–1:28:26 | 66,9 s | A casa não manda no *dono* |
| `corte_04.mp4` | 1:37:53–1:38:48 | 57,7 s | Quando você canta *vem nesse lugar* |
| `corte_05.mp4` | 1:50:10–1:51:08 | 60,6 s | Não deixe a correria arrancar essa *certeza* |

Reservas não usadas: 1:40:50 (profundidade), 1:35:33 (martelo que esmiúça a pedra), 1:47:42 (Marta e Maria).

## Como foi feito
- Mesmo pipeline do "Deus tem um plano", agora parametrizado:
  - `CORTES_JSON=cortes_reforma.json py -3.12 scripts/cortes_plano.py presb_daniel_reforma/videoplayback.mp4 motion/cortes_reforma`
  - `CORTES_JSON=cortes_reforma.json SERIE="A urgencia de uma reforma" SERIE_ID=reforma py -3.12 scripts/comp_cortes_plano.py motion/cortes_reforma .`
  - `npx hyperframes render -q standard -w 2 -o renders/corte_XX.mp4 .` dentro de cada `motion/cortes_reforma/corte_XX`.
- Início e fim de cada corte medidos pelas pausas do áudio (silencedetect), sempre em fim de frase.
- Texto da transcrição com correções leves de erro de reconhecimento ("vira proão" → "vira pro irmão", "pó de olheiro" → "barro... oleiro", "com Atenaz" → "com a tenaz"). Gaguejos ("a a a o sofá") foram tirados.

## Pontos para conferir
1. Tempo de cada palavra pode variar cerca de 0,3 s (sem Whisper).
2. Resposta da congregação ("você é o templo") entra no áudio do corte 01.

## Versão no estilo IMG_4443 (13/11) — corte 01 em validação
- Arquivo: `presb_daniel_reforma/cortes/estilo_novo/corte_01_v2.mp4` (54,4 s, -14 LUFS).
- Abertura animada: "Você é o / *templo*" e "A reforma / começa em / *você*" (palavras surgindo do desfoque, itálica vermelha gigante, traço azul), sincronizada pelos picos de voz. As pausas em que a igreja repete foram cortadas (cortes secos com zoom alternado).
- Flash P&B creme no "Amém" antes de Hebreus; depois legenda pequena em caixa azul (palavra-chave em caixa vermelha); zoom 1,0/1,16 alternado nas pausas.
- Trilha própria (`scripts/trilha_pad.py`, pad em Ré maior Bm–G–D–A + sinos + reverb), abaixando sob a voz (sidechain). **Nível:** a 1ª versão ficou em -30 LUFS (15 dB abaixo da voz) e o Matheus achou que "quase não tem música"; agora fica ~7 dB abaixo da voz (volume 0.62, sidechain thr 0.05 ratio 2.5). Música escolhida pelo Matheus: "trilha criada por você".
- Scripts: `cortes_reforma_v2.json` (trechos mantidos, abertura, flash), `cortes_estilo4443.py` (base v2 + áudio), `comp_cortes_4443.py` (HyperFrames).
- Se aprovado: definir abertura e trechos dos cortes 02–05 no JSON v2 e gerar.

## Vídeos já cortados pelo Matheus, editados (14/11)
Pasta `presb_daniel_reforma/cortes/editados/` — estilo novo (IMG_4443) com trilha a ~7 dB abaixo da voz.
| Arquivo | Trecho da pregação | Duração | Abertura |
|---|---|---|---|
| `IMG_4513_editado.mp4` | 1:20:33–1:21:36 | 65,1 s | Por onde nós devemos começar essa *reforma?* |
| `IMG_4514_editado.mp4` | 1:27:46–1:28:26 | 43,0 s | Então o Espírito Santo, quando ele quiser fazer uma *reforma* / em nós, ele vai fazer, porque ele é o nosso *dono.* |
| `IMG_4515_editado.mp4` | 1:33:12–1:34:27 | 76,6 s | Eu ouço a *palavra,* mas se eu só ouvir a palavra, / não adianta, porque eu preciso *praticar* ela. |

- Os vídeos do Matheus vêm em 1080x1920 (HEVC, ~70 Mbps): muito mais nítidos que o 640x360 da transmissão.
- Localização na pregação por correlação do envelope de áudio com o `videoplayback.mp4` (sem deslocamento: ±0,03 s), para usar a transcrição.
- Scripts: `scripts/cortes_prontos.py` + `scripts/cortes_prontos_reforma.json` (base com zoom 1,0/1,12, flash e trilha) e `comp_cortes_4443.py` (lê os destaques do `tempos_v2.json`).
- A palavra vermelha da abertura fica <1 s antes do flash P&B. O Matheus aprovou assim (14/11).
- 15/11: trilha abaixada a pedido — voz normalizada antes da mistura e trilha 13 dB abaixo dela (antes estava no mesmo volume da voz; 10 dB ainda ficou alto). Só o áudio foi trocado; a versão anterior fica em `motion/cortes_prontos_reforma/<id>/renders/`.
- O computador suspendeu durante a noite e pausou a renderização; usar "manter acordado" em renders longos.
