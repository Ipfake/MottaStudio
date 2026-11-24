# Propósito: composição HyperFrames da versão 2 dos Reels (estilo da referência IMG_4443):
#  - abertura com tipografia animada: palavras surgindo do desfoque, sans branca + palavra-chave gigante em
#    serifada itálica vermelha sobreposta, traço azul sublinhando; bloco sempre centralizado (regra de harmonia);
#  - depois da abertura, legenda pequena de 1 a 3 palavras em caixa azul (marca-texto); palavra-chave em caixa vermelha;
#  - cartão final claro (igual ao aprovado).
# Lê <pasta>/<id>/tempos_v2.json (gerado por cortes_estilo4443.py).
# Uso (da raiz): py -3.12 scripts/comp_cortes_4443.py <pasta_v2> <raiz> [ids]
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
V1 = {c["id"]: c for c in json.load(open(os.path.join(AQUI, "cortes_reforma.json"), encoding="utf-8"))}
W, H = 1080, 1920
MOTION = os.path.join(RAIZ, "motion")


def limpa(w):
    return re.sub(r"[\"“”]", "", w)


def chave(w):
    return re.sub(r"[^\wÀ-ÿ]", "", w.lower())


def blocos(palavras, destaques, fala):
    dest = {chave(d) for d in destaques}
    out, cur, ult = [], [], -9.0

    def fecha(emph=False):
        nonlocal cur
        if cur:
            out.append({"ws": cur, "emph": emph}); cur = []

    for w, t in palavras:
        w = limpa(w)
        if chave(w) in dest and t - ult > 2.5:
            fecha(); cur = [(w, t)]; fecha(True); ult = t
            continue
        cur.append((w, t))
        if len(cur) >= 3 or sum(len(x) for x, _ in cur) > 15 or re.search(r"[,.?!:]$", w):
            fecha()
    fecha()
    for k, b in enumerate(out):
        prox = out[k + 1]["ws"][0][1] - 0.05 if k + 1 < len(out) else fala
        b["ini"] = max(0.0, b["ws"][0][1] - 0.05)
        b["fim"] = min(prox, b["ws"][-1][1] + 1.1, fala)
        b["txt"] = " ".join(x for x, _ in b["ws"]).rstrip(",.;:")
    return out


def logo_azul(dest):
    logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
    lum = logo.convert("L")
    alfa = Image.composite(lum, Image.new("L", logo.size, 0), logo.getchannel("A"))
    azul = Image.new("RGBA", logo.size, (11, 31, 58, 255)); azul.putalpha(alfa); azul.save(dest)


for cid in sorted(os.listdir(BASE)):
    if not os.path.isfile(os.path.join(BASE, cid, "tempos_v2.json")) or (SO and cid not in SO):
        continue
    proj = os.path.join(BASE, cid)
    tp = json.load(open(os.path.join(proj, "tempos_v2.json"), encoding="utf-8"))
    fala, dur = tp["fala"], tp["dur"]
    ast = os.path.join(proj, "assets"); os.makedirs(ast, exist_ok=True)
    shutil.copy(os.path.join(MOTION, "feed_ceia", "assets", "gsap.min.js"), ast)
    shutil.copy(os.path.join(RAIZ, "fontes", "Outfit-VF.ttf"), ast)
    shutil.copy(os.path.join(RAIZ, "fontes", "Fraunces-Italic-VF.ttf"), ast)
    logo_azul(os.path.join(ast, "logo_azul.png"))
    for f in ("hyperframes.json", "package.json"):
        shutil.copy(os.path.join(MOTION, "feed_ceia", f), proj)
    json.dump({"id": cid.replace("_", "-") + "-reforma-v2", "name": f"Reels A urgencia de uma reforma v2 - {cid}"},
              open(os.path.join(proj, "meta.json"), "w", encoding="utf-8"))

    clips, anims = [], []
    # ---- abertura animada
    for gi, g in enumerate(tp["abertura"]):
        gid = f"ab{gi}"
        linhas_html = []
        for li, ln in enumerate(g["linhas"]):
            spans = []
            italica = any(w.startswith("*") for w, _ in ln)
            for wi, (w, t) in enumerate(ln):
                sid = f"{gid}_{li}_{wi}"
                spans.append(f'<span id="{sid}" class="w">{html.escape(w.strip("*"))}</span>')
                if italica:
                    anims.append(f'tl.fromTo("#{sid}", {{opacity: 0, scale: 1.3, filter: "blur(16px)"}}, '
                                 f'{{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.32, ease: "power3.out"}}, {t:.2f});')
                else:
                    anims.append(f'tl.fromTo("#{sid}", {{opacity: 0, y: 22, filter: "blur(14px)"}}, '
                                 f'{{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power2.out"}}, {t:.2f});')
            sub = ""
            if g.get("sublinha") and g["sublinha"][0] == li:
                sub = f'<i id="{gid}_sub" class="sub"></i>'
                anims.append(f'tl.fromTo("#{gid}_sub", {{scaleX: 0}}, {{scaleX: 1, duration: 0.35, ease: "power2.out"}}, {g["sublinha"][1]:.2f});')
            # tamanho pela quantidade de letras: a linha nunca passa de ~900 px (antes "alguma coisa?" vazava pelas bordas)
            nch = sum(len(w.strip("*")) for w, _ in ln) + len(ln) - 1
            fs = min(210, int(860 / (0.60 * nch))) if italica else min(92, int(900 / (0.52 * nch)))
            linhas_html.append(f'<div class="ln {"it" if italica else "tx"}" style="font-size:{fs}px">{"".join(spans)}{sub}</div>')
        for p in g.get("pulsos", []):
            anims.append(f'tl.to("#{gid} .it .w", {{scale: 1.1, duration: 0.14, yoyo: true, repeat: 1, ease: "power1.inOut"}}, {p:.2f});')
        clips.append(f'<div id="{gid}" class="clip abertura" data-start="{g["de"]:.2f}" data-duration="{g["ate"] - g["de"] + 0.3:.2f}">'
                     f'<div class="bloco">{"".join(linhas_html)}</div></div>')
        anims.append(f'tl.to("#{gid} .bloco", {{opacity: 0, filter: "blur(12px)", duration: 0.25}}, {g["ate"] - 0.02:.2f});')

    DOC = tp.get("estilo") == "documentario"
    if DOC:
        # ---- estilo documentário: faixas pretas + linha de identificação + legenda karaokê (a palavra falada acende)
        clips.append(f'<div id="lb" class="clip lbx" data-start="0" data-duration="{fala:.2f}"><i class="t"></i><i class="b"></i>'
                     f'<p class="sobre">{html.escape(tp.get("sobre", ""))}</p></div>')
        anims.append('tl.fromTo("#lb .t, #lb .b", {scaleY: 0}, {scaleY: 1, duration: 0.6, ease: "power2.out"}, 0);')
        anims.append('tl.fromTo("#lb .sobre", {opacity: 0}, {opacity: 1, duration: 0.8}, 0.4);')
        dest = {chave(d) for d in (tp.get("destaque") or [])}
        frases, cur = [], []
        for w, t in tp["palavras"]:
            cur.append((limpa(w), t))
            if re.search(r"[.?!]$", w) or (re.search(r"[,:;]$", w) and len(cur) >= 5) or len(cur) >= 9:
                frases.append(cur); cur = []
        if cur:
            frases.append(cur)
        for k, fr in enumerate(frases):
            ini = max(0.0, fr[0][1] - 0.12)
            fim = min(frases[k + 1][0][1] - 0.12 if k + 1 < len(frases) else fala, fr[-1][1] + 1.6, fala)
            spans = []
            for j, (w, t) in enumerate(fr):
                kk = chave(w) in dest
                spans.append(f'<span id="k{k}_{j}" class="kw{" key" if kk else ""}">{html.escape(w)}{"<i></i>" if kk else ""}</span>')
                anims.append(f'tl.to("#k{k}_{j}", {{color: "#ffffff", duration: 0.12}}, {t:.2f});')
                if kk:
                    anims.append(f'tl.fromTo("#k{k}_{j} i", {{scaleX: 0}}, {{scaleX: 1, duration: 0.3, ease: "power2.out"}}, {t + 0.05:.2f});')
            clips.append(f'<div id="kf{k}" class="clip kara" data-start="{ini:.2f}" data-duration="{fim - ini:.2f}"><p>{" ".join(spans)}</p></div>')
            anims.append(f'tl.fromTo("#kf{k} p", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.25, ease: "power1.out"}}, {ini:.2f});')
            anims.append(f'tl.to("#kf{k} p", {{opacity: 0, duration: 0.2}}, {fim - 0.2:.2f});')
    bl = [] if DOC else blocos(tp["palavras"], tp.get("destaque") or V1[cid]["destaque"], fala)   # vídeos prontos trazem os destaques no tempos_v2.json
    for k, b in enumerate(bl):
        cls = "leg emph" if b["emph"] else "leg"
        clips.append(f'<div id="l{k}" class="clip {cls}" data-start="{b["ini"]:.2f}" data-duration="{b["fim"] - b["ini"]:.2f}">'
                     f'<p>{html.escape(b["txt"])}</p></div>')
        anims.append(f'tl.fromTo("#l{k} p", {{opacity: 0, scaleX: 0.86}}, {{opacity: 1, scaleX: 1, duration: 0.12, ease: "power2.out"}}, {b["ini"]:.2f});')

    # ---- títulos (ex.: declaração "você é ..."): rótulo pequeno + palavra grande em itálico, centralizados
    titulos = tp.get("titulos", [])
    for k, t in enumerate(titulos):
        ult = k == len(titulos) - 1
        clips.append(f'<div id="t{k}" class="clip titulo" data-start="{t['t']:.2f}" data-duration="{t['fim'] - t['t']:.2f}">'
                     f'<p class="rot">{html.escape(t["rot"])}</p><p class="tt{" fim" if ult else ""}">{html.escape(t["txt"])}</p></div>')
        anims.append(f'tl.fromTo("#t{k} .rot", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.2, ease: "power2.out"}}, {t['t']:.2f});')
        anims.append(f'tl.fromTo("#t{k} .tt", {{opacity: 0, scale: 1.25, filter: "blur(14px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "power3.out"}}, {t['t'] + 0.12:.2f});')
        anims.append(f'tl.to("#t{k}", {{opacity: 0, duration: 0.14}}, {t['fim'] - 0.14:.2f});')

    # ---- referência bíblica pequena no alto (traço vermelho + texto), como no vídeo da Ceia
    for k, r in enumerate(tp.get("refs", [])):
        clips.append(f'<div id="rf{k}" class="clip ref" data-start="{r['de']:.2f}" data-duration="{r['ate'] - r['de']:.2f}">'
                     f'<p><i></i>{html.escape(r["txt"])}</p></div>')
        anims.append(f'tl.fromTo("#rf{k} p", {{opacity: 0, y: -14}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power2.out"}}, {r['de']:.2f});')
        anims.append(f'tl.fromTo("#rf{k} i", {{scaleX: 0}}, {{scaleX: 1, duration: 0.35, ease: "power2.out"}}, {r['de'] + 0.1:.2f});')
        anims.append(f'tl.to("#rf{k} p", {{opacity: 0, duration: 0.25}}, {r['ate'] - 0.25:.2f});')

    # ---- cartão final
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
      .abertura {{ display: flex; align-items: center; justify-content: center; padding-top: 140px; }}
      .abertura::before {{ content: ""; position: absolute; left: 0; right: 0; top: 700px; height: 900px;
                           background: radial-gradient(ellipse at center, rgba(0,0,0,.34), rgba(0,0,0,0) 65%); }}
      .bloco {{ position: relative; display: flex; flex-direction: column; align-items: center; text-align: center; }}
      .ln {{ position: relative; white-space: nowrap; }}
      .ln .w {{ display: inline-block; margin: 0 0.12em; }}
      .tx {{ font-family: "Outfit"; font-weight: 700; font-size: 92px; line-height: 1.0; letter-spacing: -0.02em;
             text-shadow: 0 3px 14px rgba(0,0,0,.5), 0 0 40px rgba(0,0,0,.35); }}
      .it {{ font-family: "FrauncesIt"; font-style: italic; font-weight: 800; font-size: 210px; line-height: 0.9; margin-top: 4px;
             color: #E8262F; letter-spacing: -0.02em; font-variation-settings: "opsz" 144, "SOFT" 30;
             text-shadow: 0 4px 22px rgba(60,0,0,.35); }}
      .sub {{ position: absolute; left: 8%; right: 8%; bottom: -6px; height: 12px; border-radius: 6px; background: #5B95FF;
              transform-origin: left center; }}
      .leg {{ display: flex; align-items: flex-start; justify-content: center; padding-top: 1040px; }}
      .leg p {{ max-width: 900px; text-align: center; font-family: "Outfit"; font-weight: 600; font-size: 48px; line-height: 1.1;
               color: #fff; background: rgba(20,58,122,.9); padding: 8px 22px 10px; border-radius: 12px;
               box-shadow: 0 6px 22px rgba(0,0,0,.25); }}
      .leg.emph p {{ background: #E8262F; font-weight: 700; font-size: 54px; }}
      .titulo {{ display: flex; flex-direction: column; align-items: center; justify-content: center; padding-top: 880px; }}   /* abaixo do rosto */
      .titulo .rot {{ font-family: "Outfit"; font-weight: 700; font-size: 44px; letter-spacing: .3em; margin-right: -.3em; color: #fff;
                     text-shadow: 0 2px 12px rgba(0,0,0,.6); }}
      .titulo .tt {{ max-width: 960px; text-align: center; text-wrap: balance; font-family: "FrauncesIt"; font-style: italic; font-weight: 800;
                    font-size: 150px; line-height: .95; color: #fff; font-variation-settings: "opsz" 144, "SOFT" 30; margin-top: 6px;
                    text-shadow: 0 4px 26px rgba(0,0,0,.55); }}
      .titulo .tt.fim {{ color: #E8262F; }}
      .ref {{ display: flex; align-items: flex-start; justify-content: center; padding-top: 250px; }}
      .ref p {{ display: flex; align-items: center; gap: 18px; font-family: "Outfit"; font-weight: 700; font-size: 38px; letter-spacing: .28em;
               color: #fff; text-shadow: 0 2px 12px rgba(0,0,0,.6); }}
      .ref i {{ display: block; width: 46px; height: 5px; border-radius: 3px; background: #E8262F; transform-origin: left center; }}
      .lbx i {{ position: absolute; left: 0; right: 0; height: 285px; background: #000; display: block; }}
      .lbx .t {{ top: 0; transform-origin: top; }} .lbx .b {{ bottom: 0; transform-origin: bottom; }}
      .lbx::after {{ content: ""; position: absolute; left: 0; right: 0; bottom: 285px; height: 560px;
                     background: linear-gradient(transparent, rgba(0,0,0,.5)); }}
      .lbx .sobre {{ position: absolute; top: 160px; left: 0; right: 0; text-align: center; font-family: "Outfit"; font-weight: 500;
                     font-size: 26px; letter-spacing: .32em; color: rgba(255,255,255,.75); z-index: 2; }}
      .kara {{ display: flex; align-items: flex-start; justify-content: center; padding: 1380px 70px 0; }}
      .kara p {{ text-align: center; text-wrap: balance; font-family: "Outfit"; font-weight: 700; font-size: 62px; line-height: 1.18;
                letter-spacing: -0.01em; text-shadow: 0 2px 16px rgba(0,0,0,.45); }}
      .kara .kw {{ color: rgba(255,255,255,.42); position: relative; display: inline-block; }}
      .kara .kw i {{ position: absolute; left: 0; right: 0; bottom: -4px; height: 8px; border-radius: 4px; background: #E8262F;
                    transform-origin: left center; transform: scaleX(0); }}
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
      <video id="base" class="clip" src="midia/base_v2.mp4" data-start="0" data-duration="{dur:.2f}" data-has-audio="true"></video>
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
    print(cid, len(bl), "legendas,", f"{dur:.1f}s")
