# Arte: "UMA HERANÇA MELHOR" (convidado Otho Rodegheri)

Pedido de 15/11/2026: refazer a arte enviada (`convidado_otho/referencia_convidado.png`, azul-ciano com moldura) **no estilo das artes aprovadas antes**, em formato para YouTube e Instagram.

> **Revisão humana obrigatória antes de publicar.** Confira a grafia do nome (Otho Rodegheri), o título e a autorização de uso de imagem do convidado.

## Arquivos (`convidado_otho/`)
- `otho_youtube_1920x1080.jpg`: miniatura ou capa do YouTube, abaixo de 2 MB.
- `otho_feed_1080x1350.jpg`: feed do Instagram.

## Ajustes de 15/11 (pedidos do Matheus)
- **"Você cortou o braço dele":** o recorte passava por dentro do braço estendido (faixa de baixo do antebraço, perto da axila). O limite do fundo foi baixado até a borda real do braço e o braço inteiro marcado como pessoa.
- **"Faz na mesma cor do original":** sem aquecer. A pessoa e o fundo ficam com as cores da foto original (azul-ciano do palco), e o brilho atrás dele é ciano. Chave `COR_ORIGINAL = True` no script.

## Estilo (o mesmo de "A urgência de uma reforma", 12/11, mas com a cor da foto original)
- Foto escura com grão, nas cores originais (azul-ciano), com um brilho ciano de palco atrás do convidado.
- **Título:** rótulo "UMA HERANÇA" e "MELHOR." gigante em creme, na Archivo condensada. O ponto final segue o padrão de "REFORMA.".
- **Etiqueta escura:** "Convidado · Otho Rodegheri".
- **Bloco de texto centralizado** (regra de harmonia), com o convidado grande à direita e sem sobreposição.
- **Assinatura:**
  - no 16:9, logo e "IGREJA LIVRES" juntos, embaixo, no eixo do título;
  - no 4:5, logo no canto esquerdo e "IGREJA LIVRES" no canto direito, na mesma linha.
  - Ficaram longe do microfone e do cotovelo.
- **Sem data ou horário:** não foram informados. Se tiver, dá para pôr no canto.

## Como foi feito
- Só havia a arte pronta, não a foto original. O convidado foi recortado dela com `scripts/recorte_otho.py`, usando GrabCut com polígonos.
  - O vão entre o braço e o corpo e a moldura azul da base foram marcados como fundo.
  - Máscara: `scripts/mascaras/m_otho.png`.
- **Fundo:** o texto e a logo antigos foram apagados por inpainting, depois o fundo foi bem desfocado, aquecido e escurecido.
- **Script:** `scripts/arte_convidado_otho.py`. Ele importa as funções de `arte_reforma.py`, cuja geração das artes do Daniel agora só roda quando o script é chamado direto.
