# Propósito: composição HyperFrames do vídeo Novembro Azul da academia SMV360° (Reels 1080x1920):
#  - abertura: FORÇA. / CORAGEM. / SUPERAÇÃO. / CONSCIÊNCIA. uma palavra por batida (Archivo 900, gigante);
#  - parte contínua: as 11 frases do roteiro, uma por corte de cena, palavras surgindo do desfoque, palavra-chave em azul;
#  - parte final: "SER FORTE / TAMBÉM É / SE CUIDAR." crescendo nas batidas, com rótulo "NOVEMBRO AZUL";
#  - fim: logo SMV360° animada (triângulo entra com brilho, nome sobe, slogan aparece, reflexo de luz).
# Texto do roteiro exatamente como enviado pelo Matheus. Tempos medidos na música e nos cortes (ver contexto geral).
# Uso (da raiz): py -3.12 scripts/smv_comp.py
import glob
import html
import json
import os
import shutil

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# FORMATO=43 (variável de ambiente) gera a versão na proporção original 4:3 (1920x1440), sem recorte
F43 = os.environ.get("FORMATO") == "43"
PROJ = os.path.join(RAIZ, "motion", "smv_novembro_azul_43" if F43 else "smv_novembro_azul")
W, H = (1920, 1440) if F43 else (1080, 1920)
# tamanhos por formato: palavra gigante, largura máx., topo das frases, fonte das frases, largura das frases, véu, logo
T = dict(gig=240, gig_max=1500, frase_top=1090, frase_fs=78, frase_w=1500, veu=720, logo=430) if F43 else     dict(gig=190, gig_max=960, frase_top=1330, frase_fs=82, frase_w=920, veu=900, logo=520)
AZUL = "#5DB7FF"
DUR = 70.57

INTRO = [("FORÇA.", 0.35), ("CORAGEM.", 2.45), ("SUPERAÇÃO.", 5.10), ("CONSCIÊNCIA.", 7.10)]
FIM_INTRO = 8.95
FRASES = [
    ("Não é só sobre força física.", "força física", 9.10),
    ("É sobre vencer barreiras.", "barreiras", 12.67),
    ("Romper preconceitos.", "preconceitos", 16.27),
    ("Enfrentar os próprios limites.", "limites", 19.97),
    ("Ter coragem para mudar.", "mudar", 22.93),
    ("Experimentar o novo.", "novo", 27.20),
    ("Reconhecer suas vulnerabilidades.", "vulnerabilidades", 30.90),
    ("Entender que cuidar de si também é ser forte.", "cuidar de si", 35.00),
    ("Quebrar o silêncio.", "silêncio", 38.93),
    ("Buscar conhecimento.", "conhecimento", 42.17),
    ("Priorizar a própria saúde.", "saúde", 45.60),
]
FIM_FRASES = 48.70
FINAL = [("SER FORTE", 48.93, False), ("TAMBÉM É", 52.17, False), ("SE CUIDAR.", 57.40, True)]
FIM_FINAL = 64.10
LOGO_INI = 64.30


def preparar_logo(ast):
    """Logo enviada em 225x225 (pequena): amplia 8x e recorta pelo contraste com o fundo, com borda nítida
    (alfa por limiar suave na imagem ampliada). Separa símbolo (linhas 50-130) e nome "SMV360°" (136-164).
    O slogan (8 px de altura no original) é reescrito em HTML, porque ampliado ficaria ilegível."""
    import numpy as np
    cand = [f for f in glob.glob(os.path.join(RAIZ, "SMV", "*")) if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
    if not cand:
        return None
    im = Image.open(cand[0]).convert("RGB")
    fundo = np.array(im.getpixel((3, 3)), np.float32)
    k = 8
    big = np.asarray(im.resize((im.width * k, im.height * k), Image.LANCZOS)).astype(np.float32)
    dist = np.abs(big - fundo).sum(2)
    alfa = np.clip((dist - 70) / 60, 0, 1)
    alfa = alfa * alfa * (3 - 2 * alfa)                     # borda nítida e suave
    # cor: tira o fundo misturado nas bordas (des-multiplica) e realça um pouco
    a3 = np.maximum(alfa[..., None], 1e-3)
    cor = np.clip((big - fundo * (1 - a3)) / a3, 0, 255)
    rgba = np.dstack([cor, alfa * 255]).astype(np.uint8)
    partes = {"logo_simbolo.png": (46, 133), "logo_nome.png": (134, 166)}
    tam = {}
    for nome, (y0, y1) in partes.items():
        p = Image.fromarray(rgba[y0 * k:y1 * k])
        p = p.crop(p.getchannel("A").getbbox())
        p.save(os.path.join(ast, nome)); tam[nome] = p.size
    return "#%02x%02x%02x" % tuple(int(v) for v in fundo), tam["logo_simbolo.png"], tam["logo_nome.png"]


def tam_ajustado(txt, tam, larg_max=960):
    """Tamanho de fonte (Archivo 900, largura 72) para a palavra caber em larg_max px."""
    f = ImageFont.truetype(os.path.join(RAIZ, "fontes", "Archivo-VF.ttf"), tam); f.set_variation_by_axes([900, 72])
    w = ImageDraw.Draw(Image.new("L", (10, 10))).textlength(txt, font=f) * 1.01
    return int(min(tam, tam * larg_max / w))


def palavras_html(frase, chave, cls):
    out, i = [], 0
    ch = chave.split()
    ws = frase.split()
    k = 0
    while k < len(ws):
        if [w.strip(".,").lower() for w in ws[k:k + len(ch)]] == [c.lower() for c in ch]:
            out.append(f'<span class="{cls} w az">{html.escape(" ".join(ws[k:k + len(ch)]))}</span>'); k += len(ch)
        else:
            out.append(f'<span class="{cls} w">{html.escape(ws[k])}</span>'); k += 1
    return " ".join(out)


def main():
    ast = os.path.join(PROJ, "assets"); os.makedirs(ast, exist_ok=True); os.makedirs(os.path.join(PROJ, "midia"), exist_ok=True)
    shutil.copy(os.path.join(RAIZ, "motion", "feed_ceia", "assets", "gsap.min.js"), ast)
    for f in ("Outfit-VF.ttf", "Archivo-VF.ttf"):
        shutil.copy(os.path.join(RAIZ, "fontes", f), ast)
    for f in ("hyperframes.json", "package.json"):
        shutil.copy(os.path.join(RAIZ, "motion", "feed_ceia", f), PROJ)
    json.dump({"id": "smv-novembro-azul" + ("-43" if F43 else ""), "name": "SMV360 Novembro Azul " + ("(4:3)" if F43 else "(Reels)")}, open(os.path.join(PROJ, "meta.json"), "w"))
    base = os.path.join(RAIZ, "SMV", "edicao", "midia_43" if F43 else "midia", "base.mp4")
    shutil.copy(base, os.path.join(PROJ, "midia", "base.mp4"))
    logo = preparar_logo(ast)

    clips, an = [], []
    # abertura
    for k, (txt, t) in enumerate(INTRO):
        fim = INTRO[k + 1][1] - 0.05 if k + 1 < len(INTRO) else FIM_INTRO
        clips.append(f'<div id="i{k}" class="clip intro" data-start="{t:.2f}" data-duration="{fim - t:.2f}"><p style="font-size:{tam_ajustado(txt, T['gig'], T['gig_max'])}px">{html.escape(txt)}</p></div>')
        an.append(f'tl.fromTo("#i{k} p", {{opacity: 0, scale: 1.35, filter: "blur(18px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.28, ease: "power3.out"}}, {t:.2f});')
        an.append(f'tl.to("#i{k} p", {{scale: 1.06, duration: {fim - t - 0.3:.2f}, ease: "none"}}, {t + 0.28:.2f});')
        an.append(f'tl.to("#i{k} p", {{opacity: 0, filter: "blur(10px)", duration: 0.12}}, {fim - 0.12:.2f});')
    # frases
    for k, (fr, ch, t) in enumerate(FRASES):
        fim = FRASES[k + 1][2] - 0.08 if k + 1 < len(FRASES) else FIM_FRASES
        clips.append(f'<div id="f{k}" class="clip frase" data-start="{t:.2f}" data-duration="{fim - t:.2f}"><p>{palavras_html(fr, ch, f"f{k}")}</p></div>')
        an.append(f'tl.fromTo(".f{k}.w", {{opacity: 0, y: 26, filter: "blur(12px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.32, stagger: 0.06, ease: "power2.out"}}, {t:.2f});')
        an.append(f'tl.fromTo(".f{k}.az", {{textShadow: "0 0 0px rgba(93,183,255,0)"}}, {{textShadow: "0 0 28px rgba(93,183,255,.95)", duration: 0.25, yoyo: true, repeat: 1, ease: "power1.inOut"}}, {t + 0.45:.2f});')   # brilho, sem mudar o tamanho (o pulso de escala comia o espaço entre as palavras)
        an.append(f'tl.to("#f{k} p", {{opacity: 0, y: -14, duration: 0.18}}, {fim - 0.18:.2f});')
    # final
    clips.append(f'<div id="fin" class="clip final" data-start="{FINAL[0][1]:.2f}" data-duration="{FIM_FINAL - FINAL[0][1]:.2f}">'
                 '<p class="rot">NOVEMBRO AZUL</p>'
                 + "".join(f'<p id="l{k}" class="lf{" az" if az else ""}" style="font-size:{min(tam_ajustado(t, int(T['gig'] * 0.95), T['gig_max']) for t, _, _ in FINAL)}px">{html.escape(t)}</p>' for k, (t, _, az) in enumerate(FINAL)) + "</div>")
    an.append(f'tl.fromTo("#fin .rot", {{opacity: 0, y: 18, scale: 1.08}}, {{opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "power2.out"}}, {FINAL[0][1]:.2f});')
    for k, (_, t, az) in enumerate(FINAL):
        an.append(f'tl.fromTo("#l{k}", {{opacity: 0, scale: 1.4, filter: "blur(16px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "power3.out"}}, {t:.2f});')
    an.append(f'tl.fromTo("#l2", {{textShadow: "0 0 0px rgba(93,183,255,0)"}}, {{textShadow: "0 0 60px rgba(93,183,255,.9)", duration: 0.5, yoyo: true, repeat: 1}}, {FINAL[2][1] + 0.3:.2f});')
    an.append(f'tl.to("#fin", {{opacity: 0, duration: 0.25}}, {FIM_FINAL - 0.25:.2f});')
    # logo
    if logo:
        cor, (sw, sh), (tw, th) = logo
        k = T['logo'] / sw                                        # símbolo com 520 px de largura
        clips.append(f'''<div id="logo" class="clip" data-start="{LOGO_INI:.2f}" data-duration="{DUR - LOGO_INI:.2f}" style="background:{cor}">
  <div class="brilho"></div>
  <img id="simb" src="assets/logo_simbolo.png" style="width:{int(sw * k)}px">
  <div id="txt"><img src="assets/logo_nome.png" style="width:{int(tw * k)}px"><p class="slogan">SUA MELHOR VERSÃO</p></div>
  <div class="reflexo"></div>
</div>''')
        an += [f'tl.fromTo("#logo", {{opacity: 0}}, {{opacity: 1, duration: 0.35}}, {LOGO_INI:.2f});',
               f'tl.fromTo("#simb", {{opacity: 0, scale: 0.6, rotation: -12, filter: "blur(14px)"}}, {{opacity: 1, scale: 1, rotation: 0, filter: "blur(0px)", duration: 0.7, ease: "back.out(1.6)"}}, {LOGO_INI + 0.2:.2f});',
               f'tl.fromTo("#logo .brilho", {{opacity: 0, scale: 0.6}}, {{opacity: 1, scale: 1, duration: 0.9, ease: "power2.out"}}, {LOGO_INI + 0.3:.2f});',
               f'tl.fromTo("#txt", {{opacity: 0, y: 50, clipPath: "inset(0 0 100% 0)"}}, {{opacity: 1, y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.6, ease: "power3.out"}}, {LOGO_INI + 0.85:.2f});',
               f'tl.fromTo("#logo .reflexo", {{x: -900}}, {{x: 900, duration: 0.9, ease: "power2.inOut"}}, {LOGO_INI + 1.7:.2f});',
               f'tl.to("#simb", {{y: -8, duration: 1.6, yoyo: true, repeat: 1, ease: "sine.inOut"}}, {LOGO_INI + 1.0:.2f});']
    doc = f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }}
      @font-face {{ font-family: "Archivo"; src: url("assets/Archivo-VF.ttf") format("truetype"); font-weight: 100 900; font-stretch: 62% 125%; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; color: #fff; }}
      .clip {{ position: absolute; inset: 0; }}
      #base {{ width: 100%; height: 100%; object-fit: cover; }}
      #veu {{ position: absolute; left: 0; right: 0; top: auto; bottom: 0; height: {T['veu']}px; pointer-events: none;   /* top:auto anula o inset da .clip */
              background: linear-gradient(to bottom, rgba(0,8,25,0), rgba(0,8,25,.55)); }}
      .intro {{ display: flex; align-items: center; justify-content: center; }}
      .intro p {{ font-family: "Archivo"; font-weight: 900; font-stretch: 72%; font-size: 190px; line-height: 1; letter-spacing: .01em;
                 max-width: {T['gig_max'] + 20}px; text-align: center; white-space: nowrap;
                 text-shadow: 0 6px 30px rgba(0,0,0,.6), 0 0 80px rgba(0,30,80,.6); }}
      .frase {{ display: flex; align-items: flex-start; justify-content: center; padding-top: {T['frase_top']}px; }}
      .frase p {{ max-width: {T['frase_w']}px; text-align: center; font-family: "Outfit"; font-weight: 800; font-size: {T['frase_fs']}px; line-height: 1.08; text-wrap: balance;
                 letter-spacing: -0.01em; text-shadow: 0 3px 10px rgba(0,0,0,.6), 0 0 40px rgba(0,0,0,.45); }}
      .frase .w {{ display: inline-block; }}
      .az {{ color: {AZUL}; }}
      .final {{ display: flex; flex-direction: column; align-items: center; justify-content: center; }}
      .final .rot {{ font-family: "Outfit"; font-weight: 700; font-size: 36px; color: {AZUL}; letter-spacing: .32em; margin-bottom: 28px;
                    text-shadow: 0 2px 12px rgba(0,0,0,.7); }}
      .final .lf {{ font-family: "Archivo"; font-weight: 900; font-stretch: 72%; font-size: 180px; line-height: .98; text-align: center;
                   text-shadow: 0 6px 30px rgba(0,0,0,.65); }}
      #logo {{ display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 46px; overflow: hidden; }}
      #logo .brilho {{ position: absolute; left: 50%; top: 42%; width: 900px; height: 900px; margin: -450px 0 0 -450px; border-radius: 50%;
                       background: radial-gradient(circle, rgba(70,150,255,.35), rgba(70,150,255,0) 65%); }}
      #logo img {{ position: relative; display: block; }}
      #txt {{ position: relative; display: flex; flex-direction: column; align-items: center; gap: 22px; }}
      #txt .slogan {{ font-family: "Outfit"; font-weight: 300; font-size: 44px; letter-spacing: .34em; color: #8DB4F5; margin-right: -.34em; }}
      #logo .reflexo {{ position: absolute; top: 0; bottom: 0; left: 50%; width: 220px; margin-left: -110px; transform: skewX(-18deg);
                        background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.18), rgba(255,255,255,0)); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.2f}" data-width="{W}" data-height="{H}" data-fps="30">
      <video id="base" class="clip" src="midia/base.mp4" data-start="0" data-duration="{DUR:.2f}" data-has-audio="true"></video>
      <div id="veu" class="clip" data-start="0" data-duration="{LOGO_INI:.2f}"></div>
      {chr(10).join("      " + c for c in clips)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + a for a in an)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
    open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(doc)
    print("ok | logo:", "sim" if logo else "NÃO ENCONTRADA (salvar em SMV/)")


main()
