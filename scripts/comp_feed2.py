# Propósito: composição HyperFrames do vídeo de feed v2 (1280x720): tipografia cinética gigante nas
# frases-chave (como nas referências do Instagram), legenda pequena no resto da fala, título na abertura
# e encerramento com a logo. Texto sempre da transcrição; tempos estimados dentro de cada linha.
# Uso: python comp_feed2.py <pasta_projeto>
import html
import os
import sys

PROJ = sys.argv[1]
VERTICAL = len(sys.argv) > 2 and sys.argv[2] == "v"
W, H, DUR = (1080, 1920, 63.0) if VERTICAL else (1280, 720, 63.0)

# Tempos ancorados no início real de cada frase, medido nas pausas da voz (silencedetect), e não
# no tempo da linha da transcrição do YouTube, que vinha ~1–2 s atrasado.
# texto gigante: (início, fim, linhas, índice da linha em vermelho ou None)
GRANDE = [
    (0.25, 3.15, ["DEUS TEM UM PLANO", "DE REDENÇÃO"], 1),
    (11.2, 13.3, ["NÃO É POLÍTICO."], None),
    (17.1, 19.2, ["NÃO É ECONÔMICO,"], None),
    (19.2, 21.3, ["NÃO É TECNOLÓGICO."], None),
    (24.6, 27.6, ["É ESPIRITUAL."], 0),
    # fala B: "A cruz..." vai de 32,0 a 38,1 (dita devagar, com pausas); "O calvário" começa em 38,9;
    # "mas foi a manifestação" em 48,3; "do seu propósito" em 50,5; "de salvação" em 52,2
    (32.0, 33.6, ["A CRUZ"], 0),
    (38.85, 40.1, ["O CALVÁRIO"], None),
    (50.45, 52.15, ["DO SEU PROPÓSITO"], None),
    (52.15, 55.0, ["DE SALVAÇÃO."], 0),
]
# legenda pequena: (início, fim, texto)
PEQ = [
    (6.15, 8.0, "Então, todos hão de concordar comigo"),
    (8.85, 11.2, "que o maior problema da humanidade hoje"),
    (14.85, 17.1, "O maior problema da humanidade hoje"),
    (21.75, 24.6, "O maior problema da humanidade hoje"),
    (33.6, 38.2, "estava no centro do plano eterno de Deus."),
    (40.15, 42.4, "não foi uma tentativa de Deus"),
    (42.4, 46.3, "resolver um problema inesperado,"),
    (48.3, 50.45, "mas foi a manifestação"),
]
FIM = (57.4, DUR)

clips, anims = [], []
for i, (a, b, linhas, verm) in enumerate(GRANDE):
    spans = "".join(f'<span class="{ "verm" if j == verm else "" }">{html.escape(l)}</span>' for j, l in enumerate(linhas))
    clips.append(f'<div id="g{i}" class="clip grande" data-start="{a}" data-duration="{b - a:.2f}"><div class="veu"></div><h1>{spans}</h1></div>')
    anims.append(f'tl.fromTo("#g{i} .veu", {{opacity: 0}}, {{opacity: 1, duration: 0.2}}, {a:.2f});')
    for j in range(len(linhas)):
        anims.append(f'tl.fromTo("#g{i} h1 span:nth-child({j + 1})", {{opacity: 0, scale: 1.18, y: 14}}, '
                     f'{{opacity: 1, scale: 1, y: 0, duration: 0.26, ease: "power3.out"}}, {a + 0.12 * j:.2f});')
    anims.append(f'tl.to("#g{i}", {{opacity: 0, duration: 0.14}}, {b - 0.15:.2f});')
for i, (a, b, txt) in enumerate(PEQ):
    clips.append(f'<div id="s{i}" class="clip peq" data-start="{a}" data-duration="{b - a:.2f}"><p>{html.escape(txt)}</p></div>')
    anims.append(f'tl.fromTo("#s{i} p", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.22, ease: "power2.out"}}, {a:.2f});')
    anims.append(f'tl.to("#s{i} p", {{opacity: 0, duration: 0.15}}, {b - 0.16:.2f});')
a, b = FIM
clips.append(f'''<div id="fim" class="clip" data-start="{a}" data-duration="{b - a:.2f}">
  <img class="logo" src="assets/logo.png" alt="">
  <p class="igreja">IGREJA LIVRES EM CRISTO</p>
  <p class="insta">@igrejalivres_em_cristo</p>
</div>''')
anims += [
    f'tl.fromTo("#fim", {{opacity: 0}}, {{opacity: 1, duration: 1.0, ease: "power2.out"}}, {a:.2f});',
    f'tl.fromTo("#fim .logo", {{opacity: 0, scale: 0.88}}, {{opacity: 1, scale: 1, duration: 1.1, ease: "power3.out"}}, {a + 0.3:.2f});',
    f'tl.fromTo("#fim .igreja", {{opacity: 0, y: 12}}, {{opacity: 1, y: 0, duration: 0.7}}, {a + 0.9:.2f});',
    f'tl.fromTo("#fim .insta", {{opacity: 0}}, {{opacity: 1, duration: 0.7}}, {a + 1.3:.2f});',
]

# medidas por formato: vertical tem texto maior e legenda acima da faixa da interface do Reels
T_GRANDE = 150 if VERTICAL else 128
T_PEQ = 40 if VERTICAL else 30
BAIXO_PEQ = 330 if VERTICAL else 54
LOGO = 230 if VERTICAL else 190
LARG_TXT = "980px" if VERTICAL else "auto"

doc = f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Archivo"; src: url("assets/Archivo-VF.ttf") format("truetype"); font-weight: 100 900; font-stretch: 62% 125%; }}
      @font-face {{ font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; color: #fff; }}
      .clip {{ position: absolute; inset: 0; }}
      #base {{ width: 100%; height: 100%; object-fit: cover; }}
      .grande {{ display: flex; align-items: center; justify-content: center; }}
      .grande .veu {{ position: absolute; inset: 0; background: radial-gradient(ellipse at center, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 60%, rgba(0,0,0,0) 100%); }}
      .grande h1 {{ position: relative; text-align: center; font-family: "Archivo"; font-weight: 900; font-stretch: 62%;
                   font-variation-settings: "wdth" 62, "wght" 900; font-size: {T_GRANDE}px; line-height: 0.92; max-width: {LARG_TXT}; letter-spacing: 0.005em;
                   text-shadow: 0 4px 30px rgba(0,0,0,.45); }}
      .grande h1 span {{ display: block; }}
      .grande .verm {{ color: #E01B1B; }}
      .peq {{ display: flex; align-items: flex-end; justify-content: center; padding-bottom: {BAIXO_PEQ}px; }}
      .peq p {{ max-width: 960px; text-align: center; font-family: "Outfit"; font-weight: 500; font-size: {T_PEQ}px; text-shadow: 0 2px 10px rgba(0,0,0,.8), 0 0 2px rgba(0,0,0,.9); }}
      #fim {{ background: rgba(4,8,16,.86); display: flex; flex-direction: column; align-items: center; justify-content: center; }}
      #fim .logo {{ width: {LOGO}px; height: {LOGO}px; margin-bottom: 28px; }}
      #fim .igreja {{ font-family: "Outfit"; font-weight: 700; font-size: 26px; letter-spacing: .32em; }}
      #fim .insta {{ font-family: "Outfit"; font-weight: 400; font-size: 24px; color: #b8c6dc; margin-top: 12px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}" data-fps="30">
      <video id="base" class="clip" src="midia/base.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true"></video>
      {chr(10).join("      " + c for c in clips)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in anims)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(doc)
print("ok", len(clips), "clips")
