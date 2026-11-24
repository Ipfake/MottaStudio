# Propósito: arte (thumbnail 1280x720) v2 da ministração "Deus tem um plano mesmo quando você não entende".
# A v1 (painel off-white + diagonal) foi reprovada. Aqui: foto em tela cheia, viva e clara (palco azul),
# pastor com a bandeira grande à direita, fundo estendido com o próprio palco desfocado, título branco
# enorme à esquerda com sombra suave, frase em itálico e destaque nas cores da bandeira.
# Uso: python thumb_plano2.py <pasta_projeto> <saida.png>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
W, H = 1280, 720
F = os.path.join(RAIZ, "fontes")
AMARELO = (255, 214, 64)


def outfit(tam, peso):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), tam)
    f.set_variation_by_axes([peso])
    return f


def fraunces_it(tam, peso=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), tam)
    f.set_variation_by_axes([min(144, tam), peso, 50, 1])
    return f


foto = Image.open(os.path.join(RAIZ, "membros da livres", "pastor", "FB_IMG_1794265390118.jpg.jpeg")).convert("RGB")
foto = ImageEnhance.Brightness(foto).enhance(1.08)
foto = ImageEnhance.Color(foto).enhance(1.12)
foto = ImageEnhance.Contrast(foto).enhance(1.04)

# fundo: o alto do palco (luzes azuis) ampliado e desfocado, cobrindo a tela inteira
fundo = foto.crop((0, 0, foto.width, int(foto.width * H / W))).resize((W, H), Image.LANCZOS)
fundo = fundo.filter(ImageFilter.GaussianBlur(26))
fundo = ImageEnhance.Brightness(fundo).enhance(0.92)
img = fundo.copy()

# pessoa + bandeira: da cabeça até a base da bandeira, ocupando a altura toda à direita
Y0, Y1 = 400, 1730
esc = H / (Y1 - Y0)
corte = foto.crop((0, Y0, foto.width, Y1)).resize((int(foto.width * esc), H), Image.LANCZOS)
corte = corte.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
XF = W - corte.width + 40                       # um pouco para fora da borda direita
# máscara: borda esquerda da foto some em degradê no fundo desfocado
m = np.ones((H, corte.width), np.float32)
rampa = 150
m[:, :rampa] = np.linspace(0, 1, rampa)[None, :] ** 1.6
img.paste(corte, (XF, 0), Image.fromarray((m * 255).astype(np.uint8)))

# leve escurecido só atrás do texto (canto esquerdo), sem deixar a arte "dark"
veu = np.zeros((H, W), np.float32)
xs = np.linspace(1, 0, 640) ** 1.4
veu[:, :640] = xs[None, :] * 0.38
camada = Image.new("RGB", (W, H), (8, 20, 60))
img = Image.composite(camada, img, Image.fromarray((veu * 255).astype(np.uint8)))

# texto com sombra suave
txt = Image.new("L", (W, H), 0)
dt = ImageDraw.Draw(txt)
ML = 58
linhas = [("DEUS TEM", outfit(120, 900), (ML, 124), (255, 255, 255)),
          ("UM PLANO", outfit(120, 900), (ML, 244), AMARELO)]
it = fraunces_it(54, 600)
frase = [("mesmo quando", it, (ML + 4, 398), (255, 255, 255)),
         ("você não entende", it, (ML + 4, 460), (255, 255, 255))]
for t, f, pos, _ in linhas + frase:
    dt.text(pos, t, font=f, fill=255)
sombra = txt.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.75))
img = Image.composite(Image.new("RGB", (W, H), (4, 10, 30)), img, sombra)
d = ImageDraw.Draw(img)
for t, f, pos, cor in linhas + frase:
    d.text(pos, t, font=f, fill=cor)

# etiqueta no alto e logo
d.rectangle([ML + 2, 86, ML + 38, 92], fill=(219, 0, 0))
d.text((ML + 50, 76), "MINISTRAÇÃO  ·  PR. SAULO", font=outfit(26, 700), fill=(255, 255, 255))
logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
logo.thumbnail((86, 86), Image.LANCZOS)
img.paste(logo, (ML, 590), logo)
d.text((ML + 104, 606), "IGREJA LIVRES EM CRISTO", font=outfit(22, 700), fill=(255, 255, 255))
d.text((ML + 104, 638), "João 8.36", font=outfit(20, 400), fill=(220, 228, 245))

img.save(SAIDA, quality=95)
print("ok", SAIDA, "foto em x", XF)
