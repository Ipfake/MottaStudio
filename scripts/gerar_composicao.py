# Propósito: gerar o index.html (composição HyperFrames) do vídeo de feed "Deus tem um plano de
# redenção": vídeo-base (louvor + ministração) com título de abertura animado, rótulos de seção,
# legendas da pregação (texto da transcrição) e tela final com a logo. Sistema visual azul da Livres.
# Uso: python gerar_composicao.py <pasta_do_projeto_hyperframes>
import html
import json
import os
import sys

PROJ = sys.argv[1]
DUR = 86.6
W, H = 1080, 1350

# seções (início, fim, rótulo) — tempos na base
SECOES = [
    (0.0, 15.5, "LOUVOR"),
    (15.5, 37.3, "MINISTRAÇÃO · PRESB. RONALDO"),
    (37.3, 48.8, "LOUVOR"),
    (48.8, 71.6, "MINISTRAÇÃO · PRESB. RONALDO"),
    (71.6, 79.0, "LOUVOR"),          # some antes da tela final
]
# legendas da pregação: (início, fim, texto, palavra em destaque). Texto da transcrição; tempos
# distribuídos dentro de cada linha da transcrição (precisão de ~1 s).
LEG = [
    (15.8, 18.6, "Todos hão de concordar comigo", None),
    (18.6, 20.6, "que o maior problema", None),
    (20.6, 22.6, "da humanidade hoje", None),
    (22.6, 24.8, "não é político.", "político"),
    (24.8, 26.6, "O maior problema", None),
    (26.6, 28.0, "da humanidade hoje", None),
    (28.0, 31.8, "não é econômico, não é tecnológico.", None),
    (31.8, 33.0, "O maior problema", None),
    (33.0, 34.2, "da humanidade hoje", None),
    (34.2, 37.0, "é espiritual.", "espiritual"),
    (49.1, 52.0, "A cruz estava no centro", "cruz"),
    (52.0, 55.1, "do plano eterno de Deus.", None),
    (55.1, 57.3, "O calvário não foi", "calvário"),
    (57.3, 59.5, "uma tentativa de Deus", None),
    (59.5, 64.1, "resolver um problema inesperado,", None),
    (64.1, 67.8, "mas foi a manifestação", None),
    (67.8, 71.4, "do seu propósito de salvação.", "salvação"),
]
INTRO = (0.6, 5.6)          # título de abertura
FIM = (79.0, DUR)           # tela final


def marcar(txt, dest):
    t = html.escape(txt)
    if dest:
        t = t.replace(html.escape(dest), f'<span class="dest">{html.escape(dest)}</span>', 1)
    return t


clips = []
anims = []
for i, (a, b, rot) in enumerate(SECOES):
    clips.append(f'<div id="sec{i}" class="clip secao" data-start="{a}" data-duration="{b - a:.2f}">'
                 f'<span class="traco"></span>{html.escape(rot)}</div>')
    anims.append(f'tl.fromTo("#sec{i}", {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.6, ease: "power3.out"}}, {a + 0.15:.2f});')
    anims.append(f'tl.to("#sec{i}", {{opacity: 0, duration: 0.35}}, {b - 0.45:.2f});')
for i, (a, b, txt, dest) in enumerate(LEG):
    clips.append(f'<div id="leg{i}" class="clip legenda" data-start="{a}" data-duration="{b - a:.2f}">'
                 f'<p>{marcar(txt, dest)}</p></div>')
    anims.append(f'tl.fromTo("#leg{i} p", {{opacity: 0, y: 18}}, {{opacity: 1, y: 0, duration: 0.28, ease: "power2.out"}}, {a:.2f});')
    anims.append(f'tl.to("#leg{i} p", {{opacity: 0, duration: 0.18}}, {b - 0.2:.2f});')

a, b = INTRO
clips.append(f'''<div id="intro" class="clip" data-start="{a}" data-duration="{b - a:.2f}">
  <p class="sobre">CULTO DE CEIA · IGREJA LIVRES EM CRISTO</p>
  <h1><span class="l1">Deus tem um</span><span class="l2">plano de redenção</span></h1>
  <span class="linha"></span>
</div>''')
anims += [
    f'tl.fromTo("#intro .sobre", {{opacity: 0, y: 12}}, {{opacity: 1, y: 0, duration: 0.6, ease: "power2.out"}}, {a + 0.1:.2f});',
    f'tl.fromTo("#intro .l1", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.8, ease: "power3.out"}}, {a + 0.3:.2f});',
    f'tl.fromTo("#intro .l2", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.8, ease: "power3.out"}}, {a + 0.55:.2f});',
    f'tl.fromTo("#intro .linha", {{scaleX: 0}}, {{scaleX: 1, duration: 0.7, ease: "power2.inOut"}}, {a + 1.0:.2f});',
    f'tl.to("#intro", {{opacity: 0, y: -10, duration: 0.5, ease: "power2.in"}}, {b - 0.55:.2f});',
]
a, b = FIM
clips.append(f'''<div id="fim" class="clip" data-start="{a}" data-duration="{b - a:.2f}">
  <img class="logo" src="assets/logo.png" alt="">
  <h2>Deus tem um<br>plano de redenção</h2>
  <span class="linha"></span>
  <p class="insta">@igrejalivres_em_cristo</p>
</div>''')
anims += [
    f'tl.fromTo("#fim", {{opacity: 0}}, {{opacity: 1, duration: 0.9, ease: "power2.out"}}, {a:.2f});',
    f'tl.fromTo("#fim .logo", {{scale: 0.85, opacity: 0}}, {{scale: 1, opacity: 1, duration: 1.0, ease: "power3.out"}}, {a + 0.2:.2f});',
    f'tl.fromTo("#fim h2", {{opacity: 0, y: 24}}, {{opacity: 1, y: 0, duration: 0.8, ease: "power3.out"}}, {a + 0.7:.2f});',
    f'tl.fromTo("#fim .linha", {{scaleX: 0}}, {{scaleX: 1, duration: 0.6, ease: "power2.inOut"}}, {a + 1.2:.2f});',
    f'tl.fromTo("#fim .insta", {{opacity: 0}}, {{opacity: 1, duration: 0.6}}, {a + 1.5:.2f});',
]

doc = f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }}
      :root {{
        --azul: #0B1F3A; --azul-claro: #A9C4E8; --destaque: #9CC3FF;
        --branco: #FFFFFF; --vermelho: #DB0000; --m: 64px;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: var(--azul); }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Outfit", sans-serif; color: var(--branco); }}
      .clip {{ position: absolute; inset: 0; }}
      #base {{ width: 100%; height: 100%; object-fit: cover; }}
      .secao {{ top: 250px; left: var(--m); right: var(--m); bottom: auto; height: 60px; display: flex; align-items: center;
               font-weight: 600; font-size: 26px; letter-spacing: 0.32em; color: var(--azul-claro); }}
      .secao .traco {{ display: inline-block; width: 46px; height: 4px; background: var(--vermelho); margin-right: 22px; }}
      .legenda {{ top: 1040px; bottom: auto; height: 220px; display: flex; align-items: flex-start; justify-content: center; }}
      .legenda p {{ width: 940px; text-align: center; font-weight: 600; font-size: 50px; line-height: 1.18;
                   text-shadow: 0 2px 18px rgba(0,0,0,.55); }}
      .legenda .dest {{ color: var(--destaque); font-weight: 800; }}
      #intro {{ top: 1000px; bottom: auto; height: 320px; padding: 0 var(--m); }}
      #intro .sobre {{ font-weight: 600; font-size: 24px; letter-spacing: 0.28em; color: var(--azul-claro); margin-bottom: 18px; }}
      #intro h1 {{ font-weight: 800; font-size: 82px; line-height: 1.0; letter-spacing: -0.02em; }}
      #intro h1 span {{ display: block; }}
      #intro .l1 {{ font-weight: 300; }}
      #intro .linha, #fim .linha {{ display: block; width: 72px; height: 5px; background: var(--vermelho); margin-top: 26px; transform-origin: left center; }}
      #fim {{ background: rgba(11,31,58,.82); display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }}
      #fim .logo {{ width: 230px; height: 230px; margin-bottom: 46px; }}
      #fim h2 {{ font-weight: 800; font-size: 74px; line-height: 1.05; letter-spacing: -0.02em; }}
      #fim .linha {{ margin: 34px auto 30px; transform-origin: center; }}
      #fim .insta {{ font-weight: 500; font-size: 30px; color: var(--azul-claro); }}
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
with open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8") as f:
    f.write(doc)
print("index.html", len(clips), "clips", len(anims), "animacoes")
