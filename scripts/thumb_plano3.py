# Propósito: thumbnail v3 (1280x720) da ministração "Deus tem um plano mesmo quando você não entende",
# a partir dos modelos do Pinterest (church sermon thumbnails): título em 3 níveis com a palavra-chave
# gigante condensada, pastor recortado grande à direita, fundo de cor viva e clara (azul da identidade),
# grão, moldura fina arredondada com textos miúdos no topo e o nome do pastor pequeno.
# Uso: python thumb_plano3.py <raiz_projeto> <recorte_png> <saida.png>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, RECORTE, SAIDA = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1280, 720
F = os.path.join(RAIZ, "fontes")
BRANCO, AMARELO, VERM = (255, 255, 255), (255, 214, 64), (219, 0, 0)


def fonte(nome, tam, eixos):
    f = ImageFont.truetype(os.path.join(F, nome), tam)
    f.set_variation_by_axes(eixos)
    return f


# fundo: azul vivo em degradê com um brilho claro atrás do pastor + grão
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
t = xx / W
c1, c2 = np.array([46, 104, 206], np.float32), np.array([24, 66, 140], np.float32)
fundo = c1[None, None] * (1 - t[..., None]) + c2[None, None] * t[..., None]
brilho = np.exp(-(((xx - 930) / 380) ** 2 + ((yy - 330) / 330) ** 2))[..., None]
fundo = fundo + brilho * np.array([70, 90, 110], np.float32)
fundo += np.random.default_rng(7).normal(0, 7, (H, W, 1))
img = Image.fromarray(np.clip(fundo, 0, 255).astype(np.uint8))

# círculos grandes e finos (grafismo de fundo)
graf = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dg = ImageDraw.Draw(graf)
for r in (250, 330, 410):
    dg.ellipse([930 - r, 330 - r, 930 + r, 330 + r], outline=(255, 255, 255, 34), width=3)
img.paste(graf, (0, 0), graf)

d = ImageDraw.Draw(img)
# moldura fina arredondada + textos miúdos no topo (como nos modelos)
d.rounded_rectangle([22, 22, W - 22, H - 22], radius=28, outline=(255, 255, 255), width=2)
miudo = fonte("Outfit-VF.ttf", 17, [600])
d.text((52, 44), "MINISTRAÇÃO", font=miudo, fill=BRANCO)
logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
logo.thumbnail((34, 34), Image.LANCZOS)
img.paste(logo, (W // 2 - 130, 36), logo)
d.text((W // 2 - 88, 44), "IGREJA LIVRES EM CRISTO", font=miudo, fill=BRANCO)

# pastor recortado, grande, saindo pela base; sombra suave
p = Image.open(RECORTE).convert("RGBA")
alt = 745
p = p.resize((int(p.width * alt / p.height), alt), Image.LANCZOS)
px, py = W - p.width + 60, H - alt + 22
sombra = Image.new("RGBA", p.size, (8, 20, 50, 0))
sombra.putalpha(p.getchannel("A").point(lambda v: int(v * 0.45)))
sombra = sombra.filter(ImageFilter.GaussianBlur(22))
img.paste(sombra, (px - 26, py + 14), sombra)
img.paste(p, (px, py), p)

d = ImageDraw.Draw(img)
# título em 3 níveis com sombra suave
ML = 64
topo = fonte("Outfit-VF.ttf", 50, [800])
giga = fonte("Archivo-VF.ttf", 262, [900, 62])
it = fonte("Fraunces-Italic-VF.ttf", 50, [144, 600, 50, 1])
camadas = [("DEUS TEM UM", topo, (ML + 4, 150), BRANCO),
           ("PLANO", giga, (ML - 6, 186), BRANCO),
           ("mesmo quando", it, (ML + 4, 452), AMARELO),
           ("você não entende", it, (ML + 4, 510), AMARELO)]
mask = Image.new("L", (W, H), 0)
dm = ImageDraw.Draw(mask)
for txt, f, pos, _ in camadas:
    dm.text(pos, txt, font=f, fill=255)
sb = mask.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.55))
img = Image.composite(Image.new("RGB", (W, H), (6, 18, 50)), img, sb)
d = ImageDraw.Draw(img)
for txt, f, pos, cor in camadas:
    d.text(pos, txt, font=f, fill=cor)
print("largura PLANO", d.textlength("PLANO", font=giga))

# nome do pastor
d.rectangle([ML + 4, 620, ML + 40, 625], fill=VERM)
d.text((ML + 54, 609), "PR. SAULO", font=fonte("Outfit-VF.ttf", 26, [700]), fill=BRANCO)

img.save(SAIDA, quality=95)
print("ok", SAIDA)
