# Propósito: post comemorativo "39 MIL INSCRITOS NO YOUTUBE" da Igreja Livres em Cristo (13/11/2026).
# Ideia: o número "39" gigante preenchido com um MOSAICO de fotos da própria igreja (os 39 mil são gente),
# fundo claro com grão, texto centralizado (regra de harmonia). Só fotos já validadas (scripts/fotos_mosaico_39mil.json).
# Ícone de play genérico (círculo vermelho), sem usar o logotipo do YouTube.
# Saídas: feed 1080x1350 e stories 1080x1920.
# Uso (da raiz): py -3.12 scripts/post_39mil.py . <pasta_saida>
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
F = os.path.join(RAIZ, "fontes")
PAPEL, AZUL_ESC, AZUL, VERM, CINZA, BRANCO = (246, 243, 237), (11, 31, 58), (30, 77, 140), (219, 0, 0), (90, 98, 112), (255, 255, 255)
FOTOS = [os.path.join(RAIZ, f) for f in json.load(open(os.path.join(RAIZ, "scripts", "fotos_mosaico_39mil.json"), encoding="utf-8"))]
URL = "youtube.com/c/ministeriolivresemcristo"


def archivo(t, w=900, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), t); f.set_variation_by_axes([w, wd]); return f


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def filtro(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = 0.04 + a * 0.95; a[..., 0] *= 1.04; a[..., 2] *= 0.96
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))


def cobre(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, int((im.height - h) * 0.35)
    return im.crop((x, y, x + w, y + h))


def mosaico(w, h, cols, rows, gap=6):
    m = Image.new("RGB", (w, h), AZUL_ESC)
    tw, th = (w - gap * (cols - 1)) // cols + 1, (h - gap * (rows - 1)) // rows + 1
    k = 0
    for r in range(rows):
        for c in range(cols):
            ph = filtro(cobre(Image.open(FOTOS[k % len(FOTOS)]), tw, th)); k += 1
            m.paste(ph, (c * (tw + gap), r * (th + gap)))
    return m


def papel(W, H):
    a = np.ones((H, W, 3), np.float32) * np.array(PAPEL, np.float32)
    a += np.random.default_rng(5).normal(0, 4.5, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def centro(d, W, y, txt, f, cor, esp=0):
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    x = W / 2 - tot / 2
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp


def play(img, cx, cy, r):
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERM)
    d.polygon([(cx - r * 0.32, cy - r * 0.45), (cx - r * 0.32, cy + r * 0.45), (cx + r * 0.5, cy)], fill=BRANCO)


def post(W, H, nome, y_topo, tam_num, gap_num):
    img = papel(W, H); d = ImageDraw.Draw(img)
    # cabeçalho
    play(img, W // 2, y_topo, 34)
    d = ImageDraw.Draw(img)
    centro(d, W, y_topo + 56, "NOSSO CANAL NO YOUTUBE", outfit(24, 700), AZUL_ESC, esp=5)
    # número gigante com mosaico de fotos
    f = archivo(tam_num)
    b = d.textbbox((0, 0), "39", font=f); nw, nh = b[2] - b[0], b[3] - b[1]
    mk = Image.new("L", (nw, nh), 0); ImageDraw.Draw(mk).text((-b[0], -b[1]), "39", font=f, fill=255)
    mos = mosaico(nw, nh, 5, 6)
    y_num = y_topo + 56 + 24 + gap_num
    x_num = (W - nw) // 2
    sombra = Image.new("RGBA", (nw + 80, nh + 80), (0, 0, 0, 0))
    sm = Image.new("L", (nw + 80, nh + 80), 0); sm.paste(mk, (40, 52))
    sombra.putalpha(sm.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.35)))
    img.alpha_composite(sombra, (x_num - 40, y_num - 40))
    camada = Image.new("RGBA", (nw, nh)); camada.paste(mos.convert("RGBA"), (0, 0), mk)
    img.alpha_composite(camada, (x_num, y_num))
    # contorno fino azul para definir as letras
    borda = mk.filter(ImageFilter.MaxFilter(5)); arr = np.asarray(borda, np.int16) - np.asarray(mk, np.int16)
    cont = Image.new("RGBA", (nw, nh), AZUL_ESC + (0,)); cont.putalpha(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))
    img.alpha_composite(cont, (x_num, y_num))
    d = ImageDraw.Draw(img)
    y = y_num + nh + int(gap_num * 0.9)
    # MIL INSCRITOS + no YouTube
    fm = outfit(int(tam_num * 0.15), 900)
    lmil = sum(d.textlength(ch, font=fm) for ch in "MIL INSCRITOS") + 4 * 12
    if lmil > W - 140:                                   # nunca encostar nas bordas (harmonia)
        fm = outfit(int(fm.size * (W - 140) / lmil), 900)
    centro(d, W, y, "MIL INSCRITOS", fm, AZUL_ESC, esp=4); y += int(fm.size * 1.12)
    fy = fr(int(tam_num * 0.12), 600)
    by = d.textbbox((0, 0), "no YouTube", font=fy)
    d.text((W / 2 - (by[2] - by[0]) / 2 - by[0], y), "no YouTube", font=fy, fill=VERM); y += int(fy.size * 1.45)
    # selo OBRIGADO
    fo = outfit(34, 800); wo = d.textlength("OBRIGADO!", font=fo) + 80
    d.rounded_rectangle([W / 2 - wo / 2, y, W / 2 + wo / 2, y + 74], 37, fill=AZUL)
    d.text((W / 2, y + 37), "OBRIGADO!", font=fo, fill=BRANCO, anchor="mm")
    # rodapé: logo + url
    lg = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
    lum = lg.convert("L"); alfa = Image.composite(lum, Image.new("L", lg.size, 0), lg.getchannel("A"))
    lgz = Image.new("RGBA", lg.size, AZUL_ESC + (255,)); lgz.putalpha(alfa); lgz = lgz.resize((70, 70), Image.LANCZOS)
    yb = H - 150
    img.alpha_composite(lgz, (W // 2 - 35, yb))
    centro(d, W, yb + 84, URL, outfit(22, 500), CINZA)
    img.convert("RGB").save(os.path.join(SAIDA, nome), quality=95)
    print(nome, "número", nw, "x", nh)


post(1080, 1350, "39mil_feed_1080x1350.jpg", 92, 760, 40)
post(1080, 1920, "39mil_stories_1080x1920.jpg", 260, 1080, 70)
