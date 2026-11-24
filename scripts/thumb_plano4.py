# Propósito: thumbnail v4 (1280x720) da ministração "Deus tem um plano", no modelo que o Matheus escolheu
# ("CONFIA NO SENHOR", Igreja Impactados): fundo pêssego claro, cartão arredondado com a foto em tom quente
# (sangrando pela direita), cabeça do pastor saindo por cima do cartão, título em 3 níveis com a palavra
# gigante condensada em degradê, textos miúdos no topo do cartão e nome do pastor embaixo.
# Só a parte que sai do cartão usa recorte; dentro do cartão é a própria foto (fica natural).
# Uso: python thumb_plano4.py <raiz> <recorte_png> <saida.png> [laranja|azul]
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ, RECORTE, SAIDA = sys.argv[1], sys.argv[2], sys.argv[3]
TEMA = sys.argv[4] if len(sys.argv) > 4 else "laranja"
W, H = 1280, 720
F = os.path.join(RAIZ, "fontes")
PAL = {
    "laranja": dict(fundo=((250, 170, 132), (238, 128, 86)), base=(28, 12, 8),
                    duo=[(0, (20, 8, 6)), (0.45, (150, 52, 26)), (0.75, (238, 128, 78)), (1, (255, 236, 220))],
                    grad=((255, 243, 232), (255, 120, 64)), texto=(255, 240, 228)),
    "azul": dict(fundo=((176, 205, 245), (128, 168, 232)), base=(6, 14, 32),
                 duo=[(0, (5, 12, 30)), (0.45, (22, 60, 128)), (0.75, (96, 150, 225)), (1, (236, 244, 255))],
                 grad=((248, 251, 255), (110, 165, 245)), texto=(240, 246, 255)),
}[TEMA]


def fonte(nome, tam, eixos):
    f = ImageFont.truetype(os.path.join(F, nome), tam)
    f.set_variation_by_axes(eixos)
    return f


def tom(im_rgb):
    """Duotone quente (ou azul) a partir do brilho, misturado com um pouco da cor original."""
    a = np.asarray(im_rgb).astype(np.float32) / 255
    lum = (0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2])
    lum = np.clip((lum - 0.02) / 0.95, 0, 1) ** 0.9
    pts = PAL["duo"]
    out = np.zeros(a.shape, np.float32)
    for (p0, c0), (p1, c1) in zip(pts[:-1], pts[1:]):
        m = (lum >= p0) & (lum <= p1)
        t = ((lum - p0) / (p1 - p0))[..., None]
        out[m] = (np.array(c0) * (1 - t) + np.array(c1) * t)[m]
    out = out * 0.92 + a * 255 * 0.08
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# fundo externo claro
yy = np.linspace(0, 1, H)[:, None, None]
c0, c1 = np.array(PAL["fundo"][0], np.float32), np.array(PAL["fundo"][1], np.float32)
img = Image.fromarray(np.repeat((c0 * (1 - yy) + c1 * yy), W, axis=1).astype(np.uint8))

# foto inteira, em tom, posicionada com o pastor à direita
foto = Image.open(os.path.join(RAIZ, "membros da livres", "pastor", "FB_IMG_1794266069341.jpg.jpeg")).convert("RGB")
S, XO, YO = 0.56, 360, -14
fw, fh = int(foto.width * S), int(foto.height * S)
fr = foto.resize((fw, fh), Image.LANCZOS)
# pessoa na cor natural (como no modelo); só o fundo recebe o tom
rec0 = Image.open(RECORTE).convert("RGBA")
mp = Image.new("L", foto.size, 0)
mp.paste(rec0.getchannel("A"), (690, 40))
mp = mp.resize((fw, fh), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
nat = ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.06)).enhance(1.05)
nat = Image.fromarray(np.clip(np.asarray(nat).astype(np.float32) * np.array([1.03, 1.0, 0.97]), 0, 255).astype(np.uint8))
ft = Image.composite(nat, tom(fr), mp)

# cartão: sangra pela direita, com cantos arredondados
CX0, CY0, CY1 = 48, 92, H - 46
cartao = Image.new("RGB", (W, H), PAL["base"])
cartao.paste(ft, (XO, YO))
mp_canvas = Image.new('L', (W, H), 0)
mp_canvas.paste(mp, (XO, YO))
# escurece a esquerda (onde fica o título) e funde a borda esquerda da foto
arr = np.asarray(cartao).astype(np.float32)
xs = np.arange(W)[None, :, None]
fade = np.clip((xs - XO) / 160, 0, 1)                         # borda da foto some no fundo
arr = arr * fade + np.array(PAL["base"], np.float32) * (1 - fade)
escur = np.clip(1 - (xs - 120) / 700, 0, 1) * 0.45             # leitura do título
arr = arr * (1 - escur) + np.array(PAL["base"], np.float32) * escur
# brilho quente de palco atrás do pastor, só nas áreas escuras (como a cortina iluminada do modelo)
yy2, xx2 = np.mgrid[0:H, 0:W].astype(np.float32)
luz = np.exp(-(((xx2 - 700) / 430) ** 2 + ((yy2 - 260) / 300) ** 2))[..., None]
lum2 = arr.mean(axis=2, keepdims=True) / 255
fora_p = 1 - np.asarray(Image.new('L', (W, H), 0) if False else mp_canvas, np.float32)[..., None] / 255
arr += luz * (1 - lum2) ** 2 * np.array(PAL["duo"][2][1], np.float32) * 0.55 * fora_p
arr += np.random.default_rng(3).normal(0, 5, arr.shape[:2] + (1,))
cartao = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
mk = Image.new("L", (W, H), 0)
ImageDraw.Draw(mk).rounded_rectangle([CX0, CY0, W + 60, CY1], radius=34, fill=255)
img.paste(cartao, (0, 0), mk)

# cabeça saindo por cima do cartão: recorte (mesma escala e tom), só acima da borda de cima
rec = Image.open(RECORTE).convert("RGBA")
rec = rec.resize((int(rec.width * S), int(rec.height * S)), Image.LANCZOS)
rx, ry = XO + int(690 * S), YO + int(40 * S)
rec_tom = ImageEnhance.Contrast(ImageEnhance.Color(rec.convert('RGB')).enhance(1.06)).enhance(1.05)
rec_tom = Image.fromarray(np.clip(np.asarray(rec_tom).astype(np.float32) * np.array([1.03, 1.0, 0.97]), 0, 255).astype(np.uint8)).convert('RGBA')
al = np.asarray(rec.getchannel("A")).astype(np.float32)
lim = CY0 + 30 - ry                                          # até um pouco abaixo da borda (emenda some)
rampa = np.clip((lim - np.arange(al.shape[0]))[:, None] / 30, 0, 1)
rec_tom.putalpha(Image.fromarray((al * rampa).astype(np.uint8)))
img.paste(rec_tom, (rx, ry), rec_tom)

d = ImageDraw.Draw(img)
TX = PAL["texto"]
miudo = fonte("Outfit-VF.ttf", 15, [500])
d.text((CX0 + 34, CY0 + 24), "MINISTRAÇÃO     |     DEUS TEM UM PLANO", font=miudo, fill=TX)
logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
logo.thumbnail((28, 28), Image.LANCZOS)
# lado direito do topo fica atrás da cabeça; o nome da igreja vai ao centro
d.text((CX0 + 470, CY0 + 24), "IGREJA LIVRES EM CRISTO", font=miudo, fill=TX)
img.paste(logo, (CX0 + 432, CY0 + 18), logo)

# título em 3 níveis
ML = CX0 + 44
d.text((ML + 4, 176), "DEUS TEM UM", font=fonte("Outfit-VF.ttf", 50, [500]), fill=TX)
giga = fonte("Archivo-VF.ttf", 250, [800, 62])
txt = "PLANO"
bx = d.textbbox((0, 0), txt, font=giga)
tw, th = bx[2] - bx[0], bx[3] - bx[1]
mask = Image.new("L", (tw + 20, th + 20), 0)
ImageDraw.Draw(mask).text((10 - bx[0], 10 - bx[1]), txt, font=giga, fill=255)
g0, g1 = np.array(PAL["grad"][0], np.float32), np.array(PAL["grad"][1], np.float32)
t = np.linspace(0, 1, mask.height)[:, None, None] ** 1.2
grad = Image.fromarray(np.repeat(g0 * (1 - t) + g1 * t, mask.width, axis=1).astype(np.uint8))
img.paste(grad, (ML - 8, 238), mask)
d.text((ML + 4, 238 + th + 34), "MESMO QUANDO", font=fonte("Outfit-VF.ttf", 34, [500]), fill=TX)
d.text((ML + 4, 238 + th + 76), "VOCÊ NÃO ENTENDE", font=fonte("Outfit-VF.ttf", 34, [500]), fill=TX)
d.text((ML + 4, CY1 - 58), "PR. SAULO", font=fonte("Outfit-VF.ttf", 22, [700]), fill=TX)
print("PLANO", tw, th, "fim do título", 238 + th + 110)
img.save(SAIDA, quality=95)
print("ok", SAIDA)
