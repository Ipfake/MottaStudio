# Propósito: carrossel "É novo aqui na Livres?" v2 — CARROSSEL CONTÍNUO (panorama 7 x 1080 = 7560 x 1350 cortado
# em 7 slides). A v1 ficou "feia e simples". Aqui: uma linha vermelha atravessa todos os slides como um caminho
# (chegada -> acolhida -> família -> história -> fé -> próximo passo -> encontro); fotos, selo e ingresso
# atravessam as divisas dos slides; colagem com fita, molduras variadas (arco, círculo, polaroide, mosaico),
# rabiscos à mão, marca-texto, textura de papel. Fotos reais da Livres (export do Facebook) com filtro de filme.
# Uso: python posts_novo2.py <raiz_projeto> <pasta_saida> <fb_sel.json>
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, OUT, SEL = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
SW, H, N = 1080, 1350, 7
W = SW * N
OFF, PAPEL, AZUL_ESC, AZUL, AZUL_CLARO, VERM, CINZA, BRANCO = ((242, 239, 234), (246, 243, 237), (11, 31, 58), (30, 77, 140),
                                                                 (205, 220, 241), (219, 0, 0), (80, 88, 102), (255, 255, 255))
F = os.path.join(RAIZ, "fontes")
FB = os.path.join(RAIZ, "membros da livres", "facebook-umaigrejabiblica-11_11_2026-G5xAbWxJ",
                  "this_profile's_activity_across_facebook", "posts", "media")
FOTOS = {int(k): os.path.join(FB, v) for k, v in json.load(open(SEL)).items()}
TEL = {"pastores": "(24) 98882-6319", "silas": "(24) 99250-4463", "laura": "(24) 99242-0091"}   # confirmados em 11/11


def X(n, x):
    return (n - 1) * SW + x


def outfit(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def filtro(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = 0.05 + a * 0.93
    a[..., 0] *= 1.04; a[..., 2] *= 0.95
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * 0.92
    a = np.clip(a, 0, 1) ** 0.94
    a += np.random.default_rng(2).normal(0, 0.02, a.shape[:2] + (1,))
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))


def cobre(im, w, h, cx=0.5, cy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x = int(min(max(im.width * cx - w / 2, 0), im.width - w)); y = int(min(max(im.height * cy - h / 2, 0), im.height - h))
    return im.crop((x, y, x + w, y + h))


# recortes prévios: tira do quadro quem não pode aparecer (foto 88: a jovem de verde à direita, vetada em 11/11)
PRECORTE = {88: (0, 200, 1264, 832)}


def foto(k, w, h, cx=0.5, cy=0.5):
    im = Image.open(FOTOS[k]).convert("RGB")
    if k in PRECORTE:
        im = im.crop(PRECORTE[k])
    return filtro(cobre(im, w, h, cx, cy))


def mascara(w, h, forma, r=36):
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    if forma == "arco":
        d.ellipse([0, 0, w, w], fill=255); d.rectangle([0, w // 2, w, h], fill=255)
    elif forma == "circulo":
        d.ellipse([0, 0, w - 1, h - 1], fill=255)
    else:
        d.rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    return m


def com_sombra(img, raio=18, desloc=(0, 14), op=70):
    """Devolve RGBA maior com sombra suave embaixo."""
    pad = raio * 3
    s = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    a = img.getchannel("A")
    sh = Image.new("RGBA", img.size, AZUL_ESC + (0,)); sh.putalpha(a.point(lambda v: v * op // 255))
    s.paste(sh, (pad + desloc[0], pad + desloc[1]), sh)
    s = s.filter(ImageFilter.GaussianBlur(raio))
    s.paste(img, (pad, pad), img)
    return s, pad


def colar(cv, img, cx, cy, ang=0, sombra=True):
    """Cola RGBA centralizado em (cx, cy), girado, com sombra."""
    if sombra:
        img, _ = com_sombra(img)
    if ang:
        img = img.rotate(ang, resample=Image.BICUBIC, expand=True)
    cv.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def moldura(k, w, h, forma="ret", cx=0.5, cy=0.5, borda=0, r=36):
    ph = foto(k, w, h, cx, cy).convert("RGBA")
    ph.putalpha(mascara(w, h, forma, r))
    if not borda:
        return ph
    b = Image.new("RGBA", (w + 2 * borda, h + 2 * borda), (0, 0, 0, 0))
    b.paste(Image.new("RGBA", b.size, BRANCO + (255,)), (0, 0), mascara(b.width, b.height, forma, r + borda))
    b.alpha_composite(ph, (borda, borda))
    return b


def polaroid(k, w, h, legenda=None, cx=0.5, cy=0.5):
    bd = 20
    p = Image.new("RGBA", (w + 2 * bd, h + bd + 74), BRANCO + (255,))
    p.paste(foto(k, w, h, cx, cy), (bd, bd))
    if legenda:
        ImageDraw.Draw(p).text((p.width // 2, h + bd + 14), legenda, font=fr(36, 500), fill=AZUL_ESC, anchor="ma")
    return p


def fita(cv, cx, cy, ang, w=170, h=46, cor=(205, 220, 241, 200)):
    t = Image.new("RGBA", (w, h), cor)
    d = ImageDraw.Draw(t)
    for x in range(0, w, 8):                    # bordas serrilhadas
        d.polygon([(x, 0), (x + 4, 5), (x + 8, 0)], fill=(0, 0, 0, 0)); d.polygon([(x, h), (x + 4, h - 5), (x + 8, h)], fill=(0, 0, 0, 0))
    t = t.rotate(ang, resample=Image.BICUBIC, expand=True)
    cv.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))


def bez(pts, n=60):
    """Curva suave (Catmull-Rom) passando pelos pontos."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, (P[i - 1], P[i], P[i + 1], P[i + 2]))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
    out.append(tuple(pts[-1]))
    return out


def traco(d, pts, cor, larg):
    d.line(pts, fill=cor, width=larg, joint="curve")
    r = larg / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor)


def seta(d, pts, cor, larg=6, ponta=26):
    traco(d, pts, cor, larg)
    (x1, y1), (x0, y0) = pts[-1], pts[-6]
    a = math.atan2(y1 - y0, x1 - x0)
    for s in (2.6, -2.6):
        d.line([(x1, y1), (x1 + ponta * math.cos(a + s), y1 + ponta * math.sin(a + s))], fill=cor, width=larg)


def sublinha(d, x0, x1, y, cor=VERM, larg=9):
    """Sublinhado à mão (onda leve)."""
    pts = [(x, y + 6 * math.sin((x - x0) / 38)) for x in np.linspace(x0, x1, 40)]
    traco(d, pts, cor, larg)


def circulo_mao(d, cx, cy, rx, ry, cor=VERM, larg=7):
    pts = [(cx + rx * (1 + 0.04 * math.sin(3 * t)) * math.cos(t), cy + ry * (1 + 0.05 * math.cos(2 * t)) * math.sin(t))
           for t in np.linspace(-0.4, 2 * math.pi + 0.35, 90)]
    traco(d, pts, cor, larg)


def quebra(d, txt, f, larg):
    linhas, cur = [], ""
    for p in txt.split():
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= larg: cur = t
        else: linhas.append(cur); cur = p
    if cur: linhas.append(cur)
    return linhas


def texto(d, xy, txt, f, larg, cor, entre=1.3):
    x, y = xy
    for ln in quebra(d, txt, f, larg):
        d.text((x, y), ln, font=f, fill=cor); y += int(f.size * entre)
    return y


def selo(raio, ang):
    tam = raio * 2 + 30; s = Image.new("RGBA", (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(s); c = tam / 2
    d.ellipse([15, 15, tam - 15, tam - 15], fill=VERM + (255,))
    d.ellipse([15 + raio * 0.36, 15 + raio * 0.36, tam - 15 - raio * 0.36, tam - 15 - raio * 0.36], outline=BRANCO + (255,), width=3)
    txt = "BEM-VINDO · BEM-VINDA · "; f = outfit(int(raio * 0.19), 700)
    for i, ch in enumerate(txt):
        a = 2 * math.pi * i / len(txt) - math.pi / 2
        le = Image.new("RGBA", (60, 60), (0, 0, 0, 0)); ImageDraw.Draw(le).text((30, 30), ch, font=f, fill=BRANCO, anchor="mm")
        le = le.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        s.alpha_composite(le, (int(c + raio * 0.8 * math.cos(a) - 30), int(c + raio * 0.8 * math.sin(a) - 30)))
    d.text((c, c + 2), "olá!", font=fr(int(raio * 0.42), 600), fill=BRANCO, anchor="mm")
    return s.rotate(ang, resample=Image.BICUBIC)


def ingresso(w, h):
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=PAPEL + (255,))
    cx = int(w * 0.72)
    for cy in (0, h):
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(0, 0, 0, 0))
    for y in range(34, h - 34, 20):
        d.line([(cx, y), (cx, y + 10)], fill=CINZA, width=3)
    d.text((40, 32), "CONVITE", font=outfit(20, 800), fill=VERM)
    d.text((38, 60), "RESERVADO", font=outfit(52, 900), fill=AZUL_ESC)
    d.text((40, 118), "pra você", font=fr(52, 600), fill=VERM)
    d.text((40, h - 40), "LUGAR: AO LADO DA GENTE", font=outfit(18, 600), fill=CINZA)
    canh = Image.new("RGBA", (h - 40, 60), (0, 0, 0, 0))
    ImageDraw.Draw(canh).text(((h - 40) // 2, 30), "LIVRES · 8.36", font=outfit(24, 800), fill=AZUL, anchor="mm")
    canh = canh.rotate(90, expand=True); t.alpha_composite(canh, (cx + (w - cx - canh.width) // 2, 20))
    return t


def logo(cor, tam):
    lg = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
    lum = lg.convert("L"); alfa = Image.composite(lum, Image.new("L", lg.size, 0), lg.getchannel("A"))
    o = Image.new("RGBA", lg.size, cor + (255,)); o.putalpha(alfa); o.thumbnail((tam, tam), Image.LANCZOS); return o


# ================= fundo: papel com grão + manchas azuis suaves =================
rng = np.random.default_rng(5)
base = np.ones((H, W, 3), np.float32) * np.array(PAPEL, np.float32)
gr = rng.normal(0, 4.5, (H, W, 1)).astype(np.float32)
manchas = Image.fromarray((rng.random((H // 30, W // 30)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
base += gr + (np.asarray(manchas, np.float32)[..., None] / 255 - 0.5) * 6
cv = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(cv)

# painéis de cor que atravessam as divisas (indicam que tem mais do lado)
d.rounded_rectangle([X(3, -110), 0, X(4, 120), H], 70, fill=AZUL)                 # bloco azul: slide 3 (e bordas do 2 e 4)
d.rounded_rectangle([X(5, -60), 40, X(6, 40), H - 40], 70, fill=AZUL_CLARO)        # azul-claro: slide 5

# ================= o caminho (linha vermelha contínua) =================
cam = [(X(1, 60), 1288), (X(1, 520), 1300), (X(1, 1000), 1282), (X(2, 400), 1300), (X(2, 900), 1286), (X(3, 300), 1300),
       (X(3, 900), 1290), (X(4, 160), 1240), (X(4, 200), 900), (X(4, 200), 440), (X(4, 330), 385), (X(4, 1000), 388), (X(4, 1062), 700), (X(4, 1060), 1180),
       (X(5, 400), 1305), (X(5, 1000), 1300), (X(6, 300), 1296), (X(6, 760), 1250), (X(6, 870), 1130), (X(6, 1000), 1010),
       (X(7, 200), 1290), (X(7, 700), 1300), (X(7, 1000), 1296)]
traco(d, bez(cam), VERM, 9)
for xs in (X(1, 760), X(2, 650), X(3, 640), X(5, 700), X(7, 450)):              # setinhas de sentido no caminho
    y = 1293
    d.line([(xs - 10, y - 14), (xs + 6, y), (xs - 10, y + 14)], fill=VERM, width=7)

# ================= slide 1: chegada =================
lg = logo(AZUL_ESC, 54); cv.alpha_composite(lg, (X(1, 70), 64))
d.text((X(1, 136), 76), "IGREJA LIVRES EM CRISTO", font=outfit(22, 700), fill=AZUL_ESC)
arco = moldura(8, 470, 820, "arco", 0.5, 0.40, borda=14)
colar(cv, arco, X(1, 790), 600, 0)
d = ImageDraw.Draw(cv)
d.text((X(1, 66), 270), "É novo", font=outfit(128, 900), fill=AZUL_ESC)
d.text((X(1, 66), 400), "aqui na", font=outfit(128, 900), fill=AZUL_ESC)
d.text((X(1, 70), 540), "Livres?", font=fr(150, 600), fill=AZUL)
circulo_mao(d, X(1, 310), 642, 270, 108)
texto(d, (X(1, 70), 1050), "Talvez você já tenha participado de alguns cultos, mas ainda não conseguiu criar vínculos por aqui.",
      outfit(36, 400), 900, CINZA)
s = selo(118, -10); cv.alpha_composite(s, (X(1, 430), 760))
d = ImageDraw.Draw(cv)
# pino "você está aqui" no começo do caminho
px, py = X(1, 60), 1270
d.ellipse([px - 26, py - 70, px + 26, py - 18], fill=VERM); d.polygon([(px - 22, py - 36), (px + 22, py - 36), (px, py)], fill=VERM)
d.ellipse([px - 10, py - 54, px + 10, py - 34], fill=PAPEL)
d.text((px + 40, py - 66), "você está aqui", font=fr(30, 500), fill=VERM)
# polaroide que atravessa para o slide 2 (abraço)
pol = polaroid(53, 360, 300, "acolhida", 0.5, 0.40)
colar(cv, pol, X(2, 90), 300, -6)
fita(cv, X(2, 90), 132, 4)

# ================= slide 2: ninguém caminha sozinho =================
d = ImageDraw.Draw(cv)
grande = moldura(37, 560, 420, "ret", 0.5, 0.35, borda=0, r=40)
colar(cv, grande, X(2, 700), 375, 3)
fita(cv, X(2, 450), 190, -32, w=150)
circ = moldura(9, 340, 340, "circulo", 0.5, 0.27, borda=12)
colar(cv, circ, X(2, 330), 730, 0)
pol2 = polaroid(22, 300, 250, "cuidado", 0.5, 0.36)
colar(cv, pol2, X(2, 790), 760, 7)
fita(cv, X(2, 800), 600, -8, w=140)
d = ImageDraw.Draw(cv)
seta(d, bez([(X(2, 500), 640), (X(2, 560), 590), (X(2, 620), 620)], 20), AZUL, 5, 20)
d.text((X(2, 66), 935), "Aqui, ninguém caminha", font=outfit(74, 900), fill=AZUL_ESC)
d.text((X(2, 66), 1010), "sozinho.", font=fr(122, 600), fill=AZUL)
sublinha(d, X(2, 74), X(2, 480), 1150)
texto(d, (X(2, 520), 1040), "Na Livres, você encontra gente que vai te receber, caminhar com você e te ajudar a se sentir em casa.",
      outfit(31, 400), 400, CINZA, 1.28)

# ================= slide 3: sua história tem lugar (bloco azul) =================
for i, ln in enumerate(["SUA HISTÓRIA", "TAMBÉM TEM", "LUGAR AQUI!"]):
    d.text((X(3, 66), 80 + i * 108), ln, font=outfit(112, 900), fill=OFF)
d.text((X(3, 70), 420), "Cada pessoa chega de um jeito,", font=fr(46, 500), fill=AZUL_CLARO)
d.text((X(3, 70), 476), "e todo mundo é bem-vindo.", font=fr(46, 500), fill=AZUL_CLARO)
m1 = moldura(112, 400, 470, "ret", 0.5, 0.33, r=30); colar(cv, m1, X(3, 270), 800, 0, sombra=False)
m2 = moldura(183, 380, 225, "ret", 0.55, 0.33, r=30); colar(cv, m2, X(3, 680), 682, 0, sombra=False)
# (3º espaço do mosaico fica para o ingresso, sem cobrir rostos)
d = ImageDraw.Draw(cv)
texto(d, (X(3, 70), 1080), "Aqui você vai encontrar gente disposta a ouvir, a servir junto e a te receber como parte da família!",
      outfit(34, 400), 920, OFF, 1.28)
tk = ingresso(520, 240)
colar(cv, tk, X(3, 745), 920, -7)

# ================= slide 4: quem somos (o caminho vira linha do tempo) =================
d = ImageDraw.Draw(cv)
d.rectangle([X(4, 300), 98, X(4, 336), 104], fill=VERM)
d.text((X(4, 350), 84), "QUEM SOMOS", font=outfit(30, 800), fill=AZUL_ESC)
d.text((X(4, 296), 128), "Somos uma", font=outfit(86, 900), fill=AZUL_ESC)
d.text((X(4, 296), 218), "Igreja Batista.", font=fr(100, 600), fill=AZUL)
marcos = [(470, "SÉCULO XVI", "Cristãos desejavam voltar ao Novo Testamento em sua forma mais pura."),
          (640, "1612 · LONDRES", "Surgiu a primeira Igreja Batista."),
          (790, "1889 · SALVADOR", "A primeira Igreja Batista no Brasil.")]
for y, tit, txt in marcos:
    xx = X(4, 200)
    d.ellipse([xx - 20, y - 20, xx + 20, y + 20], fill=VERM); d.ellipse([xx - 9, y - 9, xx + 9, y + 9], fill=PAPEL)
    d.text((X(4, 250), y - 26), tit, font=outfit(36, 800), fill=AZUL_ESC)
    texto(d, (X(4, 250), y + 20), txt, outfit(29, 400), 470, CINZA, 1.22)
bib = moldura(70, 300, 300, "circulo", 0.55, 0.55, borda=12)
colar(cv, bib, X(4, 880), 600, 0)
d = ImageDraw.Draw(cv)
d.text((X(4, 790), 770), "a Palavra", font=fr(34, 500), fill=AZUL)
seta(d, bez([(X(4, 800), 800), (X(4, 780), 760), (X(4, 790), 740)], 12), AZUL, 4, 14)
caixa = Image.new("RGBA", (780, 330), AZUL_ESC + (255,)); caixa.putalpha(mascara(780, 330, "ret", 36))
colar(cv, caixa, X(4, 300 + 390), 1060, 0)
d = ImageDraw.Draw(cv)
d.text((X(4, 340), 922), "Cremos", font=fr(52, 600), fill=AZUL_CLARO)
texto(d, (X(4, 340), 990), "na Bíblia como autoridade final de fé e prática, na salvação pela graça mediante a fé, no batismo, por imersão, e na liberdade de consciência e de culto.",
      outfit(29, 400), 700, OFF, 1.28)

# ================= slide 5: no que cremos (folha presa com fita) =================
folha = Image.new("RGBA", (930, 1180), BRANCO + (255,)); df = ImageDraw.Draw(folha)
for y in range(200, 1180, 2):
    pass
df.text((56, 50), "No que", font=outfit(78, 900), fill=AZUL_ESC)
df.text((345, 34), "cremos", font=fr(98, 600), fill=AZUL)
sublinha(df, 350, 640, 160, VERM, 7)
itens = [("Cremos em um só Deus", "Dt 6.4"), ("Jesus Cristo é o Filho de Deus", "Mt 16.16"),
         ("O Espírito Santo é a Terceira Pessoa da Trindade", "Mt 28.19"),
         ("A Bíblia é a Palavra de Deus, inerrante e infalível", "Jo 10.35"),
         ("A Bíblia é a única regra de fé e prática", "2Tm 3.16"), ("Salvação pela fé somente", "Ef 2.8-10"),
         ("Separação entre Igreja e Estado, com independência da igreja", "Mt 22.21"),
         ("Cooperação entre as igrejas para a expansão do Reino de Deus", "1Co 16.1-4"),
         ("Batismo por imersão, ministrado somente aos que creem", "At 8.36-39"),
         ("Rejeição do batismo infantil", "Mt 28.19"),
         ("Batismo e Ceia do Senhor como símbolos de verdades espirituais, e não como sacramentos", "Rm 6.4; 1Co 11.24-25")]
y = 214; ft = outfit(29, 500)
for i, (t, r) in enumerate(itens):
    df.text((56, y), f"{i + 1:02d}", font=outfit(28, 800), fill=VERM)
    ls = quebra(df, t, ft, 560)
    for k, ln in enumerate(ls):
        df.text((112, y + k * 35), ln, font=ft, fill=AZUL_ESC)
    rr = quebra(df, r, outfit(21, 700), 170)
    for k, ln in enumerate(rr):
        df.text((874, y + 4 + k * 26), ln, font=outfit(21, 700), fill=AZUL, anchor="ra")
    y += 35 * max(len(ls), len(rr)) + 26
    if i < len(itens) - 1:
        df.line([(112, y - 13), (874, y - 13)], fill=(222, 228, 238), width=2)
colar(cv, folha, X(5, 540), 690, -1.5)
fita(cv, X(5, 300), 100, -14, w=190); fita(cv, X(5, 790), 96, 12, w=190)

# ================= slide 6: próximo passo =================
d = ImageDraw.Draw(cv)
enc = moldura(40, 940, 470, "ret", 0.5, 0.27, r=40)
colar(cv, enc, X(6, 540), 345, -1.5)
pill = Image.new("RGBA", (300, 70), VERM + (255,)); pill.putalpha(mascara(300, 70, "ret", 35))
ImageDraw.Draw(pill).text((150, 35), "INTEGRAÇÃO", font=outfit(30, 800), fill=BRANCO, anchor="mm")
colar(cv, pill, X(6, 860), 565, 4)
d = ImageDraw.Draw(cv)
d.text((X(6, 66), 590), "Que tal dar o", font=outfit(80, 900), fill=AZUL_ESC)
d.text((X(6, 66), 672), "próximo passo", font=fr(112, 600), fill=AZUL)
d.text((X(6, 66), 800), "com a gente?", font=outfit(80, 900), fill=AZUL_ESC)
texto(d, (X(6, 70), 930), "A Integração é um encontro para você conhecer a nossa história, se aproximar das pessoas e descobrir como pode viver o propósito que Deus tem para você aqui na Livres.",
      outfit(31, 400), 600, CINZA, 1.28)
# degraus que o caminho sobe
for k in range(4):
    x0 = X(6, 700) + k * 90; topo = 1240 - (k + 1) * 70
    d.rounded_rectangle([x0, topo, x0 + 84, 1240], 12, fill=[AZUL_CLARO, (150, 180, 222), (70, 118, 186), AZUL][k])

# ================= slide 7: encontro =================
d = ImageDraw.Draw(cv)
texto(d, (X(7, 70), 128), "Se você chegou recentemente na Livres em Cristo e quer nos conhecer melhor,", outfit(36, 500), 920, AZUL_ESC, 1.25)
d.text((X(7, 70), 228), "temos um lugar", font=fr(76, 600), fill=AZUL)
d.text((X(7, 70), 310), "esperando por você!", font=fr(76, 600), fill=AZUL)
sublinha(d, X(7, 80), X(7, 700), 414)
chips = [("QUINTA", "19h30", "Culto", AZUL), ("DOMINGO", "18h", "Culto", AZUL), ("TERÇA", "19h30", "Sala de oração", AZUL_ESC)]
cw = 293
for i, (dia, hora, tipo, cor) in enumerate(chips):
    t = Image.new("RGBA", (cw, 160), cor + (255,)); t.putalpha(mascara(cw, 160, "ret", 28)); dt = ImageDraw.Draw(t)
    dt.text((26, 20), dia, font=outfit(24, 800), fill=AZUL_CLARO); dt.text((24, 50), hora, font=outfit(56, 900), fill=OFF)
    dt.text((26, 118), tipo, font=outfit(22, 500), fill=AZUL_CLARO)
    colar(cv, t, X(7, 70 + cw / 2 + i * (cw + 20)), 540, [-2, 1.5, -1][i])


def cartao(img_path, crop, titulo, nomes, contatos):
    c = Image.new("RGBA", (450, 570), BRANCO + (255,)); c.putalpha(mascara(450, 570, "ret", 32)); dc = ImageDraw.Draw(c)
    ph = Image.open(img_path).convert("RGB").crop(crop)
    ph = filtro(cobre(ph, 250, 250)).convert("RGBA"); ph.putalpha(mascara(250, 250, "circulo"))
    dc.ellipse([92, 32, 358, 298], fill=AZUL_CLARO); c.alpha_composite(ph, (100, 40))
    dc.text((225, 318), titulo, font=outfit(21, 800), fill=VERM, anchor="ma")
    y = 356
    for n in nomes:
        dc.text((225, y), n, font=outfit(31, 800), fill=AZUL_ESC, anchor="ma"); y += 40
    y += 12
    for ct in contatos:
        dc.text((225, y), ct, font=outfit(26, 500), fill=CINZA, anchor="ma"); y += 34
    return c


c1 = cartao(os.path.join(RAIZ, "post inst", "IMG_4449.JPG.jpeg"), (80, 380, 1330, 1630), "NOSSOS PASTORES",
            ["Saulo Silva de Oliveira", "Ana Paula Oliveira"], [f"Contato: {TEL['pastores']}"])
c2 = cartao(os.path.join(RAIZ, "post inst", "IMG_4450.JPG.jpeg"), (480, 230, 1780, 1530), "LÍDERES DA REDE JOVEM",
            ["Silas Roque", "Laura Roque"], [f"Silas: {TEL['silas']}", f"Laura: {TEL['laura']}"])
colar(cv, c1, X(7, 295), 960, -1.5); colar(cv, c2, X(7, 785), 960, 1.5)
fita(cv, X(7, 295), 684, -6, w=130); fita(cv, X(7, 785), 684, 6, w=130)
d = ImageDraw.Draw(cv)
# fim do caminho: coração
hx, hy = X(7, 1010), 1296
d.ellipse([hx - 30, hy - 32, hx + 2, hy], fill=VERM); d.ellipse([hx - 2, hy - 32, hx + 30, hy], fill=VERM)
d.polygon([(hx - 30, hy - 14), (hx + 30, hy - 14), (hx, hy + 22)], fill=VERM)

# ================= numeração e corte =================
for n in range(1, N + 1):
    escuro = n == 3
    d.text((X(n, SW - 70), 70), f"{n:02d}/07", font=outfit(24, 700), fill=OFF if escuro else AZUL_ESC, anchor="ra")
cv = cv.convert("RGB")
cv.save(os.path.join(OUT, "panorama.jpg"), quality=90)
for n in range(1, N + 1):
    cv.crop((X(n, 0), 0, X(n, SW), H)).save(os.path.join(OUT, f"slide_{n:02d}.png"))
print("ok")
