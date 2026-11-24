# Propósito: arte (thumbnail 1280x720) da ministração "Deus tem um plano mesmo quando você não entende"
# para o YouTube. Composição nova (faixa diagonal): painel off-white à esquerda com o título em azul,
# foto do pastor com a bandeira do Brasil à direita, recortada em diagonal. Visual claro (fora do "dark").
# Uso: python thumb_plano.py <pasta_projeto> <saida.png>
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
W, H = 1280, 720
AZUL_ESC, AZUL, OFF, VERM = (11, 31, 58), (30, 77, 140), (242, 239, 234), (219, 0, 0)
F = os.path.join(RAIZ, "fontes")


def outfit(tam, peso):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), tam)
    f.set_variation_by_axes([peso])
    return f


def fraunces_it(tam, peso=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), tam)
    f.set_variation_by_axes([min(144, tam), peso, 50, 1])
    return f


img = Image.new("RGB", (W, H), OFF)

# foto: recorte da cabeça até a barra da bandeira, ocupando a direita
foto = Image.open(os.path.join(RAIZ, "membros da livres", "pastor", "FB_IMG_1794265390118.jpg.jpeg")).convert("RGB")
X0, XB = 740, 600                          # diagonal: x no alto e x na base
larg = W - XB
alt = H
caixa_w = foto.width
caixa_h = int(caixa_w * alt / larg)
y0 = 330
foto = foto.crop((0, y0, caixa_w, y0 + caixa_h)).resize((larg, alt), Image.LANCZOS)
foto = ImageEnhance.Brightness(foto).enhance(1.06)
foto = ImageEnhance.Color(foto).enhance(1.05)
foto = foto.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
mascara = Image.new("L", (W, H), 0)
ImageDraw.Draw(mascara).polygon([(X0, 0), (W, 0), (W, H), (XB, H)], fill=255)
camada = Image.new("RGB", (W, H), OFF)
camada.paste(foto, (W - larg, 0))
img.paste(camada, (0, 0), mascara)

d = ImageDraw.Draw(img)
# borda da diagonal em azul (fio fino) para separar foto e painel
d.line([(X0, 0), (XB, H)], fill=AZUL, width=6)

# etiqueta
ML = 64
d.rectangle([ML, 92, ML + 34, 97], fill=VERM)
d.text((ML + 48, 84), "MINISTRAÇÃO", font=outfit(22, 700), fill=AZUL_ESC)

# título: duas linhas gigantes + frase em itálico serifado
t1 = outfit(104, 900)
d.text((ML - 4, 128), "DEUS TEM", font=t1, fill=AZUL_ESC)
d.text((ML - 4, 232), "UM PLANO", font=t1, fill=AZUL_ESC)
print('largura titulo', d.textlength('UM PLANO', font=t1) + ML)
it = fraunces_it(48, 500)
d.text((ML, 372), "mesmo quando", font=it, fill=AZUL)
d.text((ML, 428), "você não entende", font=it, fill=AZUL)

# referência e assinatura
d.text((ML, 524), "PROVÉRBIOS 19.21  ·  ISAÍAS 46.10", font=outfit(19, 600), fill=(90, 100, 118))
logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
logo.thumbnail((74, 74), Image.LANCZOS)
azul_logo = Image.new("RGBA", logo.size, AZUL_ESC + (255,))
# logo branca: usa o brilho como máscara para pintar em azul sobre o off-white
lum = logo.convert("L")
alfa = Image.composite(lum, Image.new("L", logo.size, 0), logo.getchannel("A"))
img.paste(azul_logo, (ML, 600), alfa)
d.text((ML + 90, 612), "IGREJA LIVRES EM CRISTO", font=outfit(20, 700), fill=AZUL_ESC)
d.text((ML + 90, 640), "@igrejalivres_em_cristo", font=outfit(18, 400), fill=(90, 100, 118))

img.save(SAIDA, quality=95)
print("ok", SAIDA)
