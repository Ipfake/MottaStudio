# Arte: "O AMOR LEAL DE DEUS" (Presb. Daniel Alves, Culto Imersão de 19/11/2026)

> **Revisão humana obrigatória antes de postar:** conferir o tema escrito, a referência (Jeremias 31.3, NVI), o dia e o horário, e a autorização de uso de imagem (LGPD) do Presb. Daniel e de quem aparece ao fundo da foto.

Pedido do Matheus (19/11): "hoje teremos o culto e o Presbítero Daniel Alves vai ministrar. O tema é O AMOR LEAL DE DEUS, Jr 31:3 (NVI 2011). Faz o post, não use a mesma foto."

## Versão atual: v7 = sem recorte, igual à Reforma A — **APROVADA pelo Matheus (19/11)**
- **v7 (19/11):** o Matheus apontou a `reforma_1920x1080_A` como o jeito certo ("aqui você cortou na moral"). Lá não há recorte: é a **foto inteira**, quente e escura, se dissolvendo no fundo pelas bordas, com o título ao lado. Feito igual (`foto_inteira()` em `scripts/arte_amor_leal2.py`, bordas: esquerda 34%, topo 20%, direita 6%, base em degradê); "LEAL" e "o amor" por cima da foto, sem passar atrás da cabeça. Arquivos `amor_leal_v7_stories_1080x1920.jpg` e `amor_leal_v7_telao_1920x1080.jpg`.

## v6 = v5 com o cabelo corrigido
- **v6 (19/11):** "o corte ficou horrível". Causa (erro meu): o corte para tirar o telão do ombro começava alto e cortou o lado direito do cabelo em linha reta. Corrigido (corte só abaixo de y=985 na foto original) e borda do cabelo virou franja macia (máscara dilatada + desfoque só na cabeça, fios da foto mantidos, fundo azul entre os fios puxado para o quente). Arquivos `amor_leal_v6_stories_1080x1920.jpg` e `amor_leal_v6_telao_1920x1080.jpg`.

## v5 = foto de 12/11, "LEAL" atrás da cabeça
- **v5 (19/11):** o Matheus escolheu voltar à foto `WhatsApp Image 2026-11-12 at 19.02.37.jpeg` (1365x2048, fundo limpo; "vamos usar essa mesmo"), apesar do pedido inicial de não repetir foto. Recorte `scripts/mascaras/m_daniel2.png` (refinado à mão na arte da Reforma) com dois consertos no script: furo no pescoço tapado (preenchimento de buracos) e pedaço do telão do palco tirado acima da linha do ombro medida (1027,1041)-(1285,1245). "LEAL" atrás da cabeça (só o topo da cabeça passa por cima), luz quente difusa, moldura com miúdos. Telão com a foto passando da borda direita (sem corte reto). Arquivos `amor_leal_v5_stories_1080x1920.jpg` e `amor_leal_v5_telao_1920x1080.jpg`. Rodar: `py -3.12 scripts/arte_amor_leal2.py . "post inst/amor_leal_daniel" 1211`.

## v4 = v3 sem contorno duro
- **v4 (19/11):** "o recorte ficou horrível". A pessoa agora entra com **borda macia e larga** (máscara dilatada ~18 px e desfocada ~22 px); dentro dessa área o fundo do palco é escurecido e esquentado, então ele "sai do escuro" sem mostrar o contorno. "LEAL" inteiro acima da cabeça (sem passar atrás). Arquivos `amor_leal_v4_stories_1080x1920.jpg` e `amor_leal_v4_telao_1920x1080.jpg`.

## v3 = v2 sem o círculo
- **v3 (19/11):** o Matheus não gostou do círculo coral ("ficou cortado": braço e corpo terminavam contra a cor chapada). Trocado por **luz quente difusa** atrás dele (sem forma desenhada) e sem o anel; o corpo se dissolve no escuro. Arquivos `amor_leal_v3_stories_1080x1920.jpg` e `amor_leal_v3_telao_1920x1080.jpg` (mesmo script `scripts/arte_amor_leal2.py`, função `luz()`).

## v2 (referência do Pinterest)
- **v1 reprovada ("cara pura de IA"):** azul frio, Outfit só, "LEAL" com contorno e degradê. Regra nova do Matheus: **sempre buscar referência no Pinterest antes de criar** (ver `aprendizados.md` e `COMECE_AQUI.md` §1, item 11).
- **Referência escolhida:** pin "culto de Jovens" (busca "church flyer guest speaker design"), só a linguagem: pregador recortado na frente de um grande arco quente, palavra gigante creme atrás, serifada itálica, moldura fina com miúdos nos cantos, textura escura.
- **Arquivos v2:** `amor_leal_v2_stories_1080x1920.jpg` e `amor_leal_v2_telao_1920x1080.jpg`. Script `scripts/arte_amor_leal2.py`; recorte `scripts/recorte_daniel3.py` → `scripts/mascaras/m_daniel3.png` (contorno conferido sobre a foto clareada; cabelo limpo à mão no topo esquerdo e na borda direita, onde havia luz de palco; a parte do púlpito some em degradê).
- **Composição v2:** círculo coral em degradê + anel fino creme; "LEAL" gigante creme (Outfit 900) atrás dele, com só o topo da cabeça por cima; "o amor" em Fraunces itálica coral sobre o L; "de Deus" em Fraunces itálica creme (no telão, fora da mão e do microfone); tag em pílula com ponto coral; moldura com QUINTA · 19H30 / CULTO IMERSÃO / JEREMIAS 31.3 · NVI / IGREJA LIVRES; logo; grão.

## Arquivos (`post inst/amor_leal_daniel/`)
| Arquivo | Formato |
|---|---|
| `amor_leal_v2_stories_1080x1920.jpg` | **Stories (atual)** |
| `amor_leal_v2_telao_1920x1080.jpg` | **Telão / YouTube (atual)** |
| `amor_leal_stories_1080x1920.jpg`, `amor_leal_telao_1920x1080.jpg` | v1 reprovada |
| `folha_fotos_para_escolher.jpg` | Quadros do vídeo de 12/11 oferecidos antes (não usados) |

- **Script da v1 (histórico):** `scripts/arte_amor_leal.py`.
- **Foto:** nova, enviada pelo Matheus em 19/11: `membros da livres/presbítero/WhatsApp Image 2026-11-19 at 18.14.31.jpeg` (1080x1012). As fotos anteriores do Daniel (`…862052`, da Ceia; WhatsApp de 12/11, da Reforma) não foram usadas. Na pasta de membros só existia a `…862052` dele; as outras de `presbítero/` são do Presb. Ronaldo.
- **Qualidade:** ampliação Lanczos pequena (1,12x no telão, 1,15x nos stories), nitidez leve (unsharp 1,2/45%) e grão fino. Sem filtro forte de "melhoria" (reprovado em 10/11).

## Como foi feito
- Linguagem do **Culto Imersão** (`sistema_visual_livres.md`): imersiva, azul cinematográfico, só Outfit.
- Foto com sombras puxadas para o azul-marinho, saturação um pouco menor, bordas dissolvidas no fundo azul; pessoas do fundo (homem à esquerda, músico à direita) escurecidas.
- Título em 3 níveis: "O AMOR" (Outfit 600 espaçado) / **"LEAL"** (Outfit 900 gigante, contorno branco, preenchimento que sobe de baixo) / "DE DEUS".
- Traço vermelho (detalhe da logo) + "JEREMIAS 31.3 · NVI" — **só a referência**, sem o texto do versículo (escolha do Matheus).
- Tag "Presb. Daniel Alves" em pílula contornada; "QUINTA · 19H30 · IGREJA LIVRES" (confirmado pelo Matheus: Culto Imersão); logo branca.
- Stories: texto dentro da área segura (sem nada importante nos 250 px de cima e ~230 px de baixo).
