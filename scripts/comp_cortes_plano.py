# Propósito: composição HyperFrames de cada Reels da ministração "Deus tem um plano" no estilo das
# referências novas: legenda de 1 a 3 palavras no meio da tela, palavra-chave em serifada itálica maior,
# gancho (título) nos primeiros segundos e cartão final claro (perfil da igreja + "Seguir").
# Uso: python comp_cortes_plano.py <pasta_cortes_plano> <raiz_projeto> [ids...]
import html
import json
import os
import re
import shutil
import sys

from PIL import Image

BASE, RAIZ = sys.argv[1], sys.argv[2]
SO = set(sys.argv[3:])
AQUI = os.path.dirname(os.path.abspath(__file__))
# CORTES_JSON e SERIE permitem reusar em outra ministração; padrão = "Deus tem um plano"
CORTES = json.load(open(os.path.join(AQUI, os.environ.get("CORTES_JSON", "cortes_plano.json")), encoding="utf-8"))
SERIE = os.environ.get("SERIE", "Deus tem um plano")
SUF = os.environ.get("SERIE_ID", "plano")
W, H = 1080, 1920
MOTION = os.path.join(RAIZ, "motion")


def limpa(w):
    return re.sub(r"[\"“”]", "", w)


def chave(w):
    return re.sub(r"[^\wÀ-ÿ]", "", w.lower())


def blocos(palavras, destaques, fala):
    dest = {chave(d) for d in destaques}
    out, cur, ult_dest = [], [], -9.0

    def fecha(emph=False):
        nonlocal cur
        if cur:
            out.append({"ws": cur, "emph": emph}); cur = []

    for w, t in palavras:
        w = limpa(w)
        if chave(w) in dest and t - ult_dest > 2.5:
            fecha(); cur = [(w, t)]; fecha(True); ult_dest = t
            continue
        cur.append((w, t))
        if len(cur) >= 3 or sum(len(x) for x, _ in cur) > 15 or re.search(r"[,.?!:]$", w):
            fecha()
    fecha()
    for k, b in enumerate(out):
        ini = b["ws"][0][1] - 0.06
        ultimo = b["ws"][-1][1]
        prox = out[k + 1]["ws"][0][1] - 0.06 if k + 1 < len(out) else fala
        b["ini"] = max(0.0, ini)
        b["fim"] = min(prox, ultimo + 1.1, fala)
        b["txt"] = " ".join(x for x, _ in b["ws"]).rstrip(",.;:")
    return out


def logo_azul(dest):
    logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
    lum = logo.convert("L")
    alfa = Image.composite(lum, Image.new("L", logo.size, 0), logo.getchannel("A"))
    azul = Image.new("RGBA", logo.size, (11, 31, 58, 255))
    azul.putalpha(alfa)
    azul.save(dest)


for c in CORTES:
    if SO and c["id"] not in SO:
        continue
    proj = os.path.join(BASE, c["id"])
    tempos = json.load(open(os.path.join(proj, "tempos.json"), encoding="utf-8"))
    fala, dur = tempos["fala"], tempos["dur"]
    ast = os.path.join(proj, "assets")
    os.makedirs(ast, exist_ok=True)
    shutil.copy(os.path.join(MOTION, "feed_ceia", "assets", "gsap.min.js"), ast)
    shutil.copy(os.path.join(RAIZ, "fontes", "Outfit-VF.ttf"), ast)
    shutil.copy(os.path.join(RAIZ, "fontes", "Fraunces-Italic-VF.ttf"), ast)
    logo_azul(os.path.join(ast, "logo_azul.png"))
    for f in ("hyperframes.json", "package.json"):
        shutil.copy(os.path.join(MOTION, "feed_ceia", f), proj)
    with open(os.path.join(proj, "meta.json"), "w", encoding="utf-8") as fm:
        json.dump({"id": c["id"].replace("_", "-") + "-" + SUF, "name": f"Reels {SERIE} - {c['id']}"}, fm)

    bl = blocos(tempos["palavras"], c["destaque"], fala)
    clips, anims = [], []
    for k, b in enumerate(bl):
        cls = "leg emph" if b["emph"] else "leg"
        clips.append(f'<div id="l{k}" class="clip {cls}" data-start="{b["ini"]:.2f}" data-duration="{b["fim"] - b["ini"]:.2f}">'
                     f'<p>{html.escape(b["txt"])}</p></div>')
        if b["emph"]:
            anims.append(f'tl.fromTo("#l{k} p", {{opacity: 0, scale: 1.18, y: 10}}, {{opacity: 1, scale: 1, y: 0, duration: 0.2, ease: "power3.out"}}, {b["ini"]:.2f});')
        else:
            anims.append(f'tl.fromTo("#l{k} p", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.12, ease: "power2.out"}}, {b["ini"]:.2f});')
    # gancho: linhas; "*x*" = serifada itálica grande
    g_html = []
    for j, ln in enumerate(c["gancho"]):
        if ln.startswith("*"):
            g_html.append(f'<span class="g-it">{html.escape(ln.strip("*"))}</span>')
        else:
            g_html.append(f'<span class="g-tx">{html.escape(ln)}</span>')
        anims.append(f'tl.fromTo("#gancho span:nth-child({j + 1})", {{opacity: 0, y: 26}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {0.1 + 0.18 * j:.2f});')
    GF = 3.0
    clips.append(f'<div id="gancho" class="clip" data-start="0" data-duration="{GF}"><div class="sombra-baixo"></div><h1>{"".join(g_html)}</h1></div>')
    anims.append(f'tl.to("#gancho", {{opacity: 0, duration: 0.25}}, {GF - 0.27:.2f});')
    # cartão final
    clips.append(f'''<div id="fim" class="clip" data-start="{fala:.2f}" data-duration="{dur - fala:.2f}">
  <div class="veu"></div>
  <div class="cartao">
    <img src="assets/logo_azul.png" alt="">
    <p class="nome">Igreja Livres em Cristo</p>
    <p class="arroba">@igrejalivres_em_cristo</p>
    <p class="botao">Seguir</p>
    <p class="yt">Ministração completa no YouTube</p>
  </div>
</div>''')
    anims += [f'tl.fromTo("#fim .veu", {{opacity: 0}}, {{opacity: 1, duration: 0.35}}, {fala:.2f});',
              f'tl.fromTo("#fim .cartao", {{opacity: 0, y: 70, scale: 0.96}}, {{opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "power3.out"}}, {fala + 0.1:.2f});',
              f'tl.fromTo("#fim .botao", {{scale: 1}}, {{scale: 1.08, duration: 0.25, yoyo: true, repeat: 1, ease: "power1.inOut"}}, {fala + 1.1:.2f});']

    doc = f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }}
      @font-face {{ font-family: "FrauncesIt"; src: url("assets/Fraunces-Italic-VF.ttf") format("truetype"); font-weight: 100 900; font-style: italic; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; color: #fff; }}
      .clip {{ position: absolute; inset: 0; }}
      #base {{ width: 100%; height: 100%; object-fit: cover; }}
      .leg {{ display: flex; align-items: flex-start; justify-content: center; padding-top: 1010px; }}
      .leg p {{ max-width: 900px; text-align: center; font-family: "Outfit"; font-weight: 600; font-size: 62px; line-height: 1.05;
               letter-spacing: -0.01em; text-shadow: 0 2px 6px rgba(0,0,0,.55), 0 4px 26px rgba(0,0,0,.6), 0 0 60px rgba(0,0,0,.35); }}
      .leg.emph {{ padding-top: 985px; }}
      .leg.emph p {{ font-family: "FrauncesIt"; font-style: italic; font-weight: 600; font-size: 118px; letter-spacing: -0.015em;
                    font-variation-settings: "opsz" 144, "SOFT" 50; }}
      #gancho .sombra-baixo {{ position: absolute; left: 0; right: 0; bottom: 0; height: 900px;
                               background: linear-gradient(to bottom, rgba(0,0,0,0), rgba(0,0,0,.42)); }}
      #gancho h1 {{ position: absolute; left: 70px; right: 70px; top: 1250px; text-align: left; font-weight: normal; }}
      #gancho span {{ display: block; }}
      .g-tx {{ font-family: "Outfit"; font-weight: 700; font-size: 78px; line-height: 1.02; letter-spacing: -0.015em; text-shadow: 0 3px 20px rgba(0,0,0,.45); }}
      .g-it {{ font-family: "FrauncesIt"; font-style: italic; font-weight: 600; font-size: 150px; line-height: 0.98; color: #fff;
               font-variation-settings: "opsz" 144, "SOFT" 50; text-shadow: 0 3px 24px rgba(0,0,0,.45); }}
      #fim .veu {{ position: absolute; inset: 0; background: rgba(242,239,234,.62); backdrop-filter: blur(22px); }}
      #fim .cartao {{ position: absolute; left: 130px; right: 130px; top: 620px; background: #fff; border-radius: 44px; padding: 64px 56px 56px;
                      display: flex; flex-direction: column; align-items: center; box-shadow: 0 24px 70px rgba(11,31,58,.22); }}
      #fim img {{ width: 170px; height: 170px; margin-bottom: 26px; }}
      #fim .nome {{ font-family: "Outfit"; font-weight: 700; font-size: 50px; color: #0B1F3A; }}
      #fim .arroba {{ font-family: "Outfit"; font-weight: 400; font-size: 34px; color: #5A6476; margin-top: 8px; }}
      #fim .botao {{ margin-top: 40px; padding: 18px 90px; border-radius: 999px; background: #1E4D8C; color: #fff;
                     font-family: "Outfit"; font-weight: 600; font-size: 36px; }}
      #fim .yt {{ margin-top: 30px; font-family: "Outfit"; font-weight: 500; font-size: 28px; color: #5A6476; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.2f}" data-width="{W}" data-height="{H}" data-fps="30">
      <video id="base" class="clip" src="midia/base.mp4" data-start="0" data-duration="{dur:.2f}" data-has-audio="true"></video>
      {chr(10).join("      " + x for x in clips)}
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
    open(os.path.join(proj, "index.html"), "w", encoding="utf-8").write(doc)
    print(c["id"], len(bl), "blocos de legenda,", f"{dur:.1f}s")
