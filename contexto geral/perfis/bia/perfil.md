# Perfil Dra. Bia (cliente à parte da igreja e da SMV)

**Dra. Beatriz Rodegheri ("Dra. Bia")**: médica pediatra com atuação no neurodesenvolvimento infantil. Vídeos educativos para pais, com ela falando para a câmera.
Origem: vídeo modelo `BIA/modelo/VIDEO 23.mp4` e escolhas do Matheus em 19/11/2026 (vídeo bia01). É um perfil inicial, que cresce a cada vídeo.
**Nunca misturar** com a Livres (logo, azul, cartão, @ da igreja) nem com a SMV.

## Identidade (tirada do modelo)
| Item | Valor | Origem |
|---|---|---|
| Coral (caixas, nome) | `#E0603A` | caixa do gancho e "Dra. Beatriz" no modelo |
| Creme (caixas) | `#F6E3CF` | caixa do gancho |
| Legenda | creme-amarelo `#F4E6A6`, minúscula, pequena (Outfit 600 ~46 px), 2–4 palavras, sombra escura | modelo |
| Vermelho com brilho | `#FF2A2A` (palavras-tema do modelo, opção A — não escolhida no bia01) | modelo |
| Fontes | Archivo 900 condensada (62%) nas caixas e títulos fortes; Outfit no nome, na legenda e no rótulo fino | aproximação do modelo (Bebas/Anton + Montserrat) com as fontes de `fontes/` |
| Nome na tela | "eu sou a" (branco, pequeno) + **"Dra. Beatriz"** (coral, grande) + "PEDIATRA E NEURODESENVOLVIMENTO INFANTIL" (branco, caixa alta, pequeno) | modelo; nome completo confirmado pelo Matheus: Beatriz **Rodegheri** |
| Final | sem cartão final e sem logo (o modelo termina nela) | modelo |

## Imagem
- Celular em pé, câmera fixa, mesa e estante ao fundo. O recorte padrão é 760x1351 (1,42x) no rosto, para chegar ao close do modelo; o rosto ocupa ~45% da largura e o corte fica no peito.
- Cor escura e dessaturada, sombras frias, sem o vermelho da luz nas mãos: `eq=saturation=0.72:contrast=1.06:gamma=0.95,colorbalance=rs=-0.06:gs=-0.01:bs=0.03:rm=-0.05:bm=0.02:rh=-0.02` (prévia aprovada em 19/11).
- Zoom alternado (1,0 / ~1,12) a cada 4–9 s, como no modelo. **Emendas de retomada: fusão de 0,25 s no mesmo enquadramento** (ver `aprendizados.md`).
- Texto fora do rosto e **fora dos broches da camiseta** (66–72% da altura). Nada abaixo de ~83% (interface do Reels).

## Estrutura do modelo
Gancho em tela dividida (imagem em cima, ela embaixo, caixa coral/creme no meio) → apresentação → frase-chave branca fina ("3 PALAVRAS") → cada item com destaque → imagens de apoio em tela cheia ou em janela arredondada → fechamento com ela, sem cartão.

## Conteúdo e cuidados
- Tema de saúde e proteção infantil: texto sempre da fala dela, sem exagero. Ressalvas ("isso não significa que…") ficam junto da frase forte.
- **Imagens de apoio:** banco gratuito com licença livre (Pexels/Pixabay), escolhidas pelo Claude e mostradas numa folha antes de baixar. Em tema sensível, nada de criança em situação vulnerável: pais conversando, mãos, abraço, objetos, ambientes.
- **Palavras sensíveis na tela:** "pedófilo" só na fala; na tela entra "abusador" (decisão do Matheus, 19/11).
- **Música:** trilha própria (`scripts/trilha_pad.py`), ~13 dB abaixo da voz.

## Variação
A regra de não repetir estilo também vale aqui. Registrar cada vídeo em `estilos_video_usados.md` com "(Bia)" no nome. Como o pedido é "igual ao modelo", a variação fica no tratamento das palavras-tema (A/B/C) e no gancho.
