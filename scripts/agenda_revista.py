# Propósito: agenda semanal da Livres no estilo "capa de revista" (5 slides 1080x1350). Cada slide é uma capa:
# nome "LIVRES" gigante no alto (masthead), foto viva em tela cheia com filtro quente, chamada do dia em
# etiqueta, título grande (sans pesada + serifada itálica), selo redondo com o horário, código de barras.
# Fotos aprovadas pelo Matheus em 11/11: terça (irmãs orando) e sábado (panela da feijoada do flyer).
# Trocadas por mim: capa (irmãos adorando), quinta (mãos levantadas), domingo (igreja reunida).
# Uso: python agenda_revista.py <raiz> <pasta_saida> <agenda_fotos.json>
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, OUT, FJ = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
AZUL_ESC, AZUL, AZUL_CLARO, VERM, OFF, BRANCO = (11, 31, 58), (30, 77, 140), (205, 220, 241), (219, 0, 0), (242, 239, 234), (255, 255, 255)
F = os.path.join(RAIZ, "fontes")
FOT = json.load(open(FJ))
ENDERECO = "Rua Dr. Oswaldo Terra, nº 55, Centro, Valença"


def outfit(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def archivo(t, w=900, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), t); f.set_variation_by_axes([w, wd]); return f


def filtro(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = 0.04 + a * 0.95; a[..., 0] *= 1.04; a[..., 2] *= 0.96
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * 0.95
    a = np.clip(a, 0, 1) ** 0.92
    a += np.random.default_rng(4).normal(0, 0.02, a.shape[:2] + (1,))
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))


def cobre(im, w, h, cx=0.5, cy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x = int(min(max(im.width * cx - w / 2, 0), im.width - w)); y = int(min(max(im.height * cy - h / 2, 0), im.height - h))
    return im.crop((x, y, x + w, y + h))


def degrade(cor, y0, y1, a0, a1):
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = cor
    t = np.clip((np.arange(H) - y0) / max(y1 - y0, 1), 0, 1)
    g[..., 3] = (a0 + (a1 - a0) * t)[:, None] * 255
    return Image.fromarray(g)


def masthead(img, cor, y=104):
    d = ImageDraw.Draw(img)
    f = archivo(300)
    larg = d.textlength("LIVRES", font=f)
    f = archivo(int(300 * (W - 120) / larg))
    d.text((W // 2, y), "LIVRES", font=f, fill=cor, anchor="ma")
    return d


def topo(d, cor, esquerda="AGENDA DA SEMANA"):
    f = outfit(21, 700)
    d.text((60, 54), esquerda, font=f, fill=cor)
    d.text((W - 60, 54), "IGREJA LIVRES EM CRISTO", font=f, fill=cor, anchor="ra")
    d.line([(60, 88), (W - 60, 88)], fill=cor, width=2)


def etiqueta(img, txt, cor, xy, cor_txt=BRANCO):
    d = ImageDraw.Draw(img); f = outfit(28, 800)
    w = int(d.textlength(txt, font=f)) + 56
    d.rounded_rectangle([xy[0], xy[1], xy[0] + w, xy[1] + 58], 29, fill=cor)
    d.text((xy[0] + 28, xy[1] + 29), txt, font=f, fill=cor_txt, anchor="lm")


def selo(img, cx, cy, grande, pequeno, cor, ang=-8, cor_txt=BRANCO):
    r = 118; s = Image.new("RGBA", (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.ellipse([10, 10, 2 * r + 10, 2 * r + 10], fill=cor)
    d.ellipse([22, 22, 2 * r - 2, 2 * r - 2], outline=cor_txt, width=2)
    d.text((r + 10, r - 6), grande, font=outfit(64, 900), fill=cor_txt, anchor="mm")
    d.text((r + 10, r + 50), pequeno, font=outfit(22, 700), fill=cor_txt, anchor="mm")
    s = s.rotate(ang, resample=Image.BICUBIC)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def rodape(d, cor, n):
    d.text((60, H - 70), "@igrejalivres_em_cristo", font=outfit(24, 600), fill=cor, anchor="lm")
    x0 = W - 60 - 190; rng = np.random.default_rng(n)
    x = x0
    while x < W - 60:
        w = int(rng.choice([2, 3, 5])); d.rectangle([x, H - 96, x + w, H - 48], fill=cor); x += w + int(rng.choice([2, 4, 6]))
    d.text((x0, H - 40), f"0{n}/05 · SEMANA LIVRES", font=outfit(14, 600), fill=cor)


def base_foto(path, cx=0.5, cy=0.5, topo_a=0.55, baixo_a=0.85, baixo_ini=640, desloc=0):
    """desloc > 0: a foto desce e o topo vira faixa azul em degradê (o nome LIVRES não cobre cabeças)."""
    ph = filtro(cobre(Image.open(path).convert("RGB"), W, H - desloc, cx, cy)).convert("RGBA")
    img = Image.new("RGBA", (W, H), AZUL_ESC + (255,)); img.alpha_composite(ph, (0, desloc))
    if desloc:
        img.alpha_composite(degrade(AZUL_ESC, desloc, desloc + 220, 1, 0).crop((0, 0, W, H)))
        faixa = Image.new("RGBA", (W, desloc), AZUL_ESC + (255,)); img.alpha_composite(faixa, (0, 0))
    img.alpha_composite(degrade(AZUL_ESC, 0, 420, topo_a, 0))
    img.alpha_composite(degrade(AZUL_ESC, baixo_ini, H, 0, baixo_a))
    return img


def titulo(d, linhas, y):
    """linhas: (texto, 'sans'|'it', tamanho, cor)."""
    for t, tipo, tam, cor in linhas:
        f = outfit(tam, 900) if tipo == "sans" else fr(tam)
        d.text((60, y), t, font=f, fill=cor); y += int(tam * (0.98 if tipo == "sans" else 1.02))
    return y


# ---------------- 1. capa ----------------
img = base_foto(FOT["capa"], 0.42, 0.85, baixo_a=0.9, baixo_ini=600)
d = masthead(img, BRANCO); topo(d, BRANCO)
etiqueta(img, "EDIÇÃO DA SEMANA", VERM, (60, 640))
d = ImageDraw.Draw(img)
y = titulo(d, [("Sua semana", "sans", 112, BRANCO), ("na Livres", "it", 124, AZUL_CLARO)], 720)
chamadas = [("TER", "Sala de Oração", "19:30"), ("QUI", "Culto Imersão", "19:30"), ("SÁB", "Feijoada da Livres", "14/11"), ("DOM", "Culto de Domingo", "18:00")]
for i, (dia, ev, h) in enumerate(chamadas):
    x = 60 + (i % 2) * 490; yy = 1000 + (i // 2) * 112
    d.text((x, yy), dia, font=outfit(24, 800), fill=(255, 196, 186))
    d.text((x + 70, yy - 4), ev, font=outfit(34, 700), fill=BRANCO)
    d.text((x + 70, yy + 40), h, font=outfit(26, 500), fill=AZUL_CLARO)
rodape(d, BRANCO, 1)
img.convert("RGB").save(os.path.join(OUT, "01_capa_agenda.jpg"), quality=93)

# ---------------- 2. terça: sala de oração ----------------
img = base_foto(FOT["terca"], 0.55, 0.0, desloc=230)
d = masthead(img, BRANCO); topo(d, BRANCO)
etiqueta(img, "TERÇA-FEIRA", AZUL, (60, 820))
d = ImageDraw.Draw(img)
titulo(d, [("Sala de", "sans", 116, BRANCO), ("Oração", "it", 140, AZUL_CLARO)], 900)
d.text((60, 1186), "Terça-feira · 19:30 às 20:30", font=outfit(32, 600), fill=OFF)
selo(img, 900, 840, "19:30", "ÀS 20:30", AZUL)
d = ImageDraw.Draw(img); rodape(d, BRANCO, 2)
img.convert("RGB").save(os.path.join(OUT, "02_sala_de_oracao.jpg"), quality=93)

# ---------------- 3. quinta: culto imersão ----------------
img = base_foto(FOT["quinta"], 0.5, 0.0, desloc=200)
d = masthead(img, BRANCO); topo(d, BRANCO)
etiqueta(img, "QUINTA-FEIRA", VERM, (60, 820))
d = ImageDraw.Draw(img)
titulo(d, [("Culto", "sans", 116, BRANCO), ("Imersão", "it", 150, AZUL_CLARO)], 900)
d.text((60, 1196), "Quinta-feira · 19:30", font=outfit(32, 600), fill=OFF)
selo(img, 900, 840, "19:30", "QUINTA", VERM)
d = ImageDraw.Draw(img); rodape(d, BRANCO, 3)
img.convert("RGB").save(os.path.join(OUT, "03_culto_imersao.jpg"), quality=93)

# ---------------- 4. sábado: feijoada (capa de revista de comida) ----------------
fly = Image.open(FOT["sabado"]).convert("RGB").crop((133, 470, 1037, 1600))   # só a comida; sem título, preço e telefone do flyer
img = filtro(cobre(fly, W, H, 0.5, 0.5)).convert("RGBA")
img.alpha_composite(degrade((60, 12, 6), 0, 400, 0.55, 0))
img.alpha_composite(degrade((60, 12, 6), 700, H, 0, 0.9))
d = masthead(img, (255, 236, 214)); topo(d, (255, 236, 214))
etiqueta(img, "SÁBADO · 14/11", VERM, (60, 820))
d = ImageDraw.Draw(img)
titulo(d, [("Feijoada", "it", 150, (255, 236, 214)), ("completa da Livres", "sans", 64, BRANCO)], 890)
d.text((60, 1130), "Feijoada, arroz, farofa de couve", font=outfit(32, 600), fill=(255, 214, 180))
d.text((60, 1176), "Faça seu pedido!", font=outfit(32, 800), fill=BRANCO)
selo(img, 905, 830, "14/11", "SÁBADO", (255, 236, 214), 8, cor_txt=VERM)
d = ImageDraw.Draw(img); rodape(d, (255, 236, 214), 4)
img.convert("RGB").save(os.path.join(OUT, "04_feijoada.jpg"), quality=93)

# ---------------- 5. domingo: culto ----------------
img = base_foto(FOT["domingo"], 0.5, 0.0, desloc=190)
d = masthead(img, BRANCO); topo(d, BRANCO)
etiqueta(img, "DOMINGO", BRANCO, (60, 800), cor_txt=AZUL_ESC)
d = ImageDraw.Draw(img)
titulo(d, [("Culto de", "sans", 116, BRANCO), ("Domingo", "it", 146, AZUL_CLARO)], 880)
d.text((60, 1172), ENDERECO, font=outfit(28, 500), fill=OFF)
selo(img, 900, 820, "18:00", "DOMINGO", BRANCO, -6, cor_txt=AZUL_ESC)
d = ImageDraw.Draw(img); rodape(d, BRANCO, 5)
img.convert("RGB").save(os.path.join(OUT, "05_culto_domingo.jpg"), quality=93)
print("ok")
