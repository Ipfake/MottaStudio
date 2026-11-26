# Vídeo institucional SMV360°: prompts para animação 3D com IA

Pacote de prompts do vídeo "novo ciclo" (roteiro em `smv_institucional_roteiro.md`). Caminho escolhido pelo Matheus em 26/11: **personagens 3D gerados com IA**, no estilo dos modelos em `SMV/modelo de animação/`.

> **Antes de gerar qualquer imagem:**
> - Confirme com o Departamento de Tecnologia (tecnologia@modecenter.com.br) qual ferramenta de IA pode ser usada.
> - **Não envie para a ferramenta fotos com rostos** (a foto da equipe e a do corredor com alunos). Use só as fotos do espaço vazio como referência de cenário.
> - Os personagens são **fictícios**. Eles não podem parecer com nenhum aluno ou colaborador real.
> - Toda imagem gerada passa por **revisão humana** e pela aprovação do cliente antes de entrar no vídeo.

## Como usar
1. **Prompts em inglês:** as ferramentas de imagem e vídeo entendem melhor. O que vai na tela (narração e textos) fica em português.
2. **Ordem de geração:**
   1. As **fichas dos personagens** (seção 2). Escolha uma imagem aprovada de cada personagem.
   2. Os **planos** (seção 4), sempre usando a ficha aprovada como referência de personagem (o recurso costuma se chamar *character reference*, *reference image* ou *consistent character*).
   3. A animação de cada imagem (prompt de **movimento**, imagem para vídeo, 5 s).
3. **Bloco de estilo:** cole o bloco da seção 1 no fim de **todo** prompt de imagem. É ele que mantém a mesma cara em todos os planos.
4. **Formato:** 9:16 vertical (1080x1920), como os dois modelos. Se o cliente quiser 16:9 para YouTube ou telão, troque `vertical 9:16` por `horizontal 16:9` e gere de novo.
5. **Nada de texto ou logo gerado pela IA.** A IA deforma letras. Nomes ("SMV360° Coroados", "Experience", "Open"), legendas e logos entram na edição, com as logos reais de `SMV/animação/`. Por isso, todo prompt termina com `no text, no letters, no logos`.
6. **Arquivos:** salve em `SMV/institucional/ia/` com o número do plano (`P03_imagem_v1.png`, `P03_video_v1.mp4`). Assim a montagem encontra cada plano.

## 1. Bloco de estilo (colar em todo prompt de imagem)

```text
stylized 3D animated feature film look, soft rounded shapes, expressive large eyes, subsurface scattering skin, cinematic lighting with warm practical lights and neon accents in green, orange, red and teal, shallow depth of field, rich detail, gentle film grain, vertical 9:16 composition, no text, no letters, no logos, no watermark
```

**Paleta:** as cores do símbolo da logo (verde, laranja, vermelho, amarelo-limão e azul-petróleo) sobre ambientes escuros e quentes, como os neons e as luzes de LED lineares do espaço real.

## 2. Fichas dos personagens (gerar primeiro)

> **Mascote aprovado pelo Matheus em 26/11** ("Sim, com mascote"). Os três personagens são criação nova, não material da marca. Antes da publicação, mostre ao cliente as fichas geradas, principalmente a do mascote, que pode virar elemento recorrente da marca. Se o cliente recusar, os planos funcionam só com a instrutora e o aluno.

### Instrutora (guia da história)
```text
character turnaround sheet, front view, three-quarter view and side view of the same character on a plain dark grey background, a friendly female fitness coach in her early 30s, warm brown skin, dark curly hair in a high ponytail, confident kind smile, athletic build, black polo shirt with a small colorful triangular emblem on the chest, black training pants, white sneakers, lanyard with badge
```

### Aluno (a jornada do cliente)
```text
character turnaround sheet, front view, three-quarter view and side view of the same character on a plain dark grey background, a man in his early 40s starting at the gym, light olive skin, short dark hair with a little grey at the temples, slightly shy but hopeful expression, average build, grey hoodie, dark sweatpants, simple running shoes, small water bottle in hand
```

### Mascote "Tri" (confirmado)

O nome "Tri" é provisório e só é usado aqui na documentação. O mascote **não é chamado pelo nome no vídeo**, e a narração continua igual ao roteiro. Ele aparece em 10 dos 29 planos (P02, P05, P08, P11, P14, P16, P17, P20, P24 e P27).

```text
character turnaround sheet, front view, three-quarter view and side view of the same character on a plain dark grey background, a small cute rounded triangle-shaped creature made of thick glowing stripes in green, orange, red, lime yellow and teal, big round friendly eyes, tiny arms and short legs, soft glow, toy-like proportions, about knee height
```

## 3. Cenários (descrição para os prompts)

| Cenário | Descrição usada nos prompts | Referência real (só espaço, sem pessoas) |
|---|---|---|
| **Coroados (atual)** | `a modern gym with black ceiling and rectangular linear LED light frames, rows of gold and black weight machines, treadmills with teal screens, white walls with large teal geometric triangle mural, neon chevron arrows in orange, pink and purple, warm wooden floor` | `SMV/animação/...12.02.12`, `12.02.13`, `12.02.13 (1)` |
| **Peso livre** | `free weight area with bright red plate-loaded machines, dark rubber tile floor, wall of orange corrugated metal, square LED light frames, big mirrors` | `...12.02.14`, `...12.02.14 (1)` |
| **Sala Experience** | `group fitness studio with warm wooden floor, OSB wooden wall panels, square LED light frame on a black ceiling, colorful mood lighting, mirrors` | Fundo da foto da equipe (**usar só a descrição, nunca a foto**) |
| **Open (nova unidade)** | `a wide open-plan gym with no walls between areas, pilates reformers on one side, weight machines in the middle and a group class area on the other, high black ceiling with long linear LED lights, one continuous space, music visualized as soft glowing sound waves flowing through the air` | **Não há foto.** É uma ilustração conceitual: pedir ao cliente fotos ou planta da obra e avisar que a imagem é ilustrativa |

## 4. Planos

Narração (cerca de 2 min 30 s) dividida em 29 planos de ~5 s. A coluna **Na tela** é feita na edição, não pela IA.

### Cena 1: gancho (~9 s)

**P01** · Narração: "Toda grande história começa com uma pergunta simples:"
- Imagem: `total darkness, a gym door slowly opening, a thin vertical beam of warm light spilling into the dark, dust particles floating in the light beam, mysterious and hopeful mood`
- Movimento: `the door slowly opens wider, light beam grows across the floor, slow push-in, dust particles drift`

**P02** · Narração: "e se uma academia fosse feita para cuidar de pessoas? Não de corpos. De pessoas."
- Imagem: `[ALUNO] standing in a doorway seen from behind, silhouette against a warm glowing gym interior, looking in with curiosity, [MASCOTE] peeking from behind the door frame`
- Movimento: `the man takes a hesitant step forward, the small creature peeks out and blinks, warm light flickers softly, slow dolly forward`
- Na tela: "Não de corpos. **De pessoas.**"

### Cena 2: a origem (~34 s)

**P03** · "Foi assim que a SMV nasceu. Com um ideal: cuidar de pessoas."
- Imagem: `a small cozy gym reception in the early days, simple wooden counter, a few plants, a single neon light, [INSTRUTORA] arranging things behind the counter, nostalgic warm sepia-tinted lighting`
- Movimento: `slow pan right, the coach places a small plant on the counter and smiles, warm light breathes`
- Na tela: logo colorida pequena, "cuidar de pessoas"

**P04** · "Porque a gente sempre soube que academia não é só estética, nem só musculação."
- Imagem: `close-up of hands loading a weight plate onto a bar in a gym, then a mirror reflection, moody low-key lighting`
- Movimento: `hands slide the plate onto the bar in slow motion, rack focus to the mirror`

**P05** · "É conexão. É a experiência que o cliente vive desde o primeiro dia da jornada dele,"
- Imagem: `[INSTRUTORA] warmly welcoming [ALUNO] on his first day, handshake at the gym entrance, [MASCOTE] waving next to them, [CENÁRIO COROADOS] in background`
- Movimento: `handshake turns into a friendly pat on the shoulder, the creature waves happily, slow orbit around them`

**P06** · "e em cada passo do caminho ao nosso lado."
- Imagem: `[ALUNO] walking on a treadmill with a determined smile, [INSTRUTORA] beside him giving encouragement, row of treadmills with teal screens, linear LED lights overhead`
- Movimento: `steady walking cycle, coach gives a thumbs up, camera tracks slowly sideways`

**P07** · "Aqui, a gente quis gerar conforto. Quis gerar uma fuga da rotina e das circunstâncias do dia a dia."
- Imagem: `split moment: on the left a grey rainy city street with stressed commuters, on the right the warm colorful gym interior, [ALUNO] stepping through a glowing doorway from grey to color`
- Movimento: `the man walks from the grey side into the colorful side, his posture relaxes, colors bloom around him`

**P08** · "Um lugar onde a pessoa chega e respira. Esse sempre foi o projeto da SMV."
- Imagem: `[ALUNO] sitting on a bench after training, eyes closed, deep relaxed breath, towel on shoulders, [MASCOTE] sitting next to him copying the pose, neon chevron arrows glowing on the wall`
- Movimento: `chest rises with a deep breath, shoulders drop, the creature breathes in sync, slow pull-back`
- Na tela: "chega e **respira**"

### Cena 3: a virada (~39 s)

**P09** · "Durante esses anos, ficamos conhecidos como Academia SMV 360 Coroados, pelo lugar onde estamos."
- Imagem: `night view of a lively neighborhood street, a gym facade with warm light and colorful neon inside, people silhouettes training behind the windows, cinematic establishing shot`
- Movimento: `slow aerial drift toward the facade, windows glow, cars pass with light trails`
- Na tela: **"SMV360° Coroados"** (texto e logo na edição)

**P10** · "Mas, com tudo o que construímos e com tudo o que vivemos na história das pessoas,"
- Imagem: `a wall of small glowing photo frames showing happy moments in the gym (high fives, group classes, achievements), [INSTRUTORA] looking at them with emotion, warm light`
- Movimento: `frames light up one by one, slow push-in on the coach's face`

**P11** · "a gente entendeu uma coisa: a SMV precisa passar para um novo tempo."
- Imagem: `[INSTRUTORA] and [MASCOTE] looking at a sunrise through the gym window, golden morning light flooding the room, sense of a new beginning`
- Movimento: `sunlight sweeps across the floor, the creature's stripes glow brighter, slow camera rise`

**P12** · "Hoje, um novo ciclo começa. Deixamos de ser SMV 360 Coroados"
- Imagem: `close-up of a dark gym wall with an empty sign area, soft glowing light particles gathering in front of it, dramatic lighting, empty space in the center for a title`
- Movimento: `light particles swirl and gather toward the center, slow push-in`
- Na tela: "Coroados" se desfaz em partículas (edição)

**P13** · "e nos tornamos SMV 360 Experience."
- Imagem: `the same wall now bursting with colorful light in green, orange, red and teal, beams of light radiating from the center, celebratory mood, empty center for a title`
- Movimento: `burst of colorful light expands from the center, glow pulses, slight camera shake`
- Na tela: **"SMV360° Experience"** (logo real)

**P14** · "Porque a experiência de cada cliente é a nossa maior satisfação."
- Imagem: `[ALUNO] finishing a workout with a proud smile, [INSTRUTORA] high-fiving him, [MASCOTE] jumping with joy, [CENÁRIO PESO LIVRE]`
- Movimento: `high five in slow motion, the creature jumps, sparkles of light, slow orbit`

**P15** · "E junto com ela vem a Sala Experience:"
- Imagem: `wide shot of [CENÁRIO SALA EXPERIENCE] glowing, door opening into it, colorful mood lights switching on`
- Movimento: `lights switch on in sequence from back to front, slow dolly in through the door`
- Na tela: **"Sala Experience"**

**P16** · "o espaço onde a gente convida as pessoas a participar das nossas coletivas e viver algo em grupo."
- Imagem: `a diverse group of stylized fictional characters doing an energetic group fitness class together in [CENÁRIO SALA EXPERIENCE], [INSTRUTORA] leading in front, [ALUNO] among them smiling, [MASCOTE] copying the moves`
- Movimento: `everyone does a synchronized jump step, the creature follows a beat late, colored lights pulse to the rhythm`

### Cena 4: o anúncio (~19 s)

**P17** · "Mas essa história não termina aqui."
- Imagem: `[MASCOTE] alone in the dark gym at night, looking up at a glowing map hologram floating in the air, mysterious mood`
- Movimento: `music swell moment, the creature turns toward camera, hologram flickers on, slow push-in`

**P18** · "Sem deixar de lado o que acreditamos e a nossa forma de trabalhar, nós entendemos que precisamos ir além."
- Imagem: `stylized 3D city map seen from above at night, one glowing point in colorful light, a light path starting to draw toward a second location`
- Movimento: `the light path draws across the map from the first point to a new point, camera follows from above`

**P19** · "Porque o que a gente acredita e faz precisa alcançar mais pessoas."
- Imagem: `the new glowing point on the map rising up into a 3D building made of light, many small stylized people walking toward it from all directions`
- Movimento: `the building rises from the map, little figures stream toward it, camera tilts down to street level`

**P20** · "Por isso, hoje anunciamos a nossa nova unidade: SMV 360 Open."
- Imagem: `a large new modern gym entrance at dusk, big glass front, warm interior light, construction finishing touches, [INSTRUTORA] and [ALUNO] standing in front looking amazed, [MASCOTE] on the man's shoulder, empty space above the entrance for a title`
- Movimento: `interior lights turn on all at once, characters react with wonder, slow crane up`
- Na tela: **"SMV360° Open"** (logo real). Ilustração conceitual: avisar o cliente

### Cena 5: o conceito (~26 s)

**P21** · "A Open nasce com um conceito aberto: uma academia ampla, com espaços integrados, onde tudo se conecta."
- Imagem: `[CENÁRIO OPEN] wide establishing shot from a high angle, warm and colorful, no walls between areas`
- Movimento: `slow sweeping camera move across the whole space from high angle, LED lights flicker on in a wave`

**P22** · "Sala de pilates,"
- Imagem: `pilates reformer area inside [CENÁRIO OPEN], fictional characters doing calm pilates moves, soft light`
- Movimento: `smooth controlled pilates movement, slow lateral track`

**P23** · "musculação e coletivas no mesmo ambiente."
- Imagem: `inside [CENÁRIO OPEN], foreground weight machines with [ALUNO] training, background group class led by [INSTRUTORA], all visible in one continuous space`
- Movimento: `rack focus from the man in the foreground to the group class in the background`

**P24** · "E a música que toca nas aulas coletivas também toca na musculação, para o ambiente ser um só."
- Imagem: `glowing colorful sound waves flowing from the group class area across the whole open gym and wrapping around people training on machines, [MASCOTE] riding a sound wave happily`
- Movimento: `sound waves flow and pulse to a beat across the space, the creature surfs the wave, people nod to the rhythm`

**P25** · "Um lugar aberto, mas sempre conectado. Porque, independentemente de qualquer coisa, nós entendemos que conexão é o que nos torna SMV 360."
- Imagem: `top-down view of [CENÁRIO OPEN] where thin glowing lines in green, orange, red and teal connect all the people training, forming a large triangle shape`
- Movimento: `the glowing lines draw between people one by one and close into a triangle, camera rises slowly`
- Na tela: "**conexão**"

### Cena 6: fechamento (~24 s)

**P26** · "O novo ciclo está prestes a começar."
- Imagem: `[INSTRUTORA] standing in an empty gym at dawn, turning off the last light, looking at the camera with a confident smile`
- Movimento: `she turns toward camera and smiles, morning light rises behind her`

**P27** · "E cada pessoa que conhece a SMV e faz parte da nossa história, dos colaboradores aos nossos alunos, merece e pertence ao que está para acontecer."
- Imagem: `a big group of diverse fictional stylized characters (coaches in black polo shirts and students in colorful t-shirts) gathered together in [CENÁRIO SALA EXPERIENCE], cheering, [INSTRUTORA], [ALUNO] and [MASCOTE] in front`
- Movimento: `the group cheers and raises their arms, confetti of colored light falls, slow push-in`
- **Nota:** a foto real da equipe (`...12.02.14 (2)`) pode entrar aqui **como foto real, na edição**, se houver autorização de imagem. Nunca como referência para a IA

**P28** · "Um novo conceito de academia: SMV 360 Open. E a continuidade de tudo em que a gente acredita: SMV 360 Experience."
- Imagem: `two glowing gym buildings side by side at night connected by a bridge of colorful light, both with empty sign areas for titles`
- Movimento: `the light bridge pulses between the two buildings, slow pull-back`
- Na tela: logos **Open** e **Experience** lado a lado

**P29** · "SMV 360. Sua melhor versão."
- Sem IA: **assinatura com a logo real** (`SMV/animação/a.jpeg` ou a horizontal branca), animada na edição, como no vídeo Novembro Azul.

## 5. Dicas de geração
- **Consistência:** gere 4 variações de cada plano e escolha a que mais se parece com a ficha aprovada. Rosto, roupa e cores devem bater em todos os planos.
- **Planos de grupo** (P16, P27) são os mais difíceis. Se a ferramenta misturar os rostos, gere os personagens principais em primeiro plano e o grupo desfocado ao fundo.
- **Movimento:** prefira movimentos lentos de câmera. Movimentos rápidos de mãos e rosto costumam deformar.
- **Lábios:** os personagens não falam. A narração é voz em off, o que evita sincronia labial.
