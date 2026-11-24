# Mapa do vídeo: BIA (edit-preparar, 19/11/2026)

Perfil: **bia** (cliente novo; não usar identidade da Livres nem da SMV).
Folhas em `_CLAUDE/folhas/`: `bruto_a_cada_3s.jpg`, `bruto_bracos.jpg`, `modelo_a_cada_2s.jpg`, `modelo_chave.jpg`, `espectro_*_0-40s.png`.

## 1. Bruto: `BIA/20261116_181904.mp4`
- 3min15 (195,1 s). Celular em pé, 1080x1920 efetivo (gravado 1920x1080 com rotação -90), cerca de 30 fps (VFR).
- Áudio: fala limpa, sem música, -11,7 LUFS. No espectrograma, as pausas ficam escuras (sem ruído de fundo).
- **Conteúdo visual:** uma tomada só, câmera fixa. Dra. Beatriz sentada à mesa, de camiseta preta, com estante e luminária ao fundo. Há luz vermelha batendo nas mãos e no braço à esquerda. Na base, a mesa rosada e uma vinheta escura nos cantos (borda da lente).
- Ela aparece mais longe que no modelo (rosto ocupando ~25% da largura). Para chegar ao enquadramento do modelo, é preciso recortar e ampliar cerca de 1,8x.

### Blocos de fala (pausas medidas com silencedetect, -40 dB)
| Trecho | O que é |
|---|---|
| 0,0–33,4 s | fala contínua |
| 33,4–33,7 | respiro |
| 33,7–103,6 | fala contínua |
| 103,6–107,7 | **pausas seguidas (4 s)**: hesitação ou retomada de frase |
| 107,7–154,5 | fala contínua |
| 154,5–157,2 | **pausa de 2,7 s com a mão no rosto** (2:34–2:37): provável retomada |
| 157,2–193,2 | fala contínua até o fim |
| 193,2–195,1 | silêncio final |

### Conteúdo (transcrição colada pelo Matheus em 19/11, `transcricao_limpa.txt`)
Tema: **3 características que dificultam a aproximação de um abusador**. A estrutura é a mesma do modelo ("3 nomes").
| Tempo | Bloco |
|---|---|
| 0:00–0:20 | **Gancho:** "Um pedófilo foge de crianças que têm essas três características." + ressalva + "como médica pediatra…" |
| 0:20–0:29 | Chamada: salvar e compartilhar |
| 0:29–1:05 | **1ª característica: saber dizer não** (recusar toques, nunca terá culpa) |
| 1:05–1:39 | **2ª característica: liberdade para contar tudo aos pais** (presentes, segredos, escutar o filho) |
| 1:39–2:31 | **3ª característica: reconhecer os limites do próprio corpo** (partes íntimas, privacidade, nome correto) |
| 2:31–2:47 | **Sem texto na transcrição (16 s)**, mas há fala até ~2:34 e de 2:37 a ~2:47, com a mão no rosto no meio. Provável **retomada** a cortar; confirmar na edit-trechos |
| 2:47–2:58 | Chamada: salvar e compartilhar com outros pais |
| 2:58–3:05 | **Apresentação:** "Eu sou a doutora Beatriz Rodegheri, doutora Bia pra você, médica, pediatra com atuação no neurodesenvolvimento infantil e mãe de dois" |
| 3:05–3:13 | Chamada: seguir o perfil |

- **Lacuna 1:42–1:55 (13 s) no meio da frase** ("limites do próprio … corpo"), que bate com as pausas de 1:43,6–1:47,7. Provável retomada. Conferir na edit-trechos.
- **Atraso da transcrição:** as linhas vêm em segundos redondos. Os fins de pausa reais estão em `midia`/silencedetect (ex.: 0:05 → 4,94 s; 0:20 → 20,28; 0:29 → 29,87; 1:05 → 64,78). Prender cada frase na voz real na edit-trechos.
- Duas chamadas de "salve e compartilhe" (0:20 e 2:47): o modelo não tem chamada no começo. Decidir na edit-trechos se as duas ficam.

### Evitar ou cobrir
- **0:00–0:10:** ela esfrega o próprio braço, que cruza o quadro em primeiro plano. Com o recorte fechado no rosto, o braço quase some, mas ainda entra pela base. Cobrir com imagem ou recortar.
- **2:32–2:41:** gesto grande para a câmera, mão no rosto e braço atravessando o quadro.
- **Mesa rosada e vinheta preta na base:** sempre fora do recorte.
- **Luz vermelha nas mãos:** puxar na correção de cor (o modelo é escuro e frio, sem vermelho na pele).

## 2. Modelo: `BIA/modelo/VIDEO 23.mp4` (referência de estilo)
- 2min08 (128 s), 9:16 em 4K (2160x3840), 30 fps, -10,6 LUFS. Há uma camada fraca de fundo nas pausas, provavelmente trilha bem baixa: conferir.
- Tema do modelo: "Não deixe chamar seu filho por esses 3 nomes" (teimoso, preguiçoso, difícil). É a mesma doutora, no mesmo cenário, mas com outra roupa.

### Estrutura
| Tempo | O que acontece |
|---|---|
| 0–5,7 s | **Gancho em tela dividida:** em cima, vídeo de bebê com mãe; embaixo, o rosto dela. No meio, uma caixa de título em 2 linhas condensadas: creme sobre laranja / laranja sobre creme |
| 5,7–18 | Rosto em close, legenda pequena |
| ~18–20 | **Apresentação:** "eu sou a" (branco, pequeno) + "**Dra. Beatriz**" (laranja-avermelhado, grande) + "PEDIATRA E NEURODESENVOLVIMENTO INFANTIL" (branco, caixa alta, pequeno) |
| 22–27 | Frase-chave em **branco, sans fina, caixa alta**, no centro ("3 PALAVRAS / QUE EU EVITARIA / UMA CRIANÇA") |
| 32–34, 66, 90 | **Palavra-tema** ("TEIMOSO", "PREGUIÇOSO", "DIFÍCIL") em vermelho com brilho, condensada, gigante, na base. **O fundo atrás dela vira vermelho com a palavra repetida**: é recorte da pessoa, com o texto atrás |
| 36–39, 70–73, 94–98 | Cena ilustrativa em **tela cheia** (vídeos de criança), com a voz por cima |
| 48–51, 80, 104–107 | Cena ilustrativa em **janela de cantos arredondados** na metade de baixo, sobre o rosto (com desfoque de movimento na entrada) |
| 108–128 | Fechamento: "eu sou doutora Beatriz…", depois ela mesma, sem cartão final, sem logo |

### Linguagem
- **Enquadramento:** close apertado (rosto ~45% da largura, corta no peito). Alterna o zoom em cada troca (cortes medidos em 5,7 / 14,6 / 35,3 / 39,3 / 47,4 / 51,3 / 63,7 / 65 / 68,7 / 72,8 / 78 / 79,8 / 87,2 / 93 / 98,5 / 103,5 / 108 s). O ritmo é de **um corte ou zoom a cada 4–9 s**, mais solto que os Reels da Livres.
- **Legenda:** pequena, minúscula, amarelo-creme, sans arredondada (tipo Montserrat), com 2–4 palavras por vez, a ~65–75% da altura.
- **Cor:** escura e dessaturada, com sombras frias e esverdeadas e pele natural.
- **Cores de marca vistas:** laranja/coral (#E0603A aprox.), creme (#F2DCC8 aprox.), vermelho (#E02020 aprox.), com brilho nas palavras-tema.
- **Fontes vistas (a confirmar):** condensada pesada (tipo Bebas/Anton) no gancho e nas palavras-tema; sans geométrica (tipo Montserrat) no nome, na frase-chave e na legenda.

## 3. Imagens ("com imagens e tudo")
- **O bruto não tem cenas de apoio** (é uma tomada só). Todas as imagens do modelo são vídeos de bancos de imagem (crianças, pais).
- Para o vídeo novo, falta definir **de onde vêm as imagens** (pasta do Matheus, banco gratuito com licença, vídeos da própria doutora). **Fica para a edit-estilo.**
- **LGPD:** as imagens de criança precisam de licença ou autorização de uso. Não usar vídeo de criança de terceiros sem isso.

## 4. Técnico para as próximas etapas
- **Texto atrás da pessoa** (palavra-tema): precisa de recorte da pessoa. A `remove-background` do HyperFrames e o rembg baixam modelo. O rembg (u2net) vem do GitHub, que funciona, mas baixar precisa de autorização. Alternativa sem baixar: o fundo é fixo (câmera parada), então dá para separar a pessoa por diferença com um quadro de fundo limpo ou por cor (camiseta preta e cabelo escuro sobre a estante).
- **Resolução:** com o recorte de ~1,8x, a fonte fica com cerca de 600 px de largura. Entregar em 1080x1920 (não 4K) e conferir a nitidez no snapshot.
- O áudio já é limpo e alto. Normalizar a voz (-16 LUFS) antes de misturar a trilha, que deve ficar ~13 dB abaixo (ver `aprendizados.md`).

## 5. Conferir com o Matheus (antes de trechos/estilo)
- [x] **Transcrição (p01):** colada pelo Matheus em 19/11.
- [x] **Sobrenome:** **Rodegheri** (confirmado pelo Matheus em 19/11; a transcrição dizia "Rodigueri").
- [ ] Termos a conferir no áudio: "a confiança **de** criança" (da criança?); "afastá-**los** … protegê-**lo**" (concordância); "esconda um toque **a** uma conversa" (provável "**ou** uma conversa").
- [ ] **Tema sensível (abuso infantil):** as imagens de apoio não podem mostrar criança em situação vulnerável nem nada ambíguo. Preferir conversa entre pais e filho, mãos, abraço consentido, objetos e ambientes. Confirmar também se a palavra "pedófilo" entra escrita na tela (alcance da plataforma) ou só falada.
- [ ] Duração alvo: o modelo tem 2min08 e o bruto tem 3min15 de fala. Quanto cortar?
- [ ] Nome e título exatos na tela ("Dra. Beatriz", "Pediatra e Neurodesenvolvimento Infantil") devem ser confirmados, não copiados do modelo sem perguntar.
- [ ] Fonte das imagens ilustrativas e da trilha (direitos).
- [ ] Logo ou @ da doutora no final? (O modelo não tem.)

---

# Mapa do vídeo bia02 (edit-preparar, 23/11/2026)

Bruto: `BIA/20261116_171233.mp4` · 3:07,2 (187,2 s) · celular em pé, 1080x1920 na tela (gravado 1920x1080 com rotação -90) · ~29,8 fps **VFR** (5583 quadros) · AAC 48 kHz estéreo · **-11,4 LUFS**, fala limpa, sem música.
Folha: `_CLAUDE/folhas/bia02_a_cada_5s.jpg`. Transcrição limpa: `_CLAUDE/transcricao_limpa_bia02.txt` (37 linhas; a colada começava com "2)" = (0:02)). Energia por 0,1 s: `_CLAUDE/energia_bia02.npy`.

## Imagem
- Uma tomada, câmera fixa. Dra. Beatriz sentada, **blusa salmão** (no bia01 era camiseta preta), mesma estante ao fundo, mesa rosada e vinheta na base.
- Rosto ocupa ~25–30% da largura; olhos a ~25% da altura. Gesticula muito com as mãos na altura do peito (bom para close de rosto, como no bia01).
- **Objeto/mão desfocado entrando pela esquerda** em 0:00–0:02 (antes de começar a falar) e em ~1:00–1:02 (na pausa da retomada, ela se inclina para a câmera). Não usar esses quadros.

## Fala (pausas: limiar adaptativo -29 dB, piso de ruído alto — o -40 dB do bia01 não serve aqui)
| Bruto | O que é |
|---|---|
| 0,0–2,6 | silêncio inicial (mão na frente) |
| 2,6–~40 | gancho + chamada "salve esse vídeo" + "Primeiro, identifique…" |
| ~40–~59,9 | **1ª tomada:** "Mas se ela começa a gritar intensamente… aumentar ainda mais a tensão." |
| 59,8–62,7 | pausas seguidas (2,9 s) + ela se inclina para a câmera: **retomada** |
| 62,7–~80,5 | **2ª tomada da mesma fala** (correlação do espectro: 44,8→66,3; 51,6→72,15; 54,0→74,35 — deslocamento constante ~20,5 s) |
| ~80,7–85 | **fala nova sem transcrição** (antes de "(1:25) intensa, a criança…") — provável "Durante uma crise…" ⚠️ conferir de ouvido |
| 85–~181 | resto do conteúdo contínuo, pausas curtas normais |
| 181,9–187,2 | apresentação/fim; silêncio final a partir de ~186 |

## Conteúdo
| Tempo | Bloco |
|---|---|
| 0:02–0:11 | **Gancho:** "Se o seu filho começar a ter uma crise de birra intensa, a forma como você reage pode fazer toda a diferença." |
| 0:11–0:20 | "existe uma atitude simples… muitos pais fazem exatamente o contrário" (gancho aberto que é fechado em 1:45) |
| 0:20–0:26 | Chamada: salvar o vídeo |
| 0:26–0:40 | Primeiro: identificar (frustrada mas conversa → reconhecer sentimento, manter limites) |
| 0:40–1:25 | Crise intensa → mudar a abordagem (com a retomada acima) |
| 1:25–1:45 | Aproximar-se com calma, reduzir estímulos, frases curtas, segurança |
| 1:45–2:10 | **A atitude simples:** ajudar a recuperar a calma antes de ensinar |
| 2:10–2:34 | Depois da crise: conversar, nomear o sentimento; não gritar/ameaçar/humilhar |
| 2:34–2:42 | Chamada: compartilhar com outros pais |
| 2:42–2:49 | **Apresentação:** "Eu sou a doutora Beatriz, doutora Bia para vocês, médica, pediatra com atuação no neurodesenvolvimento infantil" |
| 2:49–3:06 | Chamada: seguir o perfil |

## Conferir (termos da transcrição)
- "nem **tender** a todas as exigências" (1:55) → provável "**atender**".
- "orientações **fundamentais** na ciência" (2:58) → provável "**fundamentadas**".
- "não ensinam estratégia saudável" (2:28) — confirmar plural.
- Trecho sem transcrição em ~80,7–85.

## Candidatos a espaço de B-roll (decidir na edit-trechos/estilo; o Matheus encaixa no editor)
Falas com imagem fácil de achar: "crise de birra intensa" (gancho), "gritar, chorar, se jogar no chão" (~0:40), "reduza os estímulos ao redor" (~1:32), "priorize a segurança" (~1:38), "converse sobre o que aconteceu" (~2:10), "evite gritar, ameaçar ou humilhar" (~2:21), "a maneira como a família enfrenta" (~2:39).
