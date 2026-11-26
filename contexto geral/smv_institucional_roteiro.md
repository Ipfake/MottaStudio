# Vídeo institucional SMV360°: novo ciclo (Experience + Open)

Roteiro recebido em 26/11/2026, em forma de história narrada com sugestões de animação entre colchetes. Cliente à parte da igreja: seguir `perfis/smv/perfil.md` e **não misturar com a identidade da Livres**.

> **Revisão humana obrigatória.** O cliente precisa aprovar o texto final, a assinatura e os nomes das unidades antes da gravação da narração e da edição.

## Mensagem central
- A unidade **SMV 360 Coroados** passa a se chamar **SMV 360 Experience**, com a nova **Sala Experience** (aulas coletivas).
- Anúncio da nova unidade **SMV 360 Open**: conceito aberto, com pilates, musculação e coletivas no mesmo ambiente e a mesma música tocando em tudo.

## Duração estimada (narração a ~150 palavras/min)
| Cena | Palavras | Tempo |
|---|---|---|
| 1. Gancho | 23 | ~9 s |
| 2. A origem | 85 | ~34 s |
| 3. A virada | 97 | ~39 s |
| 4. O anúncio | 48 | ~19 s |
| 5. O conceito | 66 | ~26 s |
| 6. Fechamento | 61 | ~24 s |
| **Total** | **380** | **~2 min 30 s** |

## Roteiro

### Cena 1: gancho
[Tela escura. Uma porta de academia se abre aos poucos, com luz entrando.]

Toda grande história começa com uma pergunta simples: e se uma academia fosse feita para cuidar de pessoas?

Não de corpos. De pessoas.

### Cena 2: a origem
[Fotos antigas, a recepção pequena, a linha do tempo avançando.]

Foi assim que a SMV nasceu. Com um ideal: cuidar de pessoas.

Porque a gente sempre soube que academia não é só estética, nem só musculação. É conexão. É a experiência que o cliente vive desde o primeiro dia da jornada dele, e em cada passo do caminho ao nosso lado.

Aqui, a gente quis gerar conforto. Quis gerar uma fuga da rotina e das circunstâncias do dia a dia. Um lugar onde a pessoa chega e respira.

Esse sempre foi o projeto da SMV.

### Cena 3: a virada
[A cidade e a fachada atual. O nome SMV 360 Coroados aparece.]

Durante esses anos, ficamos conhecidos como Academia SMV 360 Coroados, pelo lugar onde estamos.

Mas, com tudo o que construímos e com tudo o que vivemos na história das pessoas, a gente entendeu uma coisa: a SMV precisa passar para um novo tempo.

[O nome Coroados se apaga e dá lugar a SMV 360 Experience.]

Hoje, um novo ciclo começa. Deixamos de ser SMV 360 Coroados e nos tornamos SMV 360 Experience.

Porque a experiência de cada cliente é a nossa maior satisfação.

[Imagens da sala de coletivas, pessoas treinando em grupo.]

E junto com ela vem a Sala Experience: o espaço onde a gente convida as pessoas a participar das nossas coletivas e viver algo em grupo.

### Cena 4: o anúncio
[Pausa. Música sobe. Mapa se abrindo para um novo ponto.]

Mas essa história não termina aqui.

Sem deixar de lado o que acreditamos e a nossa forma de trabalhar, nós entendemos que precisamos ir além. Porque o que a gente acredita e faz precisa alcançar mais pessoas.

[Fotos da nova obra e da entrada.]

Por isso, hoje anunciamos a nossa nova unidade: SMV 360 Open.

### Cena 5: o conceito
[Animação do espaço aberto: pilates, musculação e coletivas em um só ambiente, com ondas de som ligando tudo.]

A Open nasce com um conceito aberto: uma academia ampla, com espaços integrados, onde tudo se conecta.

Sala de pilates, musculação e coletivas no mesmo ambiente. E a música que toca nas aulas coletivas também toca na musculação, para o ambiente ser um só.

Um lugar aberto, mas sempre conectado. Porque, independentemente de qualquer coisa, nós entendemos que conexão é o que nos torna SMV 360.

### Cena 6: fechamento
[Rostos de colaboradores e alunos, o time reunido, as duas logos lado a lado.]

O novo ciclo está prestes a começar.

E cada pessoa que conhece a SMV e faz parte da nossa história, dos colaboradores aos nossos alunos, merece e pertence ao que está para acontecer.

Um novo conceito de academia: SMV 360 Open.

E a continuidade de tudo em que a gente acredita: SMV 360 Experience.

SMV 360. Sua melhor versão.

[Logo SMV360° animada com o slogan "SUA MELHOR VERSÃO", como no vídeo Novembro Azul.]

## Decisões
- **Assinatura final (26/11): "Sua melhor versão"**, a assinatura oficial da marca. A primeira versão do roteiro trazia o slogan novo "Conexão que cuida de você", que foi descartado.
- **Caminho visual (26/11): personagens 3D gerados com IA**, no estilo dos modelos de `SMV/modelo de animação/`. Prompts plano a plano em `smv_institucional_prompts.md`. Fluxo: o Matheus gera as imagens e os vídeos na ferramenta aprovada pelo Departamento de Tecnologia e salva em `SMV/institucional/ia/`. A montagem (narração, textos, logos reais e trilha) é feita aqui.
- **Mascote redesenhado simétrico (26/11)** a pedido do Matheus ("tá meio torto"): degradê vertical, olhos centrados, braços iguais.
- **Mascote (26/11): entra no vídeo.** É uma criatura triangular feita de faixas com as cores do símbolo, presente em 10 dos 29 planos. O nome "Tri" é provisório e não aparece no vídeo. Mostrar a ficha gerada ao cliente antes da publicação.

## Versão Reels 1080x1920 (26/11)
Pedido do Matheus: "faz uma versão para reels", vídeo inteiro (2 min 37 s).
- **Arquivo:** `SMV/institucional/smv_institucional_animacao_reels_1080x1920_efeitos.mp4` (com os mesmos efeitos sonoros; ainda sem narração e sem trilha).
- **Como é feita:** `FORMATO=reels node scripts/smv_institucional.js` grava em `motion/smv_institucional_reels/`. As cenas são as mesmas (mundo 1920x1080), e cada plano tem um enquadramento vertical próprio (tabela `VCAM`: centro e zoom). Os cenários são estendidos para cima e para baixo, e títulos e mascote que ficariam fora do quadro mudam de lugar só no vertical (função `V(horizontal, vertical)`).
- **Legenda mais alta** (começa em 1390 px), longe da área de botões e texto do Instagram.
- **Efeitos sonoros:** os mesmos 290 (a linha do tempo é idêntica). `node scripts/smv_institucional_sfx.js <reels.mp4> <saida.mp4>`.
- O horizontal continua sendo `node scripts/smv_institucional.js`, sem variável.

## Efeitos sonoros (26/11)
Pedido do Matheus: "conseguimos colocar efeitos sonoros?" → "Sim, sintetize aqui".
- **Vídeo com efeitos:** `SMV/institucional/smv_institucional_animacao_v2_1920x1080_efeitos.mp4` (mesma imagem da v2 + faixa de efeitos, **ainda sem narração e sem trilha**).
- **Como funciona:** o gerador (`scripts/smv_institucional.js`) anota uma deixa para cada evento visual em `motion/smv_institucional/sfx_deixas.json` (185 deixas). O `scripts/smv_institucional_sfx.js` cria 20 sons com FFmpeg (whoosh, chicote, impacto, pop, toque, brilho, cintilar, porta (clique da trava + ar entrando), palma, clique, tique, subida, chuva, batida, ping, aplausos, fogos, zap), mistura nas deixas e junta ao vídeo sem renderizar a imagem de novo (~1 min).
- **Foley e ambientes (26/11, pedido: "preciso de sons mais detalhados, não tem os passos, quando fala respira eles precisam ter sons"):** 290 deixas e 35 sons.
  - **Passos automáticos** em toda caminhada, com piso diferente: concreto (abertura), madeira (academia), esteira, molhado (cidade cinza) e passos distantes na Open.
  - **Respiração no "e respira":** inspira, expira, inspira, expira, presa à fala. A animação do aluno e do mascote foi sincronizada com o som.
  - **Ambientes:** som de sala em todos os interiores, motor e bipe da esteira, zumbido do neon, grilos e carros à noite, passarinhos no nascer do sol, zumbido do holograma, anilhas batendo na Open, palmas no ritmo da aula, canhão de confete e o vaso batendo no balcão.
- **Níveis:** -18 LUFS e pico de -2 dBFS. Quando entrar a narração, os efeitos devem ficar abaixo dela.
- **Sons sintetizados:** não têm direitos autorais de terceiros. Palmas ficam mais simples que num banco de sons. Se o cliente quiser mais realismo, trocar só os arquivos em `motion/smv_institucional/sfx/` (mesmo nome) e rodar o script de novo.
- **Para refazer:** `node scripts/smv_institucional.js` (deixas) → render da imagem, se mudou → `node scripts/smv_institucional_sfx.js`.

## Versão animada 2D v2 (1920x1080, 26/11)
Pedido do Matheus: "gostei, mas melhore a animação... tá muito simples" e "faz em 1920x1080". **Formato atual: horizontal 16:9.**
- **Render:** `SMV/institucional/smv_institucional_animacao_v2_1920x1080.mp4` (2 min 37 s, 30 fps, **sem áudio**).
- **O que mudou em relação à v1:**
  - personagens articulados (cotovelo e joelho), respiração, cabeça balançando, piscadas, rabo de cavalo, troca de expressão;
  - mascote com estica-e-amassa nos pulos, flutuação, aura de luz, brilho e olhar se movendo;
  - camadas com paralaxe (fundo desfocado, personagens, primeiro plano desfocado com luzes);
  - transições: cortina com as cores do símbolo, chicote com desfoque, flash e zoom;
  - títulos letra a letra, impacto com flash e tremida (high five, "CONEXÃO", "EXPERIENCE", "OPEN"), feixes de luz na Sala Experience, raios de luz, poeira, confete, fogos e granulado de filme.
- A v1 vertical (9:16) continua em `SMV/institucional/smv_institucional_animacao_v1.mp4`, e o gerador dela em `scripts/smv_institucional_v1_9x16.js`. **Atenção:** os dois geradores gravam no mesmo `motion/smv_institucional/index.html`.

## Versão animada 2D (v1, 26/11)
Pedido do Matheus: "misto" e depois "eu quero em animação". A base é **animação vetorial 2D** feita aqui. Os planos 3D com IA (`smv_institucional_prompts.md`) podem substituir cenas depois.
- **Gerador:** `scripts/smv_institucional.js` (Node) → `motion/smv_institucional/index.html` (HyperFrames + GSAP). Não editar o HTML à mão.
- **Render:** `motion/smv_institucional_renders/smv_institucional_v1.mp4` (1080x1920, 30 fps, 2 min 37 s, **sem áudio**).
- **22 planos** seguindo as 6 cenas do roteiro: porta abrindo, recepção antiga em sépia, "não é só estética / nem só musculação / é CONEXÃO", aperto de mão no 1º dia, esteira, cidade cinza que ganha cor, banco respirando, fachada "SMV360° COROADOS", parede de lembranças, nascer do sol, troca Coroados → Experience, high five, Sala Experience com aula coletiva, holograma, mapa até a nova unidade, fachada "SMV360° OPEN", planta aberta (pilates, musculação, coletivas) com ondas de música, triângulo de conexão, instrutora ao amanhecer, equipe comemorando, as duas unidades ligadas por uma ponte de luz e assinatura com a logo.
- **Tempos estimados** (~150 palavras/min). Quando a narração chegar, ajustar `SHOTS` no gerador (início e fim de cada plano) e gerar de novo.
- **Logos:** PNGs transparentes feitos das imagens de `SMV/animação/`. Os textos "EXPERIENCE" e "OPEN" foram compostos em Archivo (não há logo dessas unidades ainda).
- **Personagens fictícios:** não representam alunos nem colaboradores reais. A Open é ilustração conceitual.

## Material recebido (26/11)

### `SMV/animação/` (material do cliente)
| Arquivo | O que é | Uso sugerido |
|---|---|---|
| `a.jpeg` | Logo colorida (símbolo em gradiente verde/laranja/vermelho/azul + "SMV360° SUA MELHOR VERSÃO ACADEMIA"), fundo preto, 1080x1350 | Cenas 1 e 6. Resolução melhor que a logo de 225 px |
| `...12.02.54.jpeg` | Logo horizontal branca, fundo preto, 1080x1350 | Assinatura final e marca d'água |
| `...12.02.12`, `12.02.13`, `12.02.13 (1)` | Espaço atual: musculação (máquinas douradas), esteiras, parede com o símbolo em grafismo azul | Cenas 2 e 3 (origem e fachada atual) |
| `...12.02.14`, `12.02.14 (1)` | Área de peso livre (máquinas vermelhas, piso de borracha, parede de chapa laranja) | Cena 3 ou 5 |
| `...12.02.14 (3)` | Corredor de esteiras com alunos treinando e setas em neon | Cena 2 ("um lugar onde a pessoa chega e respira") |
| `...12.02.14 (2)` | **Foto da equipe** (cerca de 40 pessoas, rostos visíveis) | Cena 6 (time reunido). **Confirmar autorização de imagem** |
| `WhatsApp Video ...12.02.31.mp4` | 30 s, 478x850 (baixa resolução): símbolo 3D na parede, frase "Seja a sua melhor versão", letreiro "DON'T QUIT", neons, halteres, área vermelha, "SMV360° ... SCHOOL" | Detalhes rápidos de transição. Pedir o original em alta |

Não há fotos antigas, da sala de coletivas, de pilates nem da obra da Open, que as cenas 2, 3, 4 e 5 pedem.

### `SMV/modelo de animação/` (referências de estilo)
- `1.mp4` (59 s, 9:16): **animação 3D estilo Pixar gerada por IA.** Um personagem com notebook e um mascote laranja conversam junto a uma fogueira na floresta, à noite. Tem legenda palavra a palavra e cartões com etapas ("Step 1", "Step 2"...).
- `MicrosoftTeams-video.mp4` (20 s, 9:16): **catálogo de 15 estilos de animação com IA** (Disney Pixar, massinha, crochê, chibi 3D, quadrinho, papel, cinematográfico 3D, pergaminho, esqueleto, objeto falante, quadro branco, Pixar com fundo neon, podcast realista, UGC realista etc.) aplicados à mesma cena.

**Ponto de atenção técnico:** esse estilo depende de ferramentas externas de geração de imagem/vídeo com IA. Antes de usar, confirmar com o Departamento de Tecnologia qual ferramenta é permitida. **Não enviar fotos com rostos de alunos ou da equipe** para essas ferramentas sem autorização (LGPD).

## Ambiente deste computador (26/11)
Faltam **FFmpeg** e **Python 3.12** (só há o 3.15). O Node 26 está instalado. Sem FFmpeg não é possível cortar nem renderizar vídeo. Instalar só com o OK do Matheus (ver `COMECE_AQUI.md`, seção 5).

## Pontos em aberto
1. **Duração.** ~2 min 30 s funciona para YouTube e site. Para Reels e anúncio, fazer também um corte de ~1 min com gancho, mudança de nome e Open.
2. **Grafia da marca nas telas.** A narração fala "SMV 360", mas os textos na tela devem seguir a logo ("SMV360°"). Confirmar como escrever "SMV360° Experience" e "SMV360° Open".
3. **Material de imagem.** O roteiro pede fotos antigas, fachada atual, sala de coletivas, obra da Open, mapa e rostos de colaboradores e alunos. Confirmar o que existe e a **autorização de uso de imagem** de cada pessoa.
4. **Narração.** Definir quem grava (voz do dono, locutor ou voz sintética) e se haverá trilha.
5. **Logo.** Pedir a logo em alta resolução ou vetor, e as logos novas de Experience e Open, se existirem.
