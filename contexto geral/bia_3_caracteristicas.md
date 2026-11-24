# Vídeo Dra. Bia: "3 características que dificultam a aproximação de um abusador" (cliente à parte)

Pedido de 19/11/2026: editar o vídeo da Dra. Beatriz Rodegheri ("Dra. Bia"), pediatra, "com imagens e tudo", **igual ao modelo** `BIA/modelo/VIDEO 23.mp4`. Um vídeo só (não vários cortes). Perfil novo: `contexto geral/perfis/bia/perfil.md`.

> **Revisão humana obrigatória antes de postar.** Assistir com som e fone, conferir o texto da legenda (tema de saúde infantil) e a autorização de uso de imagem (LGPD). As imagens de apoio são do Pexels (licença livre); nenhuma criança do vídeo é real paciente ou conhecida.

## Arquivos
- **Entrega atual (v3):** `BIA/cortes/bia01_3_caracteristicas_v3.mp4` (1080x1920, 9:16, 30 fps, H.264 + AAC 48 kHz), 2:49,1, -14,0 LUFS, pico -1,0 dBFS, 301 MB. Entregue em 19/11; render 22 min na pasta limpa `motion/bia/bia01_v3/` (saída em `motion/bia/bia01_renders/`).
- v2 (substituída): `BIA/cortes/bia01_3_caracteristicas_v2.mp4` — legenda pequena perto do queixo, imagens de banco.
- v1 (substituída): `BIA/cortes/bia01_3_caracteristicas.mp4`, 2:52,6 — frase da 3ª característica repetida e corte seco em 0:04.
- Bruto: `BIA/20261116_181904.mp4` (3:15, gravado em pé no celular, sem música).
- Estado do vídeo: `BIA/_CLAUDE/projeto.json`; corte: `BIA/_CLAUDE/bia01.json` (trechos, legendas, estilo, b-roll).
- Composição HyperFrames: `motion/bia/bia01/` (`index.html`, base em `midia/base_v2.mp4`, imagens em `imagens/`).
- Imagens de apoio baixadas: `BIA/imagens_pexels/` (ids Pexels 8524155, 12760968, 6275144, 8343645, 7691961, 8798799, 32817042).

## Trechos (tempo no bruto)
| Trecho | Bruto | O que tem |
|---|---|---|
| 1 | 0:00,6 – 1:42,2 | gancho, apresentação, 1ª e 2ª características, início da 3ª |
| 2 | 1:51,6 – 2:25,2 | "Parece simples…" (2ª tomada) até "…com medo." (v1 começava em 1:48,1 e repetia "A terceira característica…") |
| 3 | 2:39,0 – 3:12,9 | "quanto mais ela conhece…" (2ª tomada) até o fim |

Ficou de fora: a 1ª tomada de "Parece simples," com hesitações, a repetição de "A terceira característica é reconhecer os limites do próprio corpo" no começo da 2ª tomada (1:47,8–1:51,4), a 1ª tomada de "quanto mais… seja percebida" com a mão no rosto e a respiração funda, e o ar no começo e no fim. Duração emendada: 2:49,1.

## Como foi feito
- **Emendas (aprovadas em prévia):** fusão de 0,25 s no mesmo enquadramento, som da 1ª parte some no silêncio (`acrossfade` qsin/nofade) e pausa congelada de 0,45 s no fim do trecho 1. Corte seco e corte com zoom foram reprovados.
- **Imagem:** recorte 760x1351 no rosto (close do modelo), zoom alternado 1,0/1,12 a cada 4–9 s nas pausas, cor escura dessaturada com sombras frias. Script: `scripts/bia_base.py`.
- **Áudio:** voz normalizada; trilha própria (`scripts/trilha_pad.py`) ~13–14 dB abaixo da voz, com abaixamento leve (sidechain 2,5:1), entrada de 1,5 s e saída de 2,5 s; mix final em -14 LUFS.
- **Texto e motion** (`scripts/comp_bia.py`, estilo "B caixa coral"):
  - gancho em tela dividida (imagem de banco em cima, ela embaixo) com caixa coral/creme "UM ABUSADOR FOGE DE CRIANÇAS / COM ESSAS 3 CARACTERÍSTICAS";
  - frase-chave "3 CARACTERÍSTICAS" em Outfit fina branca;
  - nome "eu sou a / Dra. Beatriz / PEDIATRA E NEURODESENVOLVIMENTO INFANTIL" em 0:13 e 2:34;
  - 3 caixas coral/creme (Archivo 900 a 62%) para cada característica;
  - legenda creme-amarela minúscula (Outfit 600, 2–4 palavras), "pedófilo" trocado por "abusador" na tela;
  - 6 imagens de apoio (4 em tela cheia, 2 em janela arredondada); sem cartão final, como o modelo.

## Erros corrigidos no caminho
- Respiração funda contada como fala pelo `silencedetect`: separada pelo tom (`scripts/voz_respiracao.py`).
- Frase dita duas vezes escondida pela transcrição colada: conferida pelo ritmo das sílabas e pelos quadros da boca.
- `trilha_pad.py` travava em vídeo longo (cada acorde calculava o vídeo inteiro): agora só no trecho em que soa.
- Caixa do gancho e da 3ª característica vazavam a borda (snapshot v1): tamanho pela quantidade de letras (snapshot v2).
- `<video>` dentro de `<div>` com tempo congelava no HyperFrames: vídeo direto no palco.

## Revisão do Matheus na v1 (19/11) → v2
- **"No 01:39 e 01:42 repetiu a mesma frase":** a retomada voltou uma frase inteira; confirmado por correlação do espectro (mesma fala com 9,4 s de diferença, `scripts/repeticao_fala.py`). Trecho 2 passou a começar no "Parece simples" da 2ª tomada; as linhas seguintes foram reposicionadas por contagem de sílabas (`scripts/silabas.py`).
- **"No 00:05 deu um corte seco":** eram dois saltos em 0,3 s (troca da tela dividida para a cheia + zoom). Agora a saída do gancho é um movimento só de 0,45 s (com `transform`, não `top/height`, que engasga no render) e o 1º zoom só entra em 0:16 (`estilo.zoom_inicio_min`).

## Revisão do Matheus na v2 (19/11) → v3
- **"Legendas mais dinâmicas iguais aos cortes da Livres":** marca-texto nas cores da Bia: blocos de 1–3 palavras em caixa creme com texto coral (Outfit 700 50 px) que entram com pulo de escala; palavra-chave sozinha, maior, em caixa coral com texto creme e leve giro (`estilo.legenda.palavras_chave`, no máximo uma a cada 2,5 s): abusador, medo, culpa, presentes, segredos, ajuda, privacidade, direitos, proteger.
- **"A legenda desça um pouco, tá perto do queixo":** de 60% para 73% (1410 px). Queixo em 52–58%; broches entre 69% e 87% conforme ela se mexe, então em alguns momentos a caixa passa sobre um broche. Caixas das características, nome e frase-chave ficaram em 1150 px.
- **"Tirar os B-rolls dos bancos de dados e deixar espaço":** sem imagens do Pexels; nos trechos fica só ela. Espaços para o Matheus encaixar no editor:

| Espaço | Tempo | Duração | Tipo sugerido | Fala |
|---|---|---|---|---|
| Gancho | 0:00,0–0:04,3 | 4,3 s | área 1080x850 no topo (sobe 960 px de 4,26 a 4,71) | "Um pedófilo foge…" |
| 1 | 1:00,2–1:03,6 | 3,4 s | tela cheia | "pode contar o que aconteceu" |
| 2 | 1:15,2–1:18,4 | 3,2 s | janela | "presentes, elogios" |
| 3 | 1:32,7–1:36,1 | 3,4 s | tela cheia | "escute seu filho" |
| 4 | 1:59,1–2:02,3 | 3,2 s | janela | "pedir privacidade" |
| 5 | 2:14,9–2:18,9 | 4,0 s | tela cheia | "quanto mais ela conhece" |
| 6 | 2:27,3–2:30,9 | 3,6 s | tela cheia | "Proteger nossos filhos" |

B-roll em tela cheia por cima cobre a legenda desses trechos; se precisar, gerar só a legenda deles em `.mov` com transparência (`--format mov`, ProRes 4444).

## Conferir antes de postar
- Termos da fala (ficaram como ela disse): "a confiança **de** criança" (1:13) e "afastá-**los** … protegê-**lo**" (1:18).
- Emendas em 1:41,8 e 2:15,2 (fone): na fusão o rosto se mexe e aparece um leve rosto duplo por 0,25 s.
- Música x voz no fone.
- Nome na tela: só "Dra. Beatriz" (sobrenome Rodegheri não aparece na tela, só na fala).
