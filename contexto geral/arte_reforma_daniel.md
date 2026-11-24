# Arte: "A URGÊNCIA DE UMA REFORMA" (Presb. Daniel Alves, 12/11/2026)

> **Versão final (estilo escolhido pelo Matheus):** título à esquerda ("A URGÊNCIA DE UMA" + "REFORMA." gigante creme) e o pregador grande à direita, **sem título atrás da cabeça**. Tag "Presb. Daniel Alves", sem "MINISTRAÇÃO · HOJE", e no canto "QUINTA · 19H30 · IGREJA LIVRES".
> - `reforma_1920x1080_A.jpg`: Daniel maior, encostado na borda direita, perto da referência que o Matheus mandou.
> - `reforma_1920x1080_B.jpg`: mesmo estilo, com enquadramento mais aberto.
> - `reforma_feed_1080x1350.jpg`: título no alto à esquerda e o Daniel grande embaixo, à direita.
> - **Bloco de texto centralizado** (rótulo, título e tag no mesmo eixo, no meio da altura), a pedido do Matheus: regra de harmonia.
> - Textos aumentados a pedido: no 1920x1080, o "REFORMA." tem cerca de 1000 px de largura, o rótulo 62 px, a tag 38 px e os cantos 38 px. Na vertical, 950 px, 52 px, 34 px e 34 px.
> - Função `composicao_esquerda()` em `scripts/arte_reforma.py`. A função `composicao_central()` (título atrás da cabeça) ficou no script como histórico.
>
> A tabela abaixo é das versões anteriores.

Pedido: mesmo estilo do `posts_instagram/06_ceia.jpg`, com duas artes 1920x1080 e uma vertical para o Instagram.

| Arquivo (`presb_daniel_reforma/`) | Formato | Composição |
|---|---|---|
| `reforma_feed_1080x1350.jpg` | Vertical, feed | Igual ao 06_ceia: "A URGÊNCIA DE UMA" + "REFORMA." gigante creme atrás da cabeça |
| `reforma_1920x1080_A.jpg` | 16:9 | Mesma composição central, adaptada ao formato largo (laterais da foto esfumadas no fundo desfocado) |
| `reforma_1920x1080_B.jpg` | 16:9 | Título à esquerda e o pregador grande à direita, sem sobreposição (boa para telão ou thumb) |

- **Foto (atual):** a foto nova enviada pelo Matheus, `WhatsApp Image 2026-11-12 at 19.02.37.jpeg` (raiz do projeto, 1365x2048, vertical e com espaço acima da cabeça), com o recorte `scripts/mascaras/m_daniel2.png` (gerado por `scripts/recorte_daniel2.py`). A foto antiga (`presbítero/FB_IMG_1794253862052`) tinha a cabeça cortada no topo.
- **Script:** `scripts/arte_reforma.py` (rodar da raiz: `py -3.12 scripts/arte_reforma.py . presb_daniel_reforma`). O tema, a tag e os cantos ficam nas variáveis do topo do script.
- **Ajuste (12/11):** o topo da cabeça vem cortado na foto original e criava uma linha reta no cabelo. Agora o recorte se dissolve atrás do "REFORMA.".
- **Ajustes (12/11, pedidos do Matheus):** foto mais aberta nas três versões, sem "MINISTRAÇÃO · HOJE" e com a tag "Presb. Daniel Alves".
- **Premissa:** o canto direito diz "QUINTA · 19H30 · IGREJA LIVRES", porque 12/11 é quinta e o culto de quinta é às 19h30. Confirmar.
- **Revisão humana obrigatória** antes de usar: confira o tema escrito, o horário e a autorização de imagem.

## Frase para ministrar a oferta (mesma noite)
- **Arquivos:** `presb_daniel_reforma/frase_oferta_1920x1080.jpg` (telão) e `frase_oferta_1080x1350.jpg` (feed). Script: `scripts/frase_oferta.py`.
- **Texto, exatamente como enviado:** "Não permita que a frequência com que Deus cuida de você faça com que você deixe de reconhecer o cuidado dEle."
- **Visual:**
  - Rótulo "MOMENTO DA OFERTA" com traços vermelhos.
  - Aspas vermelhas e a frase em Fraunces itálica creme, com "frequência" e "cuidado dEle." em negrito.
  - Fundo de mãos levantadas, bem desfocado, escuro e quente.
  - Bloco centralizado (regra de harmonia) e logo embaixo.
- Nenhum nome de quem ministra a oferta foi colocado, porque não foi informado.
