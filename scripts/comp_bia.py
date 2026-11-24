# Propósito: composição HyperFrames dos vídeos da Dra. Bia (perfil bia) sobre a base do bia_base.py.
#  - legenda pequena creme, minúscula, 2–3 palavras, presa na voz real (fins de pausa + peso por letras);
#  - gancho em tela dividida (imagem de banco em cima, ela embaixo) + caixa coral/creme;
#  - frase-chave branca fina, nome ("eu sou a / Dra. Beatriz / ...") e caixas das características (estilo B);
#  - imagens de apoio em tela cheia ou janela arredondada, com a mesma cor da base;
#  - trocas só na tela (ex.: "pedófilo" -> "abusador"); a fala não muda.
#  - (23/11, bia02) configurável pelo JSON: comp.eventos, comp.gancho.ate_fala, estilo.gancho.l1/l2 (gancho só texto),
#    estilo.legenda.tipo = "karaoke" (frase inteira, palavra falada acende, palavra-tema coral sublinhada),
#    espaços de B-roll com ini/fim direto (broll_modo "espaco"). Sem essas chaves, faz igual ao bia01.
# Uso (da raiz): py -3.12 scripts/comp_bia.py <json do corte> <pasta do projeto em motion>
import json
import os
import re
import shutil
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CFG = json.load(open(sys.argv[1], encoding="utf-8"))
PROJ = os.path.join(sys.argv[2], CFG["id"])
MID = os.path.join(PROJ, "midia")
EST = CFG["estilo"]
COMP = CFG.get("comp", {})
DUR = CFG["base"]["duracao"]
SRC = os.path.join(MID, "fala_src.mp4")

# ---------- voz real: trechos de fala na linha emendada ----------
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", SRC, "-vn", "-af",
                    f"highpass=f=120,lowpass=f=4000,silencedetect=n={EST.get('pausas_db', -35)}dB:d=0.12", "-f", "null", "-"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
ss = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r.stderr)]
se = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r.stderr)]
sil = list(zip(ss, se + [DUR] * (len(ss) - len(se))))
fins = [b for a, b in sil]


def voz_entre(a, b):
    """intervalos com voz dentro de [a,b]"""
    out, cur = [], a
    for s0, s1 in sil:
        if s1 <= a or s0 >= b:
            continue
        if s0 > cur:
            out.append((cur, min(s0, b)))
        cur = max(cur, s1)
    if cur < b:
        out.append((cur, b))
    return out or [(a, b)]


# ---------- linhas presas na voz ----------
linhas = [[float(l[0]), l[1]] for l in CFG["linhas"]]
for l in linhas:
    perto = [f for f in fins if -0.9 <= f - l[0] <= 1.2]
    if perto:
        l[0] = min(perto, key=lambda f: abs(f - l[0]))
linhas.sort(key=lambda l: l[0])
trocas = EST.get("legenda", {}).get("trocas_na_tela", {})
palavras = []  # (t_ini, t_fim, palavra, fim_de_frase)
for i, (t0, tx) in enumerate(linhas):
    t1 = linhas[i + 1][0] if i + 1 < len(linhas) else DUR - 0.3
    ws = tx.split()
    if not ws:
        continue
    peso = [len(re.sub(r"\W", "", w)) + 1 + (1.5 if re.search(r"[.,!?;:]$", w) else 0) for w in ws]
    vz = voz_entre(t0, t1)
    tot_v = sum(b - a for a, b in vz)
    tot_p = sum(peso)

    def tempo(frac):
        alvo, acc = frac * tot_v, 0.0
        for a, b in vz:
            if acc + (b - a) >= alvo:
                return a + (alvo - acc)
            acc += b - a
        return vz[-1][1]
    acc = 0
    for w, p in zip(ws, peso):
        ta, acc = tempo(acc / tot_p), acc + p
        tb = tempo(acc / tot_p)
        palavras.append([round(ta, 2), round(tb, 2), w, bool(re.search(r"[.,!?;:]$", w))])


def tela(w):
    base = re.sub(r"[.,!?;:]+$", "", w)
    for k, v in trocas.items():
        base = re.sub(k, v, base, flags=re.I)
    return base.lower()


# ---------- blocos de legenda (1–3 palavras, quebra na pontuação) ----------
# marca-texto (v3, 19/11, "igual aos cortes da Livres"): palavra-chave entra sozinha na caixa coral,
# no máximo uma a cada 2,5 s; o resto em blocos de até 3 palavras na caixa creme.
CHAVES = {re.sub(r"\W", "", k.lower()) for k in EST.get("legenda", {}).get("palavras_chave", [])}
blocos, emph, cur, ult_k = [], [], [], -9.0


def fecha(e=False):
    global cur
    if cur:
        blocos.append(cur); emph.append(e); cur = []


for p in palavras:
    nu = re.sub(r"\W", "", tela(p[2]))
    if nu in CHAVES and p[0] - ult_k > 2.5:
        fecha(); cur = [p]; fecha(True); ult_k = p[0]
        continue
    cur.append(p)
    txt = " ".join(tela(x[2]) for x in cur)
    if p[3] or len(cur) >= 3 or len(txt) >= 17:
        fecha()
fecha()

# ---------- eventos (tempos na linha emendada) ----------
def acha(trecho, depois=0.0):
    """tempo da 1ª palavra de uma sequência"""
    alvo = [re.sub(r"\W", "", x.lower()) for x in trecho.split()]
    nus = [re.sub(r"\W", "", p[2].lower()) for p in palavras]
    for i in range(len(nus) - len(alvo) + 1):
        if nus[i:i + len(alvo)] == alvo and palavras[i][0] >= depois:
            return palavras[i][0]
    raise SystemExit(f"não achei na fala: {trecho}")


G_FIM = acha(COMP.get("gancho", {}).get("ate_fala", "Isso não significa")) - 0.08   # gancho até a 1ª frase acabar
EV = []  # (ini, fim, tipo, dados) — legenda some durante caixa/nome/frase-chave
if "eventos" in COMP:
    for e in COMP["eventos"]:
        t = acha(e["fala"])
        dd = EST["nome"] if e["tipo"] == "nome" else e.get("dados")
        EV.append((t, t + e.get("dur", 3.4), e["tipo"], dd))
else:  # bia01
    t3 = acha("três coisas")
    EV.append((t3, t3 + 2.3, "frase", EST["frase_chave"]["texto_proposto"]))
    for k, (frase, cx) in enumerate(zip(["A primeira característica", "A segunda característica", "A terceira característica"], EST["caixas_tema"])):
        t = acha(frase)
        EV.append((t, t + 3.6, "caixa", cx))
    tn = acha("como médica pediatra")
    EV.append((tn, tn + 3.4, "nome", EST["nome"]))
    tn2 = acha("Eu sou a doutora")
    EV.append((tn2, tn2 + 3.4, "nome", EST["nome"]))
BROLL = []
for b in COMP.get("broll", []):
    if "ini" in b:   # espaço com tempo direto (bia02)
        BROLL.append(dict(b)); continue
    t = acha(b["fala"]) + b.get("desloc", 0.0)
    BROLL.append({**b, "ini": round(t, 2), "fim": round(t + b["dur"], 2)})
G_SAI = 0.45  # saída suave do gancho (imagem sobe, ela ocupa a tela): corte seco reprovado em 19/11
esconde = [(a, b) for a, b, tp, _ in EV] + [(0, G_FIM + G_SAI * 0.7)]



def tam_caixa(l1, l2):
    """fonte da linha grande (máx. 112) e da pequena (máx. 66, até 80% da grande) cabendo em ~880 px de texto"""
    g = min(112, 880 / (0.47 * len(l2)))
    return round(min(66, 0.8 * g, 880 / (0.47 * len(l1)))), round(g)

# ---------- HTML ----------
os.makedirs(os.path.join(PROJ, "assets"), exist_ok=True)
for f in ["Outfit-VF.ttf", "Archivo-VF.ttf"]:
    shutil.copy(os.path.join(RAIZ, "fontes", f), os.path.join(PROJ, "assets", f))
shutil.copy(os.path.join(RAIZ, "motion", "previas_estilo", "assets", "gsap.min.js"), os.path.join(PROJ, "assets", "gsap.min.js"))
for f in ["hyperframes.json", "package.json"]:
    shutil.copy(os.path.join(RAIZ, "motion", "previas_estilo", f), os.path.join(PROJ, f))
json.dump({"id": CFG["id"], "name": CFG["titulo"]}, open(os.path.join(PROJ, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False)
os.makedirs(os.path.join(PROJ, "imagens"), exist_ok=True)

FILTRO = "saturate(0.72) contrast(1.06) brightness(0.93)"
LEG_Y = COMP.get("leg_y", 1150)      # legenda
CX_Y = COMP.get("caixa_y", LEG_Y)    # caixas das características, nome e frase-chave
ESPACO_TOPO = 850                    # gancho "espaco": área livre no alto (a caixa do gancho começa aqui)
h, js = [], []
h.append(f'<video id="base" class="clip" src="midia/base_v2.mp4" data-start="0" data-duration="{DUR}" data-has-audio="true"></video>')
# gancho: imagem em cima, caixa no meio (a base desce para a metade de baixo via GSAP)
g = COMP["gancho"]
G_DUR = G_FIM + G_SAI
if g.get("modo") == "espaco":
    # sem imagem de banco: área neutra no alto para o Matheus pôr a imagem dele no editor (v3, 19/11)
    h.append(f'<div id="gtop" class="clip espaco" data-start="0" data-duration="{G_DUR:.2f}"></div>')
else:
    nome_g = os.path.basename(g["arquivo"]); shutil.copy(os.path.join(RAIZ, g["arquivo"]), os.path.join(PROJ, "imagens", nome_g))
    h.append(f'<video id="gtop" class="clip" src="imagens/{nome_g}" data-start="0" data-duration="{G_DUR:.2f}" data-media-start="{g.get("ini", 0)}" muted data-volume="0"></video>')
if EST["gancho"].get("l1"):   # gancho só texto (bia02): linha fina branca + linha grande coral
    l1, l2 = EST["gancho"]["l1"], EST["gancho"]["l2"]
    g2 = round(min(128, 900 / (0.47 * len(l2))))
    h.append(f'<div id="gcx" class="clip gtxt" data-start="0" data-duration="{G_DUR:.2f}" style="top:{COMP.get("gancho_y", 770)}px"><p class="g1">{l1}</p><p class="g2 cond" style="font-size:{g2}px">{l2}</p></div>')
else:
    l1, l2 = EST["gancho"]["texto_proposto"]
    f1, f2 = tam_caixa(l1, l2)
    h.append(f'<div id="gcx" class="clip caixa" data-start="0" data-duration="{G_DUR:.2f}" style="top:{960 - 110}px"><p class="l1 cond" style="font-size:{f1}px">{l1}</p><p class="l2 cond" style="font-size:{f2}px">{l2}</p></div>')
# tela dividida só com transform (top/height engasgam no render quadro a quadro): a base inteira desce
# 960 - 0,26*(1920-960) = 710 px (mesmo recorte do antigo top:960/height:960 com object-position 26%)
js.append('tl.set("#base", {y: 710}, 0);')
# saída: a imagem de cima e a caixa sobem juntas e a base sobe até a tela cheia (um movimento só)
js.append(f'tl.to("#base", {{y: 0, duration: {G_SAI}, ease: "power3.inOut"}}, {G_FIM:.2f});')
js.append(f'tl.to("#gtop", {{y: -960, duration: {G_SAI}, ease: "power3.inOut"}}, {G_FIM:.2f});')
js.append(f'tl.to("#gcx", {{y: -960, opacity: 0, duration: {G_SAI}, ease: "power3.inOut"}}, {G_FIM:.2f});')
js.append('tl.fromTo("#gcx", {scale: .86, opacity: 0}, {scale: 1, opacity: 1, duration: .28, ease: "back.out(2)"}, 0.05);')
# imagens de apoio ("espaco": não entram; os tempos vão para comp_info.json para o Matheus encaixar as dele)
for i, b in enumerate(BROLL):
    if COMP.get("broll_modo") == "espaco":
        continue
    nm = os.path.basename(b["arquivo"]); shutil.copy(os.path.join(RAIZ, b["arquivo"]), os.path.join(PROJ, "imagens", nm))
    d = b["fim"] - b["ini"]
    cls = "broll cheia" if b["tipo"] == "cheia" else "broll janela"
    h.append(f'<video id="b{i}" class="clip {cls}" src="imagens/{nm}" data-start="{b["ini"]}" data-duration="{d:.2f}" data-media-start="{b.get("media_ini", 0)}" muted data-volume="0"></video>')
    if b["tipo"] == "cheia":
        js.append(f'tl.fromTo("#b{i}", {{scale: 1.12}}, {{scale: 1.0, duration: {d:.2f}, ease: "none"}}, {b["ini"]});')
    else:
        js.append(f'tl.fromTo("#b{i}", {{y: 140, opacity: 0, filter: "blur(12px)"}}, {{y: 0, opacity: 1, filter: "blur(0px)", duration: .32, ease: "power3.out"}}, {b["ini"]});')
        js.append(f'tl.to("#b{i}", {{y: 120, opacity: 0, filter: "blur(10px)", duration: .25, ease: "power2.in"}}, {b["fim"] - 0.25:.2f});')
# legenda
KARAOKE = EST.get("legenda", {}).get("tipo") == "karaoke"
if KARAOKE:
    # frase inteira apagada; cada palavra acende quando é falada; palavra-tema coral com sublinhado (bia02, 23/11)
    frases, cur = [], []
    for p in palavras:
        cur.append(p)
        txt = " ".join(tela(x[2]) for x in cur)
        if re.search(r"[.?!]$", p[2]) or (p[3] and len(cur) >= 4) or len(cur) >= EST["legenda"].get("max_palavras", 7) or len(txt) >= EST["legenda"].get("max_letras", 38):
            frases.append(cur); cur = []
    if cur:
        frases.append(cur)
    blocos = []
    for i, fr in enumerate(frases):
        a = max(0.0, fr[0][0] - 0.08)
        b = min(frases[i + 1][0][0] - 0.08 if i + 1 < len(frases) else DUR, fr[-1][1] + 0.9)
        if any(x0 - 0.05 <= a < x1 for x0, x1 in esconde):
            continue
        for x0, x1 in esconde:
            if a < x0 < b:
                b = x0
        if b - a < 0.25:
            continue
        sp = []
        for j, (ta, tb, w, _) in enumerate(fr):
            tw = tela(w); kk = re.sub(r"\W", "", tw) in CHAVES
            sp.append(f'<span id="k{i}_{j}" class="kw{" tema" if kk else ""}">{tw}{"<i></i>" if kk else ""}</span>')
            js.append(f'tl.to("#k{i}_{j}", {{color: "{"#E0603A" if kk else "#F6E3CF"}", duration: .1}}, {ta:.2f});')
            if kk:
                js.append(f'tl.fromTo("#k{i}_{j} i", {{scaleX: 0}}, {{scaleX: 1, duration: .28, ease: "power2.out"}}, {ta + 0.04:.2f});')
        h.append(f'<div id="kf{i}" class="clip kara" data-start="{a:.2f}" data-duration="{b - a:.2f}" style="top:{LEG_Y}px"><p>{" ".join(sp)}</p></div>')
        js.append(f'tl.fromTo("#kf{i} p", {{opacity: 0, y: 12}}, {{opacity: 1, y: 0, duration: .2, ease: "power2.out"}}, {a:.2f});')
        blocos.append(fr)
for i, bl in ([] if KARAOKE else enumerate(blocos)):
    a = bl[0][0]
    b = blocos[i + 1][0][0] if i + 1 < len(blocos) else min(bl[-1][1] + 0.4, DUR)
    b = min(b, bl[-1][1] + 0.6)
    if any(x0 - 0.05 <= a < x1 for x0, x1 in esconde):
        continue
    for x0, x1 in esconde:
        if a < x0 < b:
            b = x0
    if b - a < 0.12:
        continue
    jan = COMP.get("broll_modo") != "espaco" and any(br["tipo"] == "janela" and br["ini"] <= a < br["fim"] for br in BROLL)
    y = LEG_Y - 110 if jan else LEG_Y
    txt = " ".join(tela(x[2]) for x in bl)
    if emph[i]:
        h.append(f'<div id="l{i}" class="clip leg emph" data-start="{a:.2f}" data-duration="{b - a:.2f}" style="top:{y - 8}px"><p class="cond">{txt}</p></div>')
        js.append(f'tl.fromTo("#l{i} p", {{scale: .45, rotation: -4, opacity: 0}}, {{scale: 1, rotation: 0, opacity: 1, duration: .24, ease: "back.out(3)"}}, {a:.2f});')
    else:
        h.append(f'<div id="l{i}" class="clip leg" data-start="{a:.2f}" data-duration="{b - a:.2f}" style="top:{y}px"><p>{txt}</p></div>')
        js.append(f'tl.fromTo("#l{i} p", {{scale: .72, y: 14, opacity: 0}}, {{scale: 1, y: 0, opacity: 1, duration: .16, ease: "back.out(2.6)"}}, {a:.2f});')
# frase-chave, caixas e nome
for k, (a, b, tp, dd) in enumerate(EV):
    d = b - a
    if tp == "frase":
        h.append(f'<div id="e{k}" class="clip frase" data-start="{a:.2f}" data-duration="{d:.2f}" style="top:{CX_Y - 40}px"><p>{dd}</p></div>')
        js.append(f'tl.fromTo("#e{k} p", {{opacity: 0, scale: 1.15}}, {{opacity: 1, scale: 1, duration: .45, ease: "power2.out"}}, {a:.2f});')
    elif tp == "caixa":
        f1, f2 = tam_caixa(dd["l1"], dd["l2"])
        h.append(f'<div id="e{k}" class="clip caixa" data-start="{a:.2f}" data-duration="{d:.2f}" style="top:{CX_Y}px"><p class="l1 cond" style="font-size:{f1}px">{dd["l1"]}</p><p class="l2 cond" style="font-size:{f2}px">{dd["l2"]}</p></div>')
        js.append(f'tl.fromTo("#e{k} .l1", {{scaleX: 0, opacity: 0}}, {{scaleX: 1, opacity: 1, duration: .22, ease: "power3.out"}}, {a:.2f});')
        js.append(f'tl.fromTo("#e{k} .l2", {{y: 30, opacity: 0}}, {{y: 0, opacity: 1, duration: .26, ease: "back.out(2)"}}, {a + 0.12:.2f});')
    else:
        h.append(f'<div id="e{k}" class="clip nome" data-start="{a:.2f}" data-duration="{d:.2f}" style="top:{CX_Y - 20}px"><p class="n0">{dd["l0"]}</p><p class="n1">{dd["l1"]}</p><p class="n2">{dd["l2"]}</p></div>')
        js.append(f'tl.fromTo("#e{k} p", {{opacity: 0, x: -30}}, {{opacity: 1, x: 0, duration: .3, stagger: .08, ease: "power3.out"}}, {a:.2f});')

CSS = f"""
@font-face {{ font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }}
@font-face {{ font-family: "Archivo"; src: url("assets/Archivo-VF.ttf") format("truetype"); font-weight: 100 900; font-stretch: 62% 125%; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
#root {{ position: relative; width: 100%; height: 100%; color: #fff; overflow: hidden; }}
#base {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; object-position: 50% 26%; }}
#gtop {{ position: absolute; left: 0; top: 0; width: 1080px; height: 960px; object-fit: cover; filter: {FILTRO}; }}
.broll {{ object-fit: cover; filter: {FILTRO}; }}
.broll.cheia {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
.broll.janela {{ position: absolute; left: 110px; width: 860px; top: {CX_Y + 30}px; height: 600px; border-radius: 44px; overflow: hidden;
  box-shadow: 0 24px 60px rgba(0,0,0,.55); }}
.cond {{ font-family: "Archivo"; font-stretch: 62%; font-weight: 900; text-transform: uppercase; }}
.caixa {{ position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; z-index: 5; }}
.caixa p {{ padding: 6px 30px 10px; line-height: 1; white-space: nowrap; }}
.caixa .l1 {{ background: #E0603A; color: #F6E3CF; font-size: 66px; transform-origin: 50% 50%; }}
.caixa .l2 {{ background: #F6E3CF; color: #E0603A; font-size: 112px; margin-top: -2px; }}
#gtop.espaco {{ background: #24201E; }}
/* legenda marca-texto (v3): caixa creme com texto coral; palavra-chave sozinha em caixa coral com texto creme */
.leg {{ position: absolute; left: 60px; right: 60px; display: flex; justify-content: center; z-index: 6; }}
.leg p {{ font: 700 50px/1.1 "Outfit"; color: #D2522D; background: #F6E3CF; padding: 7px 22px 10px; border-radius: 12px;
  white-space: nowrap; box-shadow: 0 6px 22px rgba(0,0,0,.35); transform-origin: 50% 60%; }}
.leg.emph p {{ font-size: 72px; line-height: 1; color: #F6E3CF; background: #E0603A; padding: 8px 26px 10px; }}
.gtxt {{ position: absolute; left: 60px; right: 60px; display: flex; flex-direction: column; align-items: center; text-align: center; z-index: 5; }}
.gtxt .g1 {{ font: 300 56px "Outfit"; text-shadow: 0 2px 14px rgba(0,0,0,.7); }}
.gtxt .g2 {{ color: #E0603A; line-height: .92; margin-top: 4px; white-space: nowrap; text-shadow: 0 4px 24px rgba(0,0,0,.5); }}
.kara {{ position: absolute; left: 70px; right: 70px; display: flex; justify-content: center; z-index: 6; }}
.kara p {{ font: 700 60px/1.2 "Outfit"; text-align: center; text-wrap: balance; text-shadow: 0 2px 14px rgba(0,0,0,.65); }}
.kara .kw {{ color: rgba(246,227,207,.42); position: relative; display: inline-block; }}
.kara .kw i {{ position: absolute; left: 0; right: 0; bottom: -2px; height: 8px; border-radius: 4px; background: #E0603A; transform-origin: left center; transform: scaleX(0); }}
.frase {{ position: absolute; left: 40px; right: 40px; text-align: center; z-index: 6; }}
.frase p {{ font: 300 96px/1.05 "Outfit"; text-transform: uppercase; text-shadow: 0 4px 24px rgba(0,0,0,.75); white-space: nowrap; }}
.nome {{ position: absolute; left: 90px; z-index: 6; text-shadow: 0 3px 16px rgba(0,0,0,.75); }}
.nome .n0 {{ font: 700 34px "Outfit"; margin-bottom: -10px; }}
.nome .n1 {{ font: 600 104px/1.05 "Outfit"; color: #E0603A; letter-spacing: -.02em; }}
.nome .n2 {{ font: 700 25px "Outfit"; letter-spacing: .06em; }}
"""
html = f"""<!doctype html>
<!-- HTML (HyperFrames): composição gerada por scripts/comp_bia.py — não editar à mão -->
<html lang="pt-BR"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join(h)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
{chr(10).join(js)}
tl.set({{}}, {{}}, {DUR});
</script></body></html>"""
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(html)
info = {"gancho_fim": round(G_FIM, 2), "eventos": [(round(a, 2), tp) for a, b, tp, _ in EV],
        "broll": [(b["ini"], b["fim"], b["tipo"], os.path.basename(b.get("arquivo", "espaço"))) for b in BROLL], "blocos_legenda": len(blocos)}
json.dump(info, open(os.path.join(PROJ, "comp_info.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(info, ensure_ascii=False))
