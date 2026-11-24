# Cortes: "Uma herança melhor" (convidado Otho Rodegheri) — pregação + louvor de fundo

Culto completo: `convidado_otho/1- UMA HERANÇA MELHOR _ Otho Rodegheri.mp4` (2h23, 1280x720) + transcrição. Louvor de 1 a 34 min e de 49 min a 1h07; pregação de 1h08 a 2h20 (filho pródigo, Lucas 15).
Pedido (17/11): 3 cortes com o pregador falando e o ministério de louvor cantando de fundo, com algumas cenas da banda. Feito com os guias da skill `fluxo-de-edicao` (o Matheus escolheu "cortes já, com os guias"; a montagem do fluxo completo fica para depois).

> **Revisão humana obrigatória antes de postar.** Ouça com fone: voz x louvor, e confira as legendas. A música de fundo é uma versão ao vivo da banda (risco baixo de direitos autorais).

## Cortes aprovados
| # | Trecho | Música de fundo (e cenas da banda, sincronizadas) | Arquivo |
|---|---|---|---|
| 1 | 2:09:07–2:10:24 "Você acha que Deus te deve alguma coisa?… você é herdeiro de Deus, mais que vencedor" | "Teu fogo arde em mim / Sou teu templo, sou teu altar" (50:10) | `convidado_otho/cortes/corte_01_voce_e_herdeiro.mp4` (79,6 s) |
| 2 | 2:07:06–2:08:17 "carteira de trabalho x carteira de identidade" | "De que vale ter tudo e não ter nada" (2º louvor) | a fazer |
| 3 | 2:04:39–2:05:50 "investir no corpo morto" (reserva: 1:21:02 "pastor vira caçador") | "Toda eternidade está em tuas mãos" | a fazer |

Evitados de propósito: 2:13 "um furacão passou por essa casa… muitos filhos foram embora" (recado interno) e 1:41 "não colocou uma arma… chumbinho" (sensível).

## Como foi feito (corte 1)
- Áudio quase mono e banda tocando sob a fala: não dá para separar voz e banda, nem achar pausas. Por isso o trecho fica **contínuo** (sem jump cut, que faria o teclado ao vivo "pular").
- **Louvor de fundo + cenas da banda vêm do MESMO instante do culto** (o inserto mostra quem canta exatamente o que se ouve). Música calibrada 13 dB abaixo da voz normalizada e +3 dB durante os insertos.
- Planos 9:16 com centro conferido à mão; insertos: cantora (2x), dupla, baixo; cenas da igreja com as mãos estendidas já vinham do próprio culto.
- Declaração em títulos: "VOCÊ É" + palavra grande em Fraunces itálica (último, "mais que vencedor", em vermelho), sem legenda nesse trecho; abaixo do rosto (padding-top 880).
- Câmera (guia da skill): zoom 1,0/1,12 alternando a cada troca e punch de 7% → 3% em 0,3 s no último título.
- Scripts: `scripts/corte_culto_louvor.py` + `convidado_otho/_CLAUDE/corte_01.json`; composição `scripts/comp_cortes_4443.py` (agora com "titulos"). Projeto: `motion/cortes_otho/corte_01/`.
