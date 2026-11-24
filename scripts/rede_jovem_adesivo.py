# Propósito: marca da Rede Jovem "Conectados" no estilo ADESIVO / STREETWEAR escolhido pelo Matheus no Pinterest
# (refs: "YOUTH" no oval amarelo, "Revive Youth", "Fuego Youth"): letras grossas deformadas para preencher uma
# forma (envelope), contorno de carimbo, borda branca de adesivo recortado, estrelinhas e etiqueta em itálico.
# Funções reutilizáveis: texto_em_forma() deforma um bloco de texto para caber numa elipse.
# Uso (da raiz): py -3.12 scripts/rede_jovem_adesivo.py [teste]
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = os.path.join(RAIZ, "fontes")
OUT = os.path.join(RAIZ, "rede_jovem_conectados", "adesivo")
os.makedirs(OUT, exist_ok=True)
MAR, VERM, CREME, AMAR, AZUL = (14, 33, 66), (226, 43, 42), (248, 240, 224), (255, 205, 60), (30, 77, 140)


def arch(t, w=900, wd=100):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), int(t)); f.set_variation_by_axes([w, wd]); return f


def fraunces(t, w=900, it=False, soft=100):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf" if it else "Fraunces-VF.ttf"), int(t))
    f.set_variation_by_axes([144, w, soft, 1]); return f


def bloco_texto(linhas, fonte, entre=0.0):
    """Renderiza linhas centralizadas (alfa) e recorta."""
    tam = fonte.size
    W, H = int(tam * 8), int(tam * 1.3 * len(linhas) + tam)
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    y = tam * 0.3
    for ln in linhas:
        b = d.textbbox((0, 0), ln, font=fonte)
        d.text((W / 2 - (b[0] + b[2]) / 2, y - b[1]), ln, font=fonte, fill=255)
        y += (b[3] - b[1]) + tam * entre
    return im.crop(im.getbbox())


def texto_em_forma(alfa, larg, alt, forma="elipse", pot=1.0, horiz=0.0):
    """Deforma o texto para preencher uma elipse larg x alt (envelope vertical por coluna)."""
    src = np.asarray(alfa).astype(np.float32) / 255
    sh, sw = src.shape
    yy, xx = np.mgrid[0:alt, 0:larg].astype(np.float32)
    x = (xx + 0.5) / larg * 2 - 1
    y = (yy + 0.5) / alt * 2 - 1
    meia = np.sqrt(np.clip(1 - x ** 2, 0, 1)) ** pot            # meia-altura da forma na coluna x
    dentro = np.abs(y) <= meia
    ys = y / np.maximum(meia, 1e-3)                               # -1..1 dentro da coluna
    # leve abaulamento horizontal (letras do meio mais largas)
    xs = x * (1 - horiz * (1 - ys ** 2) * 0) if horiz == 0 else np.sign(x) * np.abs(x) ** (1 + horiz)
    sx = (xs + 1) / 2 * (sw - 1)
    sy = (ys + 1) / 2 * (sh - 1)
    x0, y0 = np.clip(np.floor(sx).astype(int), 0, sw - 2), np.clip(np.floor(sy).astype(int), 0, sh - 2)
    fx, fy = sx - x0, sy - y0
    v = (src[y0, x0] * (1 - fx) * (1 - fy) + src[y0, x0 + 1] * fx * (1 - fy) +
         src[y0 + 1, x0] * (1 - fx) * fy + src[y0 + 1, x0 + 1] * fx * fy)
    v[~dentro] = 0
    return Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8), "L")


def pinta(alfa, cor):
    im = Image.new("RGBA", alfa.size, cor + (255,)); im.putalpha(alfa); return im


def dilata(alfa, raio):
    return alfa.filter(ImageFilter.MaxFilter(int(raio) * 2 + 1)) if raio < 12 else \
        alfa.filter(ImageFilter.GaussianBlur(raio * 0.5)).point(lambda p: 255 if p > 8 else 0)


def estrela(d, cx, cy, r, cor):
    """Estrela de 4 pontas (brilho)."""
    pts = []
    for k in range(8):
        a = math.pi / 4 * k - math.pi / 2
        rr = r if k % 2 == 0 else r * 0.28
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=cor)


def teste():
    alvo_w, alvo_h = 1500, 640
    variantes = [
        ("Archivo 900 larga 100", arch(400, 900, 100), ["CONECTADOS"]),
        ("Archivo 900 condensada", arch(400, 900, 62), ["CONECTADOS"]),
        ("Fraunces 900 macia", fraunces(400, 900), ["CONECTADOS"]),
        ("Archivo 900 2 linhas", arch(400, 900, 90), ["CONEC", "TADOS"]),
    ]
    folha = Image.new("RGB", (alvo_w * 2 + 60, (alvo_h + 80) * 2 + 20), (240, 236, 228))
    for i, (nome, f, lns) in enumerate(variantes):
        a = bloco_texto(lns, f, entre=0.06)
        w = texto_em_forma(a, alvo_w - 120, alvo_h - 120, pot=0.85)
        c = Image.new("RGBA", (alvo_w, alvo_h), CREME + (255,)); d = ImageDraw.Draw(c)
        d.ellipse([20, 20, alvo_w - 20, alvo_h - 20], outline=MAR + (255,), width=22)
        c.alpha_composite(pinta(w, MAR), (60, 60))
        x, y = 20 + (i % 2) * (alvo_w + 20), 20 + (i // 2) * (alvo_h + 80)
        folha.paste(c.convert("RGB"), (x, y))
        ImageDraw.Draw(folha).text((x + 20, y + alvo_h + 10), nome, font=arch(40, 600, 100), fill=(60, 60, 60))
    folha.resize((folha.width // 2, folha.height // 2), Image.LANCZOS).save(os.path.join(OUT, "_teste_fontes.png"))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "teste":
    teste(); print("teste ok")


def texto_em_circulo(alfa, lado):
    """Mapeia o bloco de texto para dentro de um círculo (deforma nos dois eixos)."""
    src = np.asarray(alfa).astype(np.float32) / 255
    sh, sw = src.shape
    yy, xx = np.mgrid[0:lado, 0:lado].astype(np.float32)
    x = (xx + 0.5) / lado * 2 - 1
    y = (yy + 0.5) / lado * 2 - 1
    dentro = x ** 2 + y ** 2 <= 1
    xs = x / np.maximum(np.sqrt(np.clip(1 - y ** 2, 0, 1)), 1e-3) ** 0.75
    ys = y / np.maximum(np.sqrt(np.clip(1 - x ** 2, 0, 1)), 1e-3) ** 0.75
    ok = dentro & (np.abs(xs) <= 1) & (np.abs(ys) <= 1)
    sx = (np.clip(xs, -1, 1) + 1) / 2 * (sw - 1)
    sy = (np.clip(ys, -1, 1) + 1) / 2 * (sh - 1)
    x0, y0 = np.clip(np.floor(sx).astype(int), 0, sw - 2), np.clip(np.floor(sy).astype(int), 0, sh - 2)
    fx, fy = sx - x0, sy - y0
    v = (src[y0, x0] * (1 - fx) * (1 - fy) + src[y0, x0 + 1] * fx * (1 - fy) +
         src[y0 + 1, x0] * (1 - fx) * fy + src[y0 + 1, x0 + 1] * fx * fy)
    v[~ok] = 0
    return Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8), "L")


def cruz(d, cx, cy, h, cor, esp=None):
    esp = esp or h * 0.26
    r = esp * 0.25
    d.rounded_rectangle([cx - esp / 2, cy - h / 2, cx + esp / 2, cy + h / 2], r, fill=cor)
    by = cy - h / 2 + h * 0.32
    d.rounded_rectangle([cx - h * 0.33, by - esp / 2, cx + h * 0.33, by + esp / 2], r, fill=cor)


def etiqueta(txt, tam, cor, contorno, ang):
    f = fraunces(tam, 900, it=True)
    a = bloco_texto([txt], f)
    pad = int(tam * 0.25)
    big = Image.new("L", (a.width + pad * 2, a.height + pad * 2), 0); big.paste(a, (pad, pad))
    borda = dilata(big, tam * 0.075)
    im = Image.new("RGBA", big.size, (0, 0, 0, 0))
    im.alpha_composite(pinta(borda, contorno)); im.alpha_composite(pinta(big, cor))
    return im.rotate(ang, resample=Image.BICUBIC, expand=True)


def finaliza_adesivo(arte, borda_px=30, cor_borda=(255, 255, 255)):
    """Borda branca de adesivo recortado + sombra suave."""
    a = arte.getchannel("A")
    pad = borda_px * 3
    can = Image.new("RGBA", (arte.width + pad * 2, arte.height + pad * 2), (0, 0, 0, 0))
    am = Image.new("L", can.size, 0); am.paste(a, (pad, pad))
    corte = dilata(am, borda_px).filter(ImageFilter.GaussianBlur(1.2))
    sombra = Image.new("RGBA", can.size, (0, 0, 0, 0))
    sombra.paste(Image.new("RGBA", can.size, (20, 10, 5, 90)), (0, 0), corte.filter(ImageFilter.GaussianBlur(borda_px * 0.7)))
    out = Image.new("RGBA", can.size, (0, 0, 0, 0))
    out.alpha_composite(sombra, (int(borda_px * 0.25), int(borda_px * 0.5)))
    out.alpha_composite(pinta(corte, cor_borda))
    out.alpha_composite(arte, (pad, pad))
    return out


def adesivo_oval(fundo, letra, linha, tag, tag_borda, brilho):
    W, H = 1700, 760
    m = 150                                              # margem para etiqueta e brilhos
    arte = Image.new("RGBA", (W + m * 2, H + m * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(arte)
    ox, oy = m, m
    d.ellipse([ox, oy, ox + W, oy + H], fill=fundo + (255,))
    lw = 30
    d.ellipse([ox + 26, oy + 26, ox + W - 26, oy + H - 26], outline=linha + (255,), width=lw)
    txt = texto_em_forma(bloco_texto(["CONECTADOS"], arch(420, 900, 62)), W - 250, H - 210, pot=0.85)
    arte.alpha_composite(pinta(txt, letra), (ox + 125, oy + 105))     # folga até o contorno (nada encostando)
    # cruz rompendo o contorno no alto
    cx, cy = ox + W / 2, oy + 26 + lw / 2
    d.rectangle([cx - 78, cy - lw, cx + 78, cy + lw], fill=fundo + (255,))
    cruz(d, cx, cy, 120, tag + (255,), esp=34)
    # brilhos
    estrela(d, ox + 70, oy + 40, 62, brilho + (255,))
    estrela(d, ox + 175, oy - 40, 34, brilho + (255,))
    estrela(d, ox + W - 30, oy + 110, 44, brilho + (255,))
    # etiqueta "rede jovem"
    e = etiqueta("rede jovem", 210, tag, tag_borda, 8)
    arte.alpha_composite(e, (int(ox + W * 0.60 - e.width / 2 + 120), int(oy + H - e.height * 0.42)))
    return finaliza_adesivo(arte.crop(arte.getbbox()))


def adesivo_circulo(fundo, letra, linha, tag, tag_borda, brilho, lado=1000):
    arte = Image.new("RGBA", (lado + 300, lado + 300), (0, 0, 0, 0)); d = ImageDraw.Draw(arte)
    o = 150
    d.ellipse([o, o, o + lado, o + lado], fill=fundo + (255,))
    lw = 26
    d.ellipse([o + 30, o + 30, o + lado - 30, o + lado - 30], outline=linha + (255,), width=lw)
    alvo = int(lado * 0.80)
    txt = texto_em_circulo(bloco_texto(["CONEC", "TADOS"], arch(420, 900, 70), entre=0.04), alvo)
    arte.alpha_composite(pinta(txt, letra), (o + (lado - alvo) // 2, o + (lado - alvo) // 2))
    cx, cy = o + lado / 2, o + 30 + lw / 2
    d.rectangle([cx - 62, cy - lw, cx + 62, cy + lw], fill=fundo + (255,))
    cruz(d, cx, cy, 100, tag + (255,), esp=28)
    estrela(d, o + 95, o + 120, 48, brilho + (255,))
    estrela(d, o + lado - 60, o + lado - 220, 34, brilho + (255,))
    e = etiqueta("rede jovem", 150, tag, tag_borda, 8)
    arte.alpha_composite(e, (int(o + lado / 2 - e.width / 2 + 40), int(o + lado - e.height * 0.62)))
    return arte.crop(arte.getbbox())


def cola(base, peca, cx, cy, ang=0, larg=None):
    if larg:
        k = larg / peca.width; peca = peca.resize((int(peca.width * k), int(peca.height * k)), Image.LANCZOS)
    if ang:
        peca = peca.rotate(ang, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(peca, (int(cx - peca.width / 2), int(cy - peca.height / 2)))


def papel(w, h, cor, seed=1, forca=4.0):
    a = np.full((h, w, 3), cor, np.float32) + np.random.default_rng(seed).normal(0, forca, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def gerar():
    # cores: (fundo, letra, linha, etiqueta, borda da etiqueta, brilho)
    A = (CREME, MAR, MAR, VERM, (255, 255, 255), AMAR)
    B = (MAR, AMAR, AMAR, VERM, (255, 255, 255), CREME)
    C = (VERM, CREME, CREME, MAR, (255, 255, 255), AMAR)
    ov = {k: adesivo_oval(*v) for k, v in (("A", A), ("B", B), ("C", C))}
    for k, im in ov.items():
        im.save(os.path.join(OUT, f"adesivo_oval_{k}.png"))
    # foto de perfil: círculo azul-marinho (letra creme) sobre fundo vermelho, sem borda branca
    circ = adesivo_circulo(MAR, CREME, CREME, VERM, (255, 255, 255), AMAR)
    perfil = papel(1080, 1080, VERM, seed=3)
    cola(perfil, circ, 540, 520, larg=860)
    perfil.convert("RGB").save(os.path.join(OUT, "foto_perfil_adesivo.png"))
    # cartela de adesivos 1920x1200
    P = papel(1920, 1200, (236, 229, 214), seed=5)
    cola(P, ov["A"], 610, 340, ang=4, larg=1000)
    cola(P, ov["B"], 1400, 820, ang=-6, larg=860)
    cola(P, ov["C"], 470, 900, ang=-3, larg=720)
    c2 = finaliza_adesivo(adesivo_circulo(AMAR, MAR, MAR, VERM, (255, 255, 255), VERM))
    cola(P, c2, 1600, 290, ang=10, larg=400)
    cola(P, finaliza_adesivo(circ), 1290, 450, ang=-4, larg=270)
    P.convert("RGB").save(os.path.join(OUT, "cartela_adesivos_conectados.png"))
    # conferência do perfil
    pv = Image.new("RGB", (560, 300), (250, 250, 250))
    for lado, x, y in ((240, 30, 30), (110, 330, 95)):
        mk = Image.new("L", (lado, lado), 0); ImageDraw.Draw(mk).ellipse([0, 0, lado - 1, lado - 1], fill=255)
        pv.paste(perfil.convert("RGB").resize((lado, lado), Image.LANCZOS), (x, y), mk)
    pv.save(os.path.join(OUT, "conferencia_perfil.png"))


if __name__ == "__main__" and len(sys.argv) == 1:
    gerar(); print("ok")
