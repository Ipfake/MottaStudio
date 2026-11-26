# Aprendizados: erros e acertos do projeto Livres

Registro do que deu certo e do que deu errado nos cortes de vídeo e posts da Igreja Batista Ministério Livres em Cristo (IBMLC). Serve de base para os próximos trabalhos.
Atualizado em 09/11/2026. Os itens novos entram na seção do tema.

> Todo arquivo `.md` do projeto fica nesta pasta (`contexto geral`).

## Arquivos desta pasta

| Arquivo | Conteúdo |
|---|---|
| `COMECE_AQUI.md` | **Ler primeiro**: como retomar o projeto em outro computador (regras, pessoas, pastas, scripts, ambiente, pendências) |
| `aprendizados.md` | Este registro de erros e acertos |
| `resumo_cortes_ministracao.md` | Os 5 cortes de vídeo (Reels) da ministração de 08/11 |
| `ints.md` | Legenda e fontes do carrossel da ministração "Deus tem um plano de redenção" |
| `fas.md` | Legenda e fontes do carrossel "Novembro na Livres" |
| `legenda_post.md` | Legenda e fontes do carrossel "Dezembro na Livres" |
| `agenda_semanal.md` | Carrossel da agenda semanal (versão atual: sistema visual da identidade) |
| `motta_studio_especificacao.md` | Especificação do Motta Studio (estúdio automatizado). **Ainda não construir** |
| `motta_studio_analise.md` | Análise da especificação: o que já funciona, bloqueios, conflitos com regras e fases |
| `referencias_edicao_instagram.md` | **Padrão de edição das referências do Instagram** (ritmo, voz sobre b-roll, música por baixo, texto cinético). Ler antes de editar vídeo |
| `video_feed_louvor_ministracao.md` | Vídeo de feed (louvor + ministração) feito com FFmpeg + HyperFrames |
| `cortes_deus_tem_um_plano.md` | Reels e arte do YouTube da ministração "Deus tem um plano mesmo quando você não entende" (estilo claro) |
| `legenda_novo_aqui.md` | Legenda do carrossel "É novo aqui na Livres?" (completa e curta) |
| `legenda_reforma_daniel.md` | Legenda do post "A urgência de uma reforma" (completa e curta) |
| `frase_oferta.md` | Frase e ministração curta para o momento da oferta (texto falado, não arte) |
| `post_39mil_youtube.md` | Post comemorativo dos 39 mil inscritos no YouTube (feed + stories) e legenda |
| `arte_reforma_daniel.md` | Artes "A urgência de uma reforma" (Presb. Daniel): feed + 2x 1920x1080 |
| `carrossel_novo_aqui.md` | Carrossel de boas-vindas "É novo aqui na Livres?" (7 slides) e pendência dos telefones |
| `video_feed_ceia.md` | Vídeo de feed da Ceia do Senhor (Presb. Daniel + "A morte vencestes"), 16:9 e vertical |
| `layouts_usados.md` | Composições e fotos já usadas, mais ideias ainda não usadas (consultar antes de criar) |
| `sistema_visual_livres.md` | Sistema visual proposto (paleta HEX, fonte, foto, linguagem por programação) a partir do projeto de identidade |
| `Identidade_Visual_Livres_em_Cristo/` | Projeto de identidade visual enviado pelo Matheus (briefing, modelos, vídeo, plano) |

## 1. Ambiente e ferramentas (computador da empresa)

- **Bloqueado pela rede:** o huggingface.co dá "erro 499 antivirus", então o Whisper não baixa modelo. O MediaPipe 1.x também precisaria baixar o modelo à parte.
- **Funciona:** o GitHub (`github.com/google/fonts`) e o PyPI (pip).
- **Python:** usar o `py -3.12`. O 3.15 não tem pacote pronto do `tokenizers`, e a compilação dele falha por SSL.
- **ffmpeg 9:** usar `-/filter_complex arquivo.txt`. O `-filter_complex_script` foi removido.
- **Fontes no libass (legendas dos vídeos):** a Bahnschrift funciona, mas as variantes "Condensed" não. No Pillow (posts), as variantes funcionam.
- **Fontes baixadas** (pasta `fontes/`, licença OFL): Outfit, Fraunces, Archivo e DM Serif Display.
- **Transcrição em outro formato (19/11, BIA):** quando não há YouTube, o Matheus pode colar uma transcrição com o tempo entre parênteses, no meio do texto (`(0:05) frase…`). O `limpar_transcricao.py` não lê esse formato; converter separando por `\((\d+):(\d\d)\)`. Lacunas grandes entre tempos (13–16 s) indicaram retomadas da fala.
- **`ver.py status` pelo Bash** quebra no caractere → (console cp1252): rodar com `PYTHONIOENCODING=utf-8` ou pelo PowerShell.

## 2. Cortes de vídeo (Reels)

- **Transcrição:** veio colada do YouTube, só com o tempo de cada linha. Os cortes variam de 1 a 3 segundos, e a legenda é sincronizada por bloco, não por palavra.
- **Acerto:** layout com o vídeo num painel de cantos arredondados, fundo desfocado escuro, Bahnschrift branca, destaque no vermelho da logo (#DB0000), logo no topo e tela final de 1,6s com a logo. Esse padrão foi aprovado.
- **Erro:** título longo quebrava em duas linhas e a barra vermelha ficava em cima do texto. Agora a quebra é definida à mão, com `|` no título.
- **Erro:** a mulher sentada na frente do ministro nos cortes 1 e 2. Corrigi fechando o enquadramento só nos planos abertos, com detecção de troca de câmera.
- **Erro do texto automático:** "seia" no lugar de "ceia", e "não é Jesus" no lugar de "não, é Jesus". Esses trechos sempre vão para conferência com o Matheus.

### Emendas de retomada sem respirar nem repetir (19/11, BIA)
- **Erro:** o silencedetect conta a **respiração funda** como fala (2:37,2–2:38,3 parecia o começo da frase). O Matheus viu na hora: "tá aparecendo ela respirando". **Acerto:** separar voz de ar pelo tom (`scripts/voz_respiracao.py`: autocorrelação 80–400 Hz + nível): voz = tonal > 0,5; respiração = ruído sem tom, com muito agudo. A emenda começa no instante em que a voz (e a boca) abre.
- **Erro:** a transcrição colada **junta as tomadas** e esconde a frase dita duas vezes ("Parece simples," antes e depois da pausa). **Acerto:** comparar o ritmo das sílabas (picos de voz e micro-pausas) antes e depois da pausa; e na dúvida cortar **antes** da 1ª tomada da frase, nunca depois. Conferir os quadros da boca nas pontas.
- **Gosto do Matheus:** emenda tem que ser **suave**. Corte seco e corte com zoom foram reprovados; aprovado: **fusão de 0,25 s no mesmo enquadramento** (com zoom diferente aparece rosto fantasma), o som da 1ª parte some sobre o silêncio e a 2ª entra logo antes da voz; pausa natural ~0,4 s entre frases (completar com quadro congelado se faltar).
- Mandar prévias curtas (10 s, 540 px) de cada emenda antes de gravar o JSON: custou 4 rodadas, mas pegou o que o espectrograma não mostrou.
- **Erro (v1 da Bia, apontado pelo Matheus):** a retomada **voltou uma frase inteira para trás** ("A terceira característica…" + "Parece simples"), e eu só procurei a repetição de "Parece simples". Resultado: a frase da característica saiu duas vezes (1:39 e 1:42). **Acerto:** antes de fechar uma emenda, comparar o espectro (32 bandas log, correlação) dos ~4 s **antes** da pausa com o começo da retomada (`scripts/repeticao_fala.py`); correlação ≥ 0,6 com deslocamento constante = mesma fala. A retomada começa na 1ª frase que **não** se repete.
- **Tempo de linha sem Whisper:** contar os núcleos de sílaba (picos do envelope 300–2500 Hz, `scripts/silabas.py`) bate ~1:1 com as sílabas do texto. Serviu para achar onde cai a próxima linha quando o tempo da transcrição colada erra (1:55 era 1:56,4).
- **HyperFrames recusa projeto > 2 GB** (`PLAN_TOO_LARGE`): ele empacota a pasta inteira, e os renders v1/v2 salvos em `render/` dentro do projeto estouraram o limite. **Renderizar numa pasta limpa** (só `index.html`, `assets/` e a mídia usada) e mandar a saída para fora dela (`motion/<projeto>/<id>_renders/`). `--start/--end` faz prévia de um pedaço sem projeto à parte.
- **Legenda da Bia (v3, pedido do Matheus):** "mais dinâmica, igual aos cortes da Livres" = marca-texto (blocos de 1–3 palavras em caixa que entra com pulo; palavra-chave sozinha em outra cor), nas cores da cliente. E **mais baixa**: a 60% ficava "perto do queixo"; 73% (entre os broches) ficou bom. Em gravação sentada, a pessoa se mexe: medir queixo e broches em vários quadros, não em um.
- **Gosto do Matheus (19/11):** troca brusca de layout seguida de zoom 0,3 s depois = "corte seco". Saída do gancho em tela dividida: movimento único (imagem sobe, ela ocupa a tela, 0,45 s) e nenhum zoom nos 4 s seguintes.

### Montagem da Dra. Bia (19/11)
- **`trilha_pad.py` travava em vídeo longo:** cada acorde calculava os senos do vídeo inteiro (tempo ao quadrado + pouca RAM): 2:52 ficou 27 min parado. Corrigido: cada acorde só no trecho em que soa (mesmo som, ~1 min).
- **HyperFrames:** `<video>` com `data-start` não pode ficar dentro de `<div>` com `data-start` (lint `video_nested_in_timed_element`: a imagem congela ou some). Vídeo direto no palco, com `id`; janela arredondada = `border-radius` no próprio `<video>`. Não animar `letterSpacing`.
- **Caixas de texto:** tamanho pela quantidade de letras (Archivo 62% 900 ≈ 0,47 em por letra; até ~880 px). Texto longo vazou a borda no 1º snapshot.
- **Imagem de apoio em tema sensível:** a família só entra depois da frase "abusador pode se aproximar", para a cena não parecer ligada ao abusador.
- **Render (19/11):** 2:52 em 1080x1920 com 6 vídeos de apoio levou 25 min (2 workers, ~8,8 min por minuto de vídeo; extração das mídias ~2,5 min antes de começar). O `render` não mostra progresso se a saída for filtrada: para responder "quanto falta", contar os `frame_*.jpg` em `%TEMP%\hf-render-*\worker-*` contra o total (duração × 30).

### HyperFrames (instalado em 10/11/2026)
- Instalado localmente em `motion/` (`npm install hyperframes`, v0.9.29). Usa o Chrome do sistema e o FFmpeg. Telemetria desligada (`npx hyperframes telemetry disable`).
- **Divisão de trabalho que funcionou:** o FFmpeg monta a base (cortes, cor, layout 4:5, áudio normalizado, transições) e o HyperFrames anima por cima (título, rótulos, legendas e tela final), num `index.html` com GSAP.
- O GSAP vai copiado para `assets/` (não depende de CDN). A fonte Outfit vai em `assets/` via `@font-face`.
- Comandos: `npx hyperframes lint`, `snapshot --at t1,t2` (confere quadros antes de renderizar) e `render -q standard -w 2 -o arquivo.mp4`.
- A máquina tem pouca RAM livre (cerca de 0,3 GB): usar 2 workers.
- Ferramentas dele que dependem de modelo (transcribe, remove-background) devem esbarrar no bloqueio de rede. Ainda não testadas.

### Erro grave em vídeo: "edição porca" (10/11/2026)
- O primeiro vídeo de feed tinha trechos longos e inteiros um depois do outro, faixa pequena sobre fundo e legenda comum. O Matheus chamou de "edição porca".
- **Regra para vídeo:** seguir `referencias_edicao_instagram.md`:
  - cortes a cada 1,5 a 3 s;
  - voz do pregador sobre imagens do louvor e da igreja;
  - louvor como cama abaixada sob a voz (sidechain);
  - tela cheia e cor cinematográfica, com P&B pontual;
  - frase-chave gigante e legenda pequena;
  - abertura com flashes e final com a logo;
  - -14 LUFS.

### Sincronia de legenda sem Whisper (10/11/2026)
- **Erro:** as legendas ficaram ~1 s atrasadas na fala A e até 2 s na fala B. A transcrição do YouTube marca o começo de cada linha **com atraso**, e eu distribuía o texto a partir desse tempo.
- **Acerto:** medir onde a voz realmente fala, com `silencedetect` (highpass 120 + lowpass 4000, -32 dB, d=0,18). Prender cada legenda e frase gigante no **início real** do trecho de fala. Dentro de um trecho contínuo, dividir o tempo pela quantidade de letras.
- Sempre conferir sincronia assim antes de renderizar. A sincronia por palavra de verdade só vem com o Whisper liberado.
- **Segundo erro (fala B, a partir de 36 s):** tratei a primeira pausa como fim da frase. Mas o pregador falava devagar, com pausas no meio ("A cruz estava no centro... do plano eterno... de Deus"), e a frase ia até 38,1 s. Com isso, adiantei em ~2 s tudo o que vinha depois.
- **Regra:** a linha da transcrição dura até a próxima linha. Dentro desse intervalo, juntar os trechos de fala com pausas curtas (menos de 1 s). Só considerar "fim de frase" na pausa maior que antecede a próxima linha. Neste vídeo, os tempos das linhas do YouTube vinham ~0,5 s **adiantados** em relação à voz.

### Versão vertical a partir de gravação 640x360
- Tela cheia vertical (corte 9:16) amplia mais de 5x e borra.
- **Solução usada:** quadro quadrado de 1080x1080 (ampliação 3x) enquadrado no assunto de cada plano, sobre o próprio vídeo desfocado e escurecido. O texto gigante fica por cima, e a legenda pequena fica acima da faixa da interface do Reels (cerca de 330 px da base). Script: `edl_vertical.py`.
- Pregador no centro do palco: enquadrar em ~0,52 da largura.

### Reels no estilo claro (10/11/2026, "Deus tem um plano")
- **Pedido do Matheus:** sair do visual "dark" e seguir as referências novas (IMG_4441–4444). Ver `referencias_edicao_instagram.md`.
- **Erro de ambiente:** o OpenCV instalado (5.0) não traz os arquivos `haarcascade` e não há modelo de rosto. Baixar o modelo pediria autorização.
- **Acerto sem baixar nada:**
  - Achar o pastor pela **cor de pele** (YCrCb, Cr 138–178, Cb 80–128), só nos 65% de cima do quadro. O fundo azul e roxo do palco e a logo branca não entram.
  - Escolher a mancha grande, alta e **redonda** (a cabeça). Braço levantado é comprido e perde.
  - Suavizar por plano (gaussiana de ~0,3 s) e detectar troca de câmera pela diferença entre quadros.
- **Legenda palavra a palavra sem Whisper:** o início real de cada linha é o fim de pausa mais próximo do tempo do YouTube (que vinha 0,2 a 0,9 s **adiantado** neste vídeo). Dentro da linha, as palavras são distribuídas pelo tempo de voz, com peso pelo número de letras e um peso extra na pontuação.

### Arte de YouTube (thumbnail)
- **Erro:** painel off-white com foto em diagonal ficou com cara de slide de apresentação. O Matheus não gostou.
- **Acerto:** foto viva em tela cheia, com a pessoa grande e o fundo estendido com o próprio palco desfocado. Título enorme em 2 linhas (uma em cor de destaque), frase curta em itálico e logo pequena. Precisa funcionar em tamanho pequeno.
- **Modelos de referência (Pinterest, 10/11):** pasta `br.pinterest.com/KenTram/church-sermon-thumbnails` e busca "sermon thumbnail youtube". O que se repete:
  - **Título em 3 níveis:** linha pequena + palavra-chave gigante condensada + linha pequena ("O AMOR DE / **DEUS** / que nos alcançou").
  - **Pastor recortado** grande de um lado, olhando ou falando para o lado do título.
  - **Fundo de cor viva e clara** (amarelo, laranja, azul), com grão e grafismo simples (círculos, formas).
  - Sans pesada misturada com serifada itálica. Moldura fina arredondada com textos miúdos no topo. Nome do pastor pequeno.
- **v3 (10/11, reprovada: "muito estranho" e recorte errado):** segue esse padrão, no azul vivo da identidade, com o Pr. Saulo recortado da foto `...069341` (camiseta branca em fundo preto). Script `thumb_plano3.py`, recorte `recorte_saulo.py`.
- **Erro da v3:** o pastor recortado **inteiro**, colado num fundo chapado, fica com cara de montagem. O braço de baixo foi cortado reto e a pessoa parece flutuar.
- **Modelo escolhido pelo Matheus:** "CONFIA NO SENHOR" (Igreja Impactados, Bp. Rinaldo Silva). Como funciona:
  - Fundo claro de cor (pêssego) e **cartão arredondado com a própria foto** em tom quente, sangrando pela direita.
  - Só a cabeça ou o braço **sai do cartão**. O recorte só aparece nessa parte; dentro do cartão é a foto real, então fica natural.
  - Título em 3 níveis: linha média + palavra gigante condensada **com degradê** (creme para laranja) + linha média.
  - Textos miúdos no topo do cartão e nome do pastor embaixo, à esquerda.
- **v4 (10/11):** feita nesse modelo, em duas cores (laranja como o modelo e azul da identidade). Script `thumb_plano4.py <raiz> <recorte> <saída> laranja|azul`.
- **Erros apontados na v4 (10/11):**
  - A parte de trás da cabeça saiu cortada reta. A nuca na sombra tem quase o mesmo brilho do fundo preto, e o recorte a tratou como fundo.
  - O pastor estava tingido de laranja. No modelo, **só o fundo recebe o tom; a pessoa fica na cor natural.**
- **Acerto:**
  - Desenhar à mão (polígono com pontos medidos numa cópia clareada da foto, com régua de pixels) o contorno da cabeça e da nuca, o antebraço do microfone e o braço de baixo. Tudo como frente certa.
  - Usar a máscara da pessoa para juntar a foto natural (leve contraste e calor) com o fundo em duotone. O brilho de palco também só se aplica fora da pessoa.
  - **Conferir sempre a cabeça em zoom de 2x antes de entregar**, principalmente onde ela sai do cartão.
- **Erro seguinte (10/11): a barba saiu cortada.** A parte de baixo da barba e o queixo são escuros como o fundo, ficaram fora da máscara e pegaram o tom azul ou laranja do fundo.
- **Acerto:** sobrepor o contorno atual do recorte (linha vermelha) numa cópia clareada 3x da foto. Isso mostra na hora o que ficou de fora. Depois, desenhar o polígono da barba por fora da textura dos pelos.
- **Regra para pessoa com barba ou cabelo escuro em fundo escuro:** antes de entregar, conferir rosto, barba e nuca com essa sobreposição, não só a imagem final.
- **Recorte em fundo preto:** as marcas de "frente certa" do GrabCut precisam ficar **por dentro** do perfil. Caixa larga deixa pedaços pretos colados no rosto e na mão. Pixel muito escuro ligado à borda vira fundo. Microfone preto em fundo preto: desenhar à mão como frente.

### Mapa do vídeo do culto (videoplayback.mp4, 2h21)
- 0:00 título; 0:01:30–0:29:30 **louvor**; 0:29:30–0:32 avisos; 0:32:30–0:50:30 momento da oferta (faixa de contribuição na tela, **não usar**); 0:51–1:00:30 **louvor**; 1:01 em diante, Ceia (Presb. Daniel) e pregação (Presb. Ronaldo, 1:28:52).
- Melhores momentos do louvor: 0:15:30 (irmão de barba), 0:16:10 (irmã adorando), 0:17:06 (braços abertos), 0:17:26–0:18:10 (cantora, mão levantada), 0:53:06 (irmã de braços abertos), 0:55:18 (cantora, intensa), 0:55:54 (irmão adorando), 0:56:14 (senhora de mãos erguidas), 0:58:10 (clímax da cantora), 1:00:34 (cantora em close).
- **Ceia (Presb. Daniel):** 1:10:15–1:10:46 "a ceia é um lembrete constante..."; 1:13:23–1:13:50 "Jesus me substituiu... e eu vivo pra glória dele"; 1:23:56–1:24:37 e 1:25:20–1:26:07 música "A morte vencestes" **cantada sem fala** (boa para cama); 1:24:51 pão; 1:26:13 cálice.
- **B-roll da Ceia:** 1:22:16 bandeja de copinhos (close); 1:22:34–1:22:42 servindo os copinhos; 1:24:12–1:24:24 cantoras em close; 1:24:55–1:25:01 irmã erguendo o pão; 1:26:16–1:26:26 irmã de costas erguendo o cálice; 1:28:08–1:28:24 cantoras. Em 1:20:36–1:20:56 (palco com servidores) aparece uma irmã de jaleco branco: evitar.

### Vídeo de feed da Ceia (10/11/2026)
- **Acerto:** mesmo padrão do v2 aprovado, com variação nova: referência bíblica pequena no alto (traço vermelho + "LUCAS 22.19/22.20") enquanto ele lê o texto do pão e do cálice.
- **Fala com música ao vivo por baixo:** o `silencedetect` comum não acha pausa nenhuma. **Acerto:** isolar a voz pelo canal central (`pan=mono|c0=0.5*c0+0.5*c1`, highpass 300, lowpass 3400, -20/-24 dB) e comparar com o canal lateral (`0.5*c0-0.5*c1`), que só tem música.
- **Áudio:** nos trechos ao vivo (pão e cálice) a cama sai e entra o som original, que já tem a música. A cama usa dois trechos cantados sem fala, para não vazar voz de outro momento por baixo.
- **Corte de fala:** tirei o "Fala assim:" (convite para a igreja repetir) e emendei "...que me substituiu" com "Jesus me substituiu", no corte de imagem, para a emenda não aparecer.
- **Erro (final da Ceia, apontado pelo Matheus):**
  - Legenda: "E EU VIVO" entrava ~0,7 s antes da fala. "ME SUBSTITUIU" ficava na tela depois que ele já tinha parado.
  - Transição: a voz era cortada seco no começo da vibração da igreja, com um buraco de som até a cama voltar. A troca do som ao vivo do cálice para a cama também era curta (0,3 s).
  - Causa: em falas curtas e enfáticas (~0,9 s cada, com a igreja repetindo entre elas), dividir a frase pelo número de letras não funciona.
- **Acerto:**
  - Gerar o espectrograma do trecho (`showspectrumpic`) e prender cada frase gigante no bloco de voz visível. Cada bloco é uma frase.
  - Deixar a vibração ou o aplauso da igreja entrar depois da última frase, como som ao vivo que não abaixa a cama.
  - Cruzar som ao vivo e cama em 1,2 s com curva suave (`curve=qsin`).
- **Enquadramento:** nos planos de 1:10–1:14 a irmã de branco senta na frente do púlpito. 16:9: `crop=352:198:95:4`. Vertical: quadrado de 210 px em (135, 0). O roteiro guarda o recorte por plano no `edl.json`.

## 3. Posts de Instagram: estilo

- **Erro:** fundo preto com fotos em preto e branco. O Matheus achou que "parece de luto".
- **Erro:** fontes do Windows (Segoe, Bodoni) e granulação forte. A qualidade foi chamada de "meio bosta".
- **Acerto:** estilo Abba Pai (abbapaichurch). Foto colorida em tons quentes, título gigante creme atrás da pessoa, etiqueta com o nome, textos pequenos nos cantos e granulação bem leve.
- **Acerto em carrossel de mês:** capa com o mês gigante ("NO/VEM/BRO // NA LIVRES"), calendário "Eventos do mês" em painel, tema do mês, cartões de eventos e convocação.
- **Fontes (histórico):** nos carrosséis quentes usei Outfit + Fraunces + Archivo. **Pelo briefing, o certo é uma família só (Outfit).**
- **Pinterest de referência** (`br.pinterest.com/minimimsb/post-para-instagram-da-igreja`): quase tudo é fundo (natureza, cruz, mar, bege com neve e brilho para o Natal) e tipografia jovem ou "grunge".
- **Modelos de layout do Pinterest** (pins "culto jovem", "Roda de conversa", "Culto Teens", "Evangelho hoje"): estilo colagem. Papel com textura, papel rasgado, fita adesiva, pessoa como adesivo com contorno branco grosso, palavra repetida no fundo, letra condensada pesada e anotação manuscrita (Segoe Print). Script em `agenda_semanal.py`.
- **Acerto:** o adesivo com contorno branco esconde as imperfeições do recorte. É o melhor jeito de usar pessoa recortada.
- **Erro:** etiqueta de papel com tamanho fixo cortava o texto (DOMINGO, ORAÇÃO, QUINTA). Agora a etiqueta tem o tamanho do texto (função `etiqueta`).
- **Erro:** pessoa grande demais atrás dos blocos de título, com o rosto coberto. O rosto precisa ficar livre, longe das etiquetas.
- **Acerto:** a foto cortada no topo da cabeça pela borda do arquivo ganha uma fita adesiva por cima, para disfarçar.
- **Erro (10/11/2026):** mesmo com os ajustes, o Matheus achou a colagem "muito estranha" e pediu o estilo Abba Pai com outras fotos. **Conclusão: o estilo preferido da Livres é o Abba Pai**, com foto colorida quente em tela cheia, título com sans pesada + serifada itálica e cantos. Usar o estilo colagem só se ele pedir de novo. Script atual: `agenda_abba.py`.
- **Acerto:** quando o pedido de refazer é vago ("ficou estranho"), perguntar a direção com 2 ou 3 opções antes de refazer tudo. Foi assim que se chegou ao estilo Abba.
- **Acerto:** para não repetir fotos entre carrosséis, conferir quais já foram usadas (capa de dezembro, novembro etc.) e preferir as de 2048 px.
- **Erro grave (10/11/2026):** "você tá fazendo tudo igual". Eu copiava o mesmo modelo (Abba quente) em todas as peças, com duas fontes, e ignorava o briefing da igreja.
- **Regra a partir do Projeto de Identidade Visual:** azul profundo + branco + neutros (vermelho da logo só em detalhe), **uma família de fonte (Outfit)**, cor cinematográfica consistente (sombras azuladas, sem laranja forte), espaço vazio intencional e **linguagem própria por programação** dentro do mesmo sistema. Ver `sistema_visual_livres.md`. Script: `agenda_identidade.py`.
- **Acerto:** antes de criar, ler `contexto geral/` (identidade, sistema, aprendizados), porque o Matheus coloca referências novas lá.
- **Atenção:** fotos podem sumir da pasta (o Matheus apaga as que não quer). Conferir se o arquivo existe antes de usar.
- **Os carrosséis antigos NÃO devem ser migrados.** O Matheus deixou claro que isso é aprendizado para os próximos pedidos, não para refazer o que já foi feito.

## 8. Regra principal para pedidos novos: não gerar do mesmo jeito

Quando o Matheus pedir um post ou carrossel novo, **não reaproveitar o último modelo**. Cada pedido novo tem que ter uma linguagem própria, dentro do sistema da igreja.

Checklist antes de criar:
1. Ler `contexto geral/` inteiro: identidade, `sistema_visual_livres.md`, este arquivo e `layouts_usados.md`.
2. Abrir `layouts_usados.md` e escolher **uma composição que ainda não foi usada** (ou que não foi usada recentemente).
3. Manter o que é fixo do sistema: paleta azul, branco e neutros, a fonte Outfit, a cor cinematográfica das fotos e a assinatura com logo e @.
4. Variar o resto: composição, posição do título, uso da foto (tela cheia, recorte, painel, duotone, grade de fotos, só tipografia), ritmo do texto e elemento gráfico de apoio.
5. Usar fotos que ainda não apareceram em posts anteriores, sempre que der.
6. Depois de entregar, **registrar o layout novo em `layouts_usados.md`**.

## 4. Fotos

- **Erro grave:** filtro de "melhoria" (ampliação 2x, redução de ruído, nitidez). Ficou com cara de pintura, e o Matheus disse que "ficou horrível". **Não usar.** Só um ajuste leve de cor.
- **Acerto:** preferir a foto de maior resolução (2048 px), mesmo que seja de outro culto, e avisar o Matheus.
- **Fotos atuais:** ficam em `membros da livres/` (subpastas `membro`, `pastor`, `Prebistero`), com nomes `FB_IMG_*.jpg.jpeg`. A raiz dessa pasta tem posts antigos da Livres (Sala de Oração, Agenda Semanal, Feijoada 14/11, Culto Imersão, Culto domingo).

## 5. Recorte de pessoas (texto atrás da pessoa)

- **Erro:** recorte automático com "fechamento" grande. Deixava a cabeça quadrada e deformada.
- **Erro:** cabelo preto sobre fundo preto. O recorte "morde" o topo da cabeça, e a letra parece cortada do nada.
- **Acerto (script `recorte5.py`):** recorte guiado por áreas marcadas, recuperação do cabelo escuro por brilho, contorno convexo da cabeça e refinamento só na borda, com o miolo da pessoa sempre opaco.
- **Acerto para cabelo preto em fundo preto:** clarear a foto para enxergar o crânio, desenhar o topo da cabeça como uma elipse à mão, clarear levemente o cabelo e pôr uma luz quente suave no contorno.
- **Acerto:** sombra suave da pessoa projetada só sobre as letras. Dá profundidade e disfarça a borda.
- **Regra:** o braço ou a mão que atravessa o título fica atrás do texto. Só a cabeça e o corpo passam na frente.
- **Conferência:** sempre olhar a sobreposição em zoom de 2x antes de entregar. O Matheus manda print quando acha corte.

## Carrossel "É novo aqui" (11/11/2026)
- **Pedido do Matheus:** usar o modelo dele só como base de assunto, com estilo novo do Pinterest e elementos que combinam com cada texto (colagem para "ninguém caminha sozinho", ingresso para "tem lugar", linha do tempo para a história, degraus para "próximo passo").
- **Erro meu:** na primeira versão, o slide 2 tinha pegadas vermelhas e o slide 6 tinha pontos vermelhos. Os dois pareciam gotas. Usar seta ou caminho tracejado.
- **Erro de código:** a função de linha tracejada desenhava trecho por trecho, e uma curva feita de trechos curtos ficava invisível. É preciso acumular o comprimento ao longo da linha inteira.
- **Dados pessoais:** telefones de pessoas no texto não entram na arte sem confirmação de que são públicos e autorizados (política de uso seguro de IA).
- **Erro grave (11/11): a v1 ficou "feia e simples".** Um slide por vez, com um elemento só em cada um, fica com cara de modelo pronto. O Matheus espera nível de agência.
- **Acerto (v2):** carrossel **contínuo** (uma imagem só, cortada em slides), com um fio condutor que atravessa tudo (o caminho) e muitas camadas: fotos em molduras variadas, fita adesiva, rabiscos à mão, marca-texto, selo, ingresso e textura de papel. Cada slide continua no próximo, o que dá vontade de arrastar.
- **Regras do contínuo:**
  - Palavra ou rosto nunca fica cortado na divisa entre slides. Só podem atravessar elementos sem texto (canhoto do ingresso, foto de canto, faixa de cor, o caminho).
  - A numeração vai por último, por cima de tudo.
  - Conferir cada slide sozinho, e não só o panorama.
- **Fotos:** o export do Facebook da igreja (cerca de 1.000 fotos) foi filtrado automaticamente. O filtro mede tamanho, nitidez e presença de pele e descarta artes gráficas e flyers. Depois, a escolha foi pelo assunto de cada slide.

## Fotos que NÃO podem mais ser usadas (pessoas que saíram da igreja)
O Matheus avisou em 11/11/2026. Antes de usar foto de grupo, conferir esta lista.
- `1DIA8ANOSDALIVRESPrJorgeLuiz_1045799611031460/1045799064364848.jpg`: abraço entre duas irmãs no fundo xadrez da festa de 8 anos.
- `1DIAPENTECOSTES2025_1030297299248358/1030296002581821.jpg`: três adolescentes no fundo xadrez (Pentecostes 2025). O rapaz de camiseta clara saiu da igreja.
- `TABERNACULOS2026DIA1PRFabioScassiotti_1420868606857890/1420867270191357.jpg`: grupo sentado sorrindo no palco (Tabernáculos 2026, dia 1). O Matheus vetou em 11/11.
- `TABERNACULOS2026DIA1PRFabioScassiotti_1420868606857890/1420866720191412.jpg`: o mesmo grupo e o mesmo momento. Também não usar, por precaução.
- `LIVRESEMCRISTO25DEMAIO2025_1010885747856180/1010885234522898.jpg` (três irmãs ao ar livre): a **jovem de camisa verde, à direita**, não pode aparecer (vetada em 11/11). **Não usar essa foto, nem cortada:** o Matheus recusou o corte ("escolhe outra foto").
- **Foto de objeto (celular/tablet) no lugar de pessoas foi recusada.** Para "encontro" ou "com a gente", o Matheus quer **bastante gente** junta. Para achar essas fotos, contar os rostos pelas manchas de pele e escolher as que têm mais.
- **Lição:** cortar a pessoa vetada não basta; troca-se a foto inteira. Quando houver dúvida, usar foto **sem rosto identificável** (mãos, Bíblia, celular com a Bíblia, detalhes). Escolher fotos com poucas pessoas e mostrar ao Matheus a lista de fotos escolhidas **antes** de montar a peça. Assim se evita refazer a peça a cada pessoa vetada.
- **Regra:** quando o Matheus disser que alguém saiu, procurar a pessoa nas outras fotos do mesmo evento antes de reutilizar. Sempre perguntar quando não tiver certeza.

## Agenda "capa de revista" (11/11/2026)
- **Acerto:** mostrar a folha de fotos antes de montar. O Matheus aprovou 2 de 5 e mandou trocar o resto, e nada precisou ser refeito.
- **Erro que quase passou:** escrevi frases como "Um tempo de oração juntos, toda terça" e "Uma noite para mergulhar na presença de Deus". Eram slogans inventados (regra da seção 6) e saíram antes da entrega. No lugar, usar só a informação real: dia e horário.
- **Nome gigante no alto + foto:** se houver cabeças no topo da foto, descer a foto e criar uma faixa em degradê embaixo do nome. Sem recorte de pessoa.

## Critério de foto "bonita" (11/11/2026)
- **Pedido:** a pessoa que valida as fotos achou "feias" as pessoas da agenda e do carrossel. **Não classificar pessoas como bonitas ou feias.** Escolher pelo critério **fotográfico**:
  - sorriso ou expressão leve;
  - luz boa e de preferência quente ou natural no rosto;
  - foto nítida, olhos abertos, ângulo favorável.
- **Evitar:**
  - boca travada no meio do canto ou da fala, olhos espremidos, careta de emoção forte;
  - luz dura de palco (azul ou vermelha) no rosto;
  - pessoa pequena demais no quadro.
- **Fluxo que funcionou:** montar um banco numerado de fotos com a sugestão de uso embaixo (`post inst/banco_fotos_para_validar.jpg`). O validador aprovou tudo de uma vez.
- **Não repetir a mesma pessoa ou foto em dois slides do mesmo post** (os pastores apareciam no slide 2 e no 7).
- **Em post sobre comunidade ("ninguém caminha sozinho"), usar fotos com mais de uma pessoa.** O Matheus pediu para trocar as fotos individuais do slide 2.
- **Post de marco (39 mil):** o mosaico de fotos dentro do número foi reprovado ("ficou horrível"). Funcionou melhor: **uma foto forte de ambiente** (tirada do fundo da igreja, com o pregador) mais o número grande sobre um degradê. Para fotos "do fundo da igreja para a frente", procurar nos álbuns do Facebook do culto do pregador; elas costumam ser as últimas do álbum.
- **Remover pessoa de fundo (tecladista, 13/11):** quando o fundo atrás dela é uma parede escura e uniforme, preencher a área com a cor da borda vizinha (linha a linha), esfumar a borda e pôr grão. Fica natural. Manter o que está na frente (púlpito, guitarra, cabeças da plateia) fora da máscara. Não serve para fundo com textura ou objetos complexos.
- **"Faz uma frase" pode ser texto falado, não arte:** para a oferta, o Matheus queria a frase para ministrar, e eu fiz uma imagem. Quando o pedido for ambíguo, perguntar ou entregar o texto primeiro.
- **Microtexto em português claro:** o ingresso dizia "ADMITE UMA PESSOA" (tradução de "admit one", que não se usa aqui) e o Matheus achou que as pessoas não entenderiam. Agora diz "CONVITE". Evitar expressões traduzidas de modelos em inglês.
- **Arquivo aberto no Windows:** se o slide estiver aberto em outro programa, o salvamento dá "Errno 22". Gerar numa pasta temporária e copiar.

## Título atrás da cabeça com foto cortada no topo (12/11/2026)
- **Erro:** na arte 1920x1080 de "A urgência de uma reforma", a foto do Daniel já vem com o **topo da cabeça cortado pela borda**. Ao descer a foto para o título caber, o recorte mostrou uma linha reta no cabelo e uma mancha escura no "O". O Matheus achou estranho.
- **Acerto:** quando a cabeça encosta na borda de cima da foto original, dissolver o recorte nas primeiras linhas (cerca de 16% da altura da foto). As letras ficam por cima dessa faixa e não aparece corte reto.
- **Regra:** antes de usar uma foto para "título atrás da cabeça", conferir se há espaço acima da cabeça.
- **Correções do Matheus na mesma arte:**
  - A foto estava grande demais. Ele prefere **enquadramento mais aberto**, com o pregador menor e respiro em volta.
  - Tirar "MINISTRAÇÃO · HOJE".
  - Tag com **"Presb." maiúsculo e o nome completo: "Presb. Daniel Alves"**. A tag "presb. daniel" em minúsculas (do post da Ceia) não vale mais.
- **Tamanho do texto em arte 16:9 de ministração:** o Matheus pediu texto maior. A referência é a palavra gigante com cerca de 52% da largura (1000 px em 1920), o rótulo com cerca de 62 px e a tag com 38 px.
- **ERRO GRAVE (19/11, "O amor leal de Deus"): arte "cara pura de IA".** Fiz azul frio e escuro, uma fonte só (Outfit), "LEAL" com contorno e degradê, poucos elementos, seguindo só a "linguagem do Culto Imersão" da proposta de sistema. O Matheus: "tá de sacanagem, fizemos tanta arte legal e você vem com essa". **REGRA (Matheus): "nunca mais faça post igual o primeiro, sempre busque referência no Pinterest".** Todo post/arte: buscar pins no Pinterest (navegador do app; ele faz login), mostrar 2–3 direções e só então montar. Buscas que deram bons pins: "church flyer guest speaker design", "sermon series graphic design church". Escolhido: pin "culto de Jovens" (pregador recortado na frente de arco quente, palavra gigante creme atrás, serifada itálica, moldura fina arredondada com miúdos nos cantos, textura escura).
- **Círculo chapado atrás de pessoa recortada (19/11): reprovado** ("ficou cortado"). Quando o recorte termina no meio do corpo (púlpito, braço apoiado), a cor chapada atrás denuncia o corte. Usar luz difusa/brilho sem borda e deixar o corpo se dissolver no escuro.
- **Recorte duro de foto pequena com fundo de palco = "horrível" (19/11).** Sem modelo de recorte (huggingface bloqueado), foto de WhatsApp 1080 px com luzes, púlpito de acrílico e músicos atrás não dá contorno fino de cabelo. **Acerto:** não depender do contorno: máscara macia e larga (dilata ~18 px + desfoque ~22 px), fundo do palco escurecido e esquentado dentro dela, pessoa "saindo do escuro"; e não pôr palavra atrás da cabeça nesse caso. Para título atrás da cabeça, pedir foto com fundo limpo e maior resolução.
- **Foto boa > foto nova (19/11):** com a foto de WhatsApp pequena e de palco cheio, nenhuma técnica salvou o recorte; o Matheus mesmo preferiu voltar à foto de 12/11 (vertical, fundo limpo, recorte já refinado). Quando a única foto nova é ruim para recorte, **avisar logo e oferecer reusar a foto boa** em vez de insistir. Máscara reaproveitada: conferir furos (pescoço) e pedaços do fundo (telão) ampliando a arte pronta.
- **Corte em máscara por região (19/11):** ao apagar um pedaço do fundo (telão no ombro) com um polígono/linha, limitar a área também na altura; a linha que comecei alto demais cortou o cabelo em reta e o Matheus viu na hora ("o corte ficou horrível"). Depois de mexer na máscara, **ampliar cabeça e ombros da arte pronta** antes de entregar. Cabelo escuro em fundo escuro: franja macia só na cabeça (dilata + desfoca, mantém os fios, esquenta o fundo entre eles).
- **Pregador em arte: o Matheus prefere a foto inteira ao recorte (19/11).** Depois de 6 versões com recorte (todas "horríveis"), ele apontou a `reforma_1920x1080_A`: foto inteira, quente e escura, com o fundo real do palco se dissolvendo nas bordas, título ao lado. **Padrão para foto de pregador:** usar assim; recorte (título atrás da cabeça) só se ele pedir e com foto de fundo limpo.
- **Fotos do Presb. Daniel (19/11):** na pasta `membros da livres/` só existe uma dele (`presbítero/…862052`); as outras de `presbítero/` são do Presb. Ronaldo. Quadro de vídeo como foto não agradou: o Matheus preferiu mandar foto nova (`presbítero/WhatsApp Image 2026-11-19 at 18.14.31.jpeg`). Em pedido "não use a mesma foto", **pedir a foto logo de início** quando a pasta não tiver outra da pessoa.
- **Foto nova do Daniel (12/11):** vertical, com espaço acima da cabeça. Resolveu o problema do topo cortado. Para "título atrás da cabeça", **pedir ou preferir foto vertical com espaço acima da cabeça**.
- **Esfumado lateral maior que a foto apaga a pessoa:** na 1920x1080 A, um esfumado de 520 px numa foto de 683 px deixou o Daniel fantasma. Limite: no máximo cerca de 1/4 da largura da foto.
- **Recorte de cabelo cacheado em fundo escuro:** polígono por dentro do cabelo (frente certa), medido na foto clareada, mais uma faixa de dúvida de cerca de 90 px para o GrabCut decidir fio a fio e filtro guiado na borda. Desenhar o cabelo **por último**, depois do corpo, senão a barba clara vira fundo (`scripts/recorte_daniel2.py`).
- **Foto menor que o quadro:** esfumar as laterais e a base também no **recorte da pessoa**, não só na foto. Senão o corpo, que encosta na borda da foto original, mostra uma borda reta. Se não houver, aplicar essa dissolução ou escolher outra foto.

## REGRA DE HARMONIA (Matheus, 12/11/2026: "vc precisa entender isso")
Toda arte tem que ter **harmonia entre os elementos**. Antes de entregar, conferir:
1. **Bloco de texto centralizado:**
   - Rótulo, título e tag alinhados pelo **mesmo eixo central**, e não cada um encostado à esquerda numa altura qualquer.
   - Em 16:9, o bloco fica no **meio da altura** e no centro do espaço livre ao lado da pessoa.
   - Na vertical, o bloco fica centralizado na largura.
2. **Pesos equilibrados:** o texto de um lado e a pessoa do outro, com o mesmo "peso visual". Nada flutuando alto demais nem colado na borda.
3. **Margens iguais:** a mesma distância das bordas para os textos de canto, de um lado e do outro.
4. **Espaçamento proporcional:** o espaço entre rótulo, título e tag é proporcional ao tamanho das letras.
5. **Nada encostando:** o texto não encosta no rosto, na mão ou no microfone.
6. **Conferir a arte inteira reduzida**, como uma miniatura, e perguntar: "o olho percorre tudo sem tropeçar?".

## 6. Conteúdo e fidelidade

- Frases dos posts sempre tiradas da transcrição, com o minuto de origem. Só tirar repetições da fala ("ele", "nós").
- Datas e eventos da `Agenda IBMLC 2026.pdf`. Não inventar horário que não está na agenda.
- Não inventar slogan. O "o ano da glória de Deus termina aqui" foi trocado por "confira os eventos do mês".
- Nome do almoço de 14/11: "Almoço da Livres", por decisão do Matheus. A agenda dizia "para o Desconectados", e existe um post "Feijoada completa da Livres 14/11".
- Nomes: Presb. Ronaldo (pregou "Deus tem um plano de redenção") e Presb. Daniel (conduziu a Ceia). O Matheus confirmou os dois.
- **Pastor da igreja: Pr. Saulo** (confirmado pelo Matheus em 10/11). As fotos dele estão em `membros da livres/pastor/`. Ele pregou "Deus tem um plano mesmo quando você não entende".
- Não reproduzir telefone nem dados pessoais que aparecem nos posts antigos. O celular da feijoada ficou fora, até o Matheus confirmar que é um número público da igreja.
- Reaproveitar elementos dos posts antigos da igreja quando ajudar. O prato da feijoada foi recortado do post original, separando o fundo vermelho liso pela cor e tirando o selo antigo.
- Ao recortar, verificar objetos escuros atrás das mãos. Na foto do Daniel, um objeto escuro atrás da mão entrou no recorte. Nessa área, manter só o que é claro.

## 7. Como o Matheus gosta de trabalhar

- Quer qualidade de "igreja grande", mas sem sensacionalismo e sem tirar frase de contexto.
- Aprova o primeiro item (corte ou estilo) antes de gerar o resto.
- Responde rápido com print do problema. Corrigir exatamente o ponto apontado e conferir de perto.
- Toda entrega lembra a revisão humana e a autorização de uso de imagem (LGPD).
- Quando o Matheus diz "pode fazer os 5", pode gerar todos de uma vez, mas entregar o 01 assim que sair para ele ir assistindo.

## 8. Cortes: reuso do pipeline e referência IMG_4443 (13/11)

- `scripts/cortes_plano.py` e `comp_cortes_plano.py` aceitam `CORTES_JSON`, `SERIE` e `SERIE_ID` por variável de ambiente. Para nova pregação, criar só um JSON novo (ex.: `cortes_reforma.json`).
- Gerar as bases leva cerca de 4 min por corte e o render cerca de 5 min; dá para renderizar o 01 enquanto as outras bases saem.
- Referência `base/videos inst/IMG_4443.MP4` (pedida para a próxima versão): abertura de 6 a 8 s com palavras surgindo do desfoque, sans branca + palavra gigante em serifada itálica vermelha sobreposta, traço sublinhando; flash P&B creme + preto; depois legenda pequena com caixa marca-texto; zooms alternados; música instrumental baixa contínua sob a voz.
- Música: perguntar a fonte (trilha criada por nós ou música do app do Instagram) por causa de direitos autorais. Não usar faixa comercial embutida no vídeo.
- Nível da trilha de fundo: 15 dB abaixo da voz = "quase não tem música". Usar ~7 dB abaixo (voz -14/-15 LUFS, trilha ~-22 LUFS) e abaixamento leve (ratio 2.5). Medir a trilha separada com ebur128 antes de entregar.
- Capa do YouTube (2560x1440): tudo que importa dentro da área segura central 1546x423 (é o que aparece no celular). Gerar sempre as prévias por aparelho. Texto mínimo ~32 px (vira ~8 px no celular). Entregar JPG (PNG passou de 6 MB, limite do YouTube).
- **Marca/logo (14/11):** vetor chapado (anel, cruz, selo) foi "horrível". Para marcas da Livres, seguir o modelo Abba Pai: palavra empilhada em serifada de alto contraste creme + apoio pequeno espaçado, sobre foto quente e escura com grão. Pesquisar no Pinterest antes de criar (o Matheus faz login no navegador do app quando pedir).
- **Marca (14/11, v3):** o que subiu o nível foi ter um conceito próprio (cruz no lugar do "t" + linha de conexão) e entregar um **sistema** (principal, negativo, selo de perfil, monograma, paleta, aplicação em foto) num painel, como as marcas do Pinterest. Fraunces itálica Black macia + Archivo extra-larga espaçada é uma boa dupla para jovens. A cruz no meio da palavra precisa ter braço bem visível (≈3x a haste) para ler como cruz.
- **Processo (14/11):** depois de 3 tentativas reprovadas da marca da Rede Jovem, o que destravou foi mostrar prints reais do Pinterest e perguntar o estilo com 4 opções concretas. Resposta: adesivo/streetwear. Em pedido de marca ou peça nova sem direção clara, fazer isso ANTES de desenhar.
- **Técnica:** letras grossas deformadas para preencher uma forma (envelope em numpy) + borda branca de adesivo recortado + etiqueta em itálico atravessada = estilo streetwear que agradou. Ver `scripts/rede_jovem_adesivo.py`.
- **Trilha de fundo (15/11):** nos vídeos prontos do Matheus (IMG_4513–4515) a trilha ficou no MESMO volume da voz, porque o áudio deles vem ~-24 LUFS e eu calibrei o volume pela voz já normalizada. Regra: normalizar a voz (-16 LUFS) ANTES de misturar e medir voz e trilha separadas; trilha ~13 dB abaixo da voz (7 dB e 10 dB ainda ficaram altos para o Matheus; 13 dB pedido em 15/11).
- **Rede Jovem (15/11):** o Matheus prefere o adesivo redondo AMARELO (fundo amarelo, letras azul-marinho, ONE vermelho, REDE JOVEM na mesma letra). O amarelo é cor própria da Rede Jovem.
- **Convidado Otho (15/11):** (1) ao marcar "fundo" no vão entre braço e corpo, conferir no zoom com régua se o polígono não entra no braço — cortei o antebraço e o Matheus viu na hora. (2) Quando a foto do convidado vem com uma cor própria (ex.: azul-ciano), manter a cor original; o tom quente da arte do Daniel não é regra para todas.
- **Vídeos da academia SMV (16/11):** o Matheus preferiu manter a proporção original do vídeo (4:3) em vez de recortar para 9:16. Perguntar o formato, mas oferecer "manter o original" como opção forte quando o vídeo já vem editado.
- **Tipografia em vídeo:** usar `text-wrap: balance` nas frases para não sobrar palavra sozinha na linha de baixo.
- **Prazo (17/11):** ao dar estimativa de render, incluir a conferência e uma possível correção (o Matheus cobrou quando 12 min viraram 25 por causa de um re-render). Avisar na hora quando o prazo esticar.
- **Pregação + louvor de fundo:** cenas da banda sempre do mesmo instante da música de fundo (boca sincronizada). Títulos grandes nunca sobre o rosto: conferir o plano de frente (pregador olhando para baixo).
- **Bia, vídeo 2 (23/11):** o piso de ruído do celular muda de gravação para gravação; `silencedetect -40 dB` não achou pausas (no bia01 achou). Usar limiar adaptativo (10º percentil da energia + 8 dB). Retomada escondida pela transcrição colada (pulou de 0:57 para 1:25) achada pela correlação do espectro (`repeticao_fala.py`): deslocamento constante entre vários pontos = mesma fala regravada.
- **Bia 2, montagem (23/11):** `bia_base.py` regrava o JSON do corte no fim com a cópia que leu no começo — mudança no JSON feita enquanto a base roda **se perde** (reaplicar depois). Karaokê com broche no peito: legenda de **uma linha** (≤ ~26 letras) a ~1330 px; duas linhas caem no broche quando o zoom 1,12 entra. `comp_bia.py` agora lê eventos, gancho só texto e karaokê do JSON (sem as chaves, faz igual ao bia01).
- **REGRA (17/11, Matheus): não repetir o estilo de edição.** "Vai ficar repetido, temos sempre que trocar o estilo e o jeito da edição." Vale para vídeo o mesmo que vale para post: antes de editar, abrir `estilos_video_usados.md`, escolher legenda + jeito de editar que **não** foram usados recentemente e, depois de entregar, registrar lá. Fixo é só a identidade (Outfit, azul/branco, vermelho de detalhe, logo e cartão final); o resto varia. Cortes da **mesma série** (ex.: cortes 1–3 de uma pregação) podem dividir o estilo; série nova = estilo novo.
- **Corte 1 do Otho reprovado (17/11, "ficou horrível"):**
  - **Abertura:** a linha em itálico vermelho ("alguma coisa?") tinha 210 px fixos e vazava pelas duas bordas. Agora o `comp_cortes_4443.py` calcula o tamanho pela quantidade de letras (linha ≤ ~900 px). **Conferir o quadro da abertura completa antes de renderizar.**
  - **Cenas do louvor:** close da cantora com a testa cortada e o microfone na boca, close do braço do baixo e plano de cabeça baixa = "horrível". **O que usar:** congregação adorando — braço erguido, mão no peito, mãos levantadas, rosto visível. Evitar close de instrumento e cantor com a boca no microfone.
  - **Música:** o Matheus escolheu uma faixa de estúdio (Fhop, "Cristo + Tudo É Teu") no lugar do louvor ao vivo do culto. Com música externa, **nada de boca cantando nas cenas** (não sincroniza). Encaixe: a entrada da banda cheia da música casa com o início da declaração (o clímax da fala).
  - **Enquadramento de b-roll:** o centro (cx) tirado da folha de amostras pode errar (a pessoa se mexe). Conferir os quadros do próprio trecho extraído, com régua, antes de gerar a base.
  - **Erro meu:** troquei um número do JSON com `sed`, mas o JSON guarda um número por linha e nada mudou. Isso custou uma base inteira (~9 min). **Mudar JSON sempre pelo Python** e imprimir o valor depois.
  - **Corte só do louvor (ministra falando sobre a música, 17/11):** juntar vários trechos com `scripts/emendar_trechos.py` (imagem em corte seco, áudio com cruzamento de 0,3 s, qsin), para a música ao vivo não pular na emenda. O nível do canal central NÃO separa voz de música ao vivo; as bordas de cada trecho saíram do **espectrograma em numpy** (a fala aparece como harmônicos curvos; a música, como linhas retas). Sem trilha: o áudio é o do próprio louvor (`SO_VIVO`).
  - **O feed do culto tem trechos fora de foco** (câmera ajustando, ex.: 23:42–23:44). Conferir os quadros do material emendado a cada 0,6 s antes de gerar a base e cobrir esses pedaços com cena da igreja.
  - **Conferir os snapshots ANTES de mandar renderizar** (não encadear o render direto): neste corte saíram 3 erros que só apareceram no snapshot (foco, rosto cortado no plano aberto, rótulo no meio da tela). Rótulo no alto: `.ref` com `align-items: flex-start`, senão o flex centraliza na vertical.
  - **Seguir a cabeça pela cor de pele falha com luz azul de palco e pele escura** (cortes 2 e 3 do Otho: pegou a ministra ao lado e as pernas do guitarrista). Acerto: folha de quadros a cada 2 s com régua (1/8 da largura) e o centro da cabeça marcado à mão em `"cx_mao"`. O script interpola entre os pontos sem atravessar troca de câmera.
    - Medir em quadros grandes (384 px de largura, régua a cada 5%, imagem clareada); a leitura em miniatura de 224 px errou até 0,15.
    - Marcar os pontos 0,3 s **depois** do segundo redondo: troca de câmera bem no segundo redondo deixa o ponto no plano errado e o rosto sai cortado.
    - Material escuro (pregador andando fora da luz): no estilo documentário, `gamma=1.3` na cor.
    - **Pregador que anda pelo palco + câmera na mão:** o recorte 9:16 (32% da largura) não perdoa; ponto a cada 2 s chega atrasado. Acerto: **janela 4:5 entre faixas pretas** (45% da largura, menos ampliação) e pontos a cada 1 s nos trechos em que ele anda.
  - Planos abertos e close de instrumento no feed do culto: trocar por cena da congregação (braços abertos, mão no peito, silhuetas de mãos levantadas). Closes dela ficam com a boca sincronizada.
  - Script: `corte_culto_louvor.py` agora aceita `"musica"` (arquivo + início) e `"broll"` (cenas sem sincronia: início, fim, tempo no culto, cx). Nome de arquivo com acento: ler a saída do ffmpeg com `encoding="utf-8", errors="replace"`.


## Animação 2D da SMV (institucional, 26/11/2026)
- **Computador novo (26/11):** não tinha FFmpeg nem Python 3.12 (só o 3.15). O FFmpeg 9.1 foi instalado com `winget install --id Gyan.FFmpeg`. No Git Bash ele não entra no PATH sozinho: usar `.../WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin`. Sem Python 3.12, o gerador foi escrito em **Node** (`scripts/smv_institucional.js`).
- **Ver vídeo local no navegador do app:** página local fora do projeto abre só como imagem estática. Servir a pasta com um servidor Node em 127.0.0.1 (com suporte a Range) e montar a folha de quadros com `<video>` + `<canvas>`.
- **Atributo com hífen no GSAP** (`stroke-dashoffset`): a chave precisa de aspas em `attr:{"stroke-dashoffset":...}`, senão o script inteiro quebra e o lint acusa `invalid_inline_script_syntax`.
- **Animar partes de personagem SVG:** usar `attr:{transform:"rotate(x)"}` em grupos desenhados com o pivô na origem (ombro, quadril). Evita os problemas de `transformOrigin` do GSAP em SVG aninhado.
- **Elemento que entra com opacidade 0** precisa começar escondido (`tl.set(sel,{opacity:0},0)`). Com `immediateRender:false`, ele aparece desde o início do plano (títulos e palavras surgiram antes da hora).
- **Texto em degradê** (`background-clip:text`) **some quando as letras têm transform** (animação letra a letra): só a primeira letra aparecia. Acerto: cor sólida por letra, seguindo o degradê.
- **Logo com `mix-blend-mode: screen`** ganha **caixa preta** quando um elemento pai é animado (transform/opacidade isolam a mistura). Acerto: PNG transparente gerado com FFmpeg (`geq`: alfa = maior canal RGB e cor dividida pelo alfa). Arquivos em `motion/smv_institucional/assets/*.png`.
- **Legenda embaixo esconde o que está nos pés da cena:** manter mascote e personagens pequenos acima de y ≈ 1560 (a legenda começa em 1600).
- **"Tá muito simples" (Matheus, 26/11, sobre a v1 da SMV):** animação 2D precisa de vida em tudo, não só no que a cena pede. O que resolveu na v2: articulação (cotovelo/joelho), movimento "parado" automático em todo personagem (respirar, balançar a cabeça, piscar), estica-e-amassa no mascote, paralaxe em 3 camadas com desfoque, transições desenhadas (nunca só fade) e impactos (flash + tremida) nos momentos fortes.
- **Vida parada sem conflito:** cada movimento automático vai num grupo SVG próprio (`.breath`, `.hsw`, `.thov`), separado dos grupos que as cenas animam (`.bob`, `.head`, `.pos`). O gerador registra os seletores usados pelas cenas e não põe o automático onde já existe animação.
- **Zoom de câmera corta texto na borda:** com `.cam` indo até 1.12, deixar títulos a pelo menos ~140 px da borda.
- **SMV pediu 1920x1080 (26/11)** para o institucional. Perguntar o formato logo no início dos próximos vídeos da SMV.
- **Mascote "meio torto" (Matheus, 26/11):** detalhes só de um lado (faixa azul na diagonal cruzando o olho, braços de cores diferentes, pupilas deslocadas, degradê diagonal) fazem o personagem parecer inclinado. Acerto: mascote **simétrico**, com degradê vertical, olhos e pupilas centrados, faixa interna igual dos dois lados, braços iguais e pernas presas ao corpo. Personagem de marca: simetria primeiro, a assimetria só na pose.
- **Efeitos sonoros sincronizados (26/11):** quem gera a animação já sabe o tempo de cada evento. As funções de efeito visual (flash, pulo, explosão, título, transição) anotam a deixa de som junto, e um segundo script mistura com `adelay` + `amix` (normalize=0) e junta ao MP4 com `-c:v copy`. Sem render novo.
- **FFmpeg `aevalsrc`:** a expressão tem vírgulas e precisa ir entre aspas simples (`aevalsrc=exprs='...':s=48000:d=1`), senão dá "No option name". Mix com 185 entradas: `asplit` por som e o grafo num arquivo (`-/filter_complex arquivo`).
- **Pico:** `alimiter` limita o pico da amostra, mas o pico real (ebur128) passou de 0 dB. Com limit=0.79, ficou em -2 dBFS.
- **Porta (Matheus, 26/11: "só o barulho da porta que não ficou legal"):** rangido sintetizado soa artificial. Trocado por clique duplo da trava + ar entrando (ruído grave que cresce e some em 3 s) + zumbido quente baixo, com um brilho suave quando a luz entra. Som sintetizado funciona melhor quando sugere a ação do que quando tenta imitar um som real.
- **"Preciso de sons mais detalhados" (Matheus, 26/11):** só efeitos de transição e impacto não bastam. O que a cena mostra precisa ter som: passos em toda caminhada (gerados pela própria função `walk`, com piso por cena), respiração quando a fala diz "respira" (e a animação presa à mesma palavra), ambiente de sala para nunca ficar em silêncio absoluto e detalhes como bipe de esteira, neon, grilos, carros, passarinhos e objetos batendo.
- **Versão vertical de uma animação horizontal (26/11):** em vez de redesenhar as cenas, colocar o "mundo" 1920x1080 dentro da tela 1080x1920 com um enquadramento por plano (centro + zoom), estender os fundos para cima e para baixo (cuidado: com zoom abaixo de 0,9, a área visível passa de 2 mil px de altura e aparece faixa preta) e reposicionar só o que sai do quadro. A primeira conferência pegou faixa preta no rodapé, mascote cortado e etiqueta saindo pela borda por causa do movimento de câmera.
- **Personagem "escondido" fora da tela antes de entrar (26/11):** o mascote esperava 700 px abaixo da posição final, mas dentro de um grupo com escala 0,5. Na prática ficava só 350 px abaixo e aparecia no rodapé (no horizontal embaixo do balcão e, no vertical, ainda mais visível). Esconder sempre com folga considerando a escala do grupo e a área extra do vertical, e conferir quadros **antes** da entrada, não só depois.
