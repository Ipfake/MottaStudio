# Vídeo Novembro Azul — academia SMV360° (cliente à parte da igreja)

Pedido de 16/11/2026: editar o vídeo da academia do Matheus (`SMV/lv_0_20261116131318.mp4`, 1920x1440 4:3, 67,6 s, já cortado e com música) com o texto do Novembro Azul e a logo animada no final. Formato escolhido: **Reels 9:16**.

> **Revisão humana obrigatória antes de postar.** Assistir com som e conferir o texto e a autorização de imagem das pessoas que aparecem.

## Arquivos
- `SMV/smv_novembro_azul_4x3_1920x1440.mp4`: **versão escolhida** (16/11: "mantém o vídeo na proporção original"). Imagem inteira, sem recorte, com os mesmos textos e a mesma logo. Gerada com `FORMATO=43 py -3.12 scripts/smv_comp.py` (projeto `motion/smv_novembro_azul_43/`).
- `SMV/smv_novembro_azul_reels_1080x1920.mp4`: versão Reels 9:16 com recorte por plano (primeira entrega).
- As frases usam `text-wrap: balance` para não deixar palavra sozinha na última linha.

## Como foi feito
- **Reenquadramento 9:16:** um recorte fixo por plano. O ponto de interesse é calculado por saliência e 8 planos foram corrigidos à mão, conferindo a prévia. A cor original não foi alterada. Script: `scripts/smv_base_vertical.py` (planos em `SMV/edicao/planos.json`).
- **Texto, exatamente o roteiro enviado:**
  - abertura com FORÇA. / CORAGEM. / SUPERAÇÃO. / CONSCIÊNCIA., uma palavra por batida (0,35 / 2,45 / 5,1 / 7,1 s), em Archivo 900 gigante;
  - 11 frases, uma por corte de cena (9,1 a 48,7 s), em Outfit 800 com a palavra-chave em azul #5DB7FF;
  - final "SER FORTE / TAMBÉM É / SE CUIDAR." nas batidas (48,9 / 52,2 / 57,4 s), com o rótulo "NOVEMBRO AZUL" acrescentado.
- **Logo:** o arquivo enviado tem só 225x225 (`SMV/image-1794848254806.png`).
  - Foi ampliada 8x, com recorte nítido pelo contraste com o fundo azul-marinho (#0B1C3A).
  - O símbolo e o nome "SMV360°" foram separados para animar: o símbolo entra girando com brilho, depois sobem o nome e o slogan, e passa um reflexo de luz.
  - O slogan "SUA MELHOR VERSÃO" (8 px no arquivo) foi reescrito em Outfit fina espaçada.
  - **Pedir a logo em alta resolução ou em vetor.**
- **Composição:** HyperFrames em `motion/smv_novembro_azul/`, gerada por `scripts/smv_comp.py`.

## Erros corrigidos na revisão
- O escurecimento de baixo (`#veu`) herdava `inset: 0` da `.clip` e virou uma faixa no meio da tela. Resolvido com `top: auto`.
- O pulso de escala na palavra azul comia o espaço antes dela ("sobreforça"). Trocado por um brilho (text-shadow).
- Comentário Python dentro da string do JS quebrava o script. Comentário fora da string.
