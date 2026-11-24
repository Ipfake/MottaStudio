# Propósito: composição HyperFrames do vídeo de feed "Ceia do Senhor" (1280x720 ou 1080x1920): tipografia cinética gigante nas
# frases-chave (como nas referências do Instagram), legenda pequena no resto da fala, título na abertura
# e encerramento com a logo. Texto sempre da transcrição; tempos estimados dentro de cada linha.
# Uso: python comp_ceia.py <pasta_projeto> [v]
import html
import os
import sys

PROJ = sys.argv[1]
VERTICAL = len(sys.argv) > 2 and sys.argv[2] == "v"
W, H, DUR = (1080, 1920, 66.5) if VERTICAL else (1280, 720, 66.5)

# Tempos ancorados no início real de cada frase (pausas medidas com silencedetect na voz; no pão e no
# cálice, com música ao vivo por baixo, a voz foi isolada pelo canal central antes de medir).
# texto gigante: (início, fim, linhas, índice da linha em vermelho ou None)
GRANDE = [
    (0.25, 3.15, ["A CEIA", "DO SENHOR"], 1),
    (5.0, 7.2, ["UM LEMBRETE", "CONSTANTE"], None),
    (7.3, 9.4, ["DO CUSTO DA", "NOSSA REDENÇÃO."], 1),
    (14.7, 16.0, ["FOI MOÍDO"], 0),
    (16.0, 17.9, ["PARA NOS DAR", "REDENÇÃO."], 1),
    (27.25, 29.2, ["ISTO É", "O MEU CORPO"], 1),
    (31.45, 32.85, ["FAÇAM ISSO"], None),
    (32.85, 34.55, ["EM MEMÓRIA", "DE MIM."], 1),
    (41.6, 43.25, ["ESSE CÁLICE É", "A NOVA ALIANÇA"], 1),
    (43.25, 44.85, ["NO MEU SANGUE"], 0),
    # final (v2): fala medida no espectrograma; cada frase dura ~0,9 s com pausas da igreja entre elas
    (51.78, 53.9, ["JESUS ME", "SUBSTITUIU."], 1),   # 51,8–52,7
    (54.15, 55.6, ["ME SUBSTITUIU"], None),          # 54,2–55,0
    (56.2, 57.6, ["E EU VIVO"], 0),                  # 56,2–57,0
    (57.6, 60.2, ["PRA GLÓRIA", "DELE."], 1),        # 57,6–58,6, depois a igreja vibra
]
# legenda pequena: (início, fim, texto)
PEQ = [
    (9.55, 12.4, "Um ato que demonstra amor e entrega,"),
    (12.55, 14.65, "que enfatiza que o corpo de Jesus"),
    (19.97, 23.75, "Tomando o pão, o nosso Senhor Jesus,"),
    (23.89, 26.3, "ele deu graças, partiu, deu aos discípulos, dizendo:"),
    (29.25, 31.4, "dado em favor de vocês."),
    (34.71, 36.9, "Semelhantemente, depois da ceia,"),
    (37.25, 41.0, "Jesus tomou o cálice e disse:"),
    (44.9, 47.9, "derramado em favor de vocês."),
    (49.05, 51.7, "Ele foi aquele que me substituiu."),
]
# referência bíblica no alto durante o pão e o cálice (variação nova em relação ao v2)
REF = [(19.9, 34.5, "LUCAS 22.19"), (34.6, 47.9, "LUCAS 22.20")]
FIM = (61.0, DUR)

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
for i, (a, b, txt) in enumerate(REF):
    clips.append(f'<div id="r{i}" class="clip ref"><p><i></i>{html.escape(txt)}</p></div>'.replace('class="clip ref"', f'class="clip ref" data-start="{a}" data-duration="{b - a:.2f}"'))
    anims.append(f'tl.fromTo("#r{i} p", {{opacity: 0, x: -14}}, {{opacity: 1, x: 0, duration: 0.4, ease: "power2.out"}}, {a + 0.1:.2f});')
    anims.append(f'tl.to("#r{i} p", {{opacity: 0, duration: 0.25}}, {b - 0.26:.2f});')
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
T_REF = 26 if VERTICAL else 20
REF_JUST = "center" if VERTICAL else "flex-start"
REF_PAD = "300px 0 0 0" if VERTICAL else "40px 0 0 48px"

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
      .ref {{ display: flex; align-items: flex-start; justify-content: {REF_JUST}; padding: {REF_PAD}; z-index: 5; }}
      .ref p {{ display: flex; align-items: center; gap: 12px; font-family: "Outfit"; font-weight: 600; font-size: {T_REF}px; letter-spacing: .3em; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,.7); }}
      .ref i {{ display: block; width: 28px; height: 3px; background: #E01B1B; }}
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
