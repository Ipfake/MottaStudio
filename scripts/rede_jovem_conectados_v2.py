# Propósito: marca/foto de perfil da Rede Jovem "Conectados" v2, no modelo da logo da Abba Pai (Pinterest):
# palavra empilhada em serifada de alto contraste creme ("CONEC / TADOS", como "AB / BA"), apoio pequeno e
# espaçado, sobre foto quente e escura com granulação (mãos levantadas, sem rostos — foto já aprovada na
# arte da oferta). A v1 (vetor chapado, 3 opções) foi reprovada: "horrível".
# V1: modelo "AB/BA/PAI" (fundo escuro quente). V2: modelo do leão ("AB / pai / BA"): itálico entre as linhas, fundo dourado.
# Uso (da raiz): py -3.12 scripts/rede_jovem_conectados_v2.py
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = os.path.join(RAIZ, "fontes")
OUT = os.path.join(RAIZ, "rede_jovem_conectados")
FOTO = os.path.join(RAIZ, "membros da livres", "facebook-umaigrejabiblica-11_11_2026-G5xAbWxJ",
                    "this_profile's_activity_across_facebook", "posts", "media", "Fotos_495368702741223",
                    "1421939020084182.jpg")
N = 2160
CREME = (244, 232, 210)
BOD_B = "C:/Windows/Fonts/BOD_B.TTF"          # Bodoni MT Bold (serifada de alto contraste, como a da Abba)


def outfit(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), int(t)); f.set_variation_by_axes([w]); return f


def fraunces_it(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), int(t)); f.set_variation_by_axes([144, w, 100, 1]); return f


def fundo(tom, escurece, desfoque, y0=170):
    im = Image.open(FOTO).convert("RGB")
    w = im.width
    im = im.crop((0, y0, w, y0 + w)).resize((N, N), Image.LANCZOS).filter(ImageFilter.GaussianBlur(desfoque))
    a = np.asarray(im).astype(np.float32) / 255
    lum = a @ np.array([0.3, 0.59, 0.11], np.float32)
    # tom quente (duotone suave: sombras marrom-escuro → luzes no tom pedido)
    esc = np.array([22, 12, 8], np.float32) / 255
    cla = np.array(tom, np.float32) / 255
    g = np.clip(lum, 0, 1)[..., None] ** 1.05
    out = esc + g * (cla - esc)
    out = out * 0.75 + a * 0.25 * cla          # guarda um pouco da cor original, aquecida
    # mais contraste e brilho dourado nas luzes (menos sépia apagado)
    out = np.clip(out, 0, 1) ** 1.18
    brilho = np.clip((lum - 0.55) / 0.45, 0, 1)[..., None]
    out += brilho * np.array([0.30, 0.16, 0.02], np.float32)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    vin = 1 - 0.55 * np.clip(((xx - 0.5) ** 2 + (yy - 0.5) ** 2) / 0.5, 0, 1)
    out *= vin[..., None] * escurece
    out += np.random.default_rng(4).normal(0, 0.018, (N, N, 1))
    return Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8)).convert("RGBA")


def centro(d, cx, y, txt, f, cor, esp=0):
    tot = sum(d.textlength(c, font=f) for c in txt) + esp * (len(txt) - 1)
    b = d.textbbox((0, 0), txt, font=f)
    x = cx - tot / 2
    for c in txt:
        d.text((x, y - b[1]), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp
    return b[3] - b[1]


def sombra_texto(img, desenha):
    s = Image.new("RGBA", img.size, (0, 0, 0, 0)); desenha(ImageDraw.Draw(s), (10, 4, 0, 150))
    img.alpha_composite(s.filter(ImageFilter.GaussianBlur(18)))
    desenha(ImageDraw.Draw(img), CREME + (255,))


def v1():
    img = fundo((255, 160, 80), 0.78, 5)
    f = ImageFont.truetype(BOD_B, int(N * 0.235))
    fs = outfit(N * 0.030, 500)
    h = ImageDraw.Draw(img).textbbox((0, 0), "CONEC", font=f)
    hl = h[3] - h[1]
    gap = N * 0.03
    total = hl * 2 + gap + N * 0.06 + N * 0.03
    y = N / 2 - total / 2

    def desenha(d, cor):
        yy = y
        centro(d, N / 2, yy, "CONEC", f, cor, esp=N * 0.006); yy += hl + gap
        centro(d, N / 2, yy, "TADOS", f, cor, esp=N * 0.006); yy += hl + N * 0.06
        centro(d, N / 2, yy, "REDE JOVEM", fs, cor, esp=N * 0.022)
    sombra_texto(img, desenha)
    d = ImageDraw.Draw(img)
    centro(d, N / 2, N * 0.87, "IGREJA LIVRES EM CRISTO", outfit(N * 0.017, 500), CREME + (190,), esp=N * 0.010)
    return img


def v2():
    img = fundo((255, 186, 70), 0.95, 4, y0=120)
    f = ImageFont.truetype(BOD_B, int(N * 0.235))
    fi = fraunces_it(N * 0.16, 500)
    h = ImageDraw.Draw(img).textbbox((0, 0), "CONEC", font=f)
    hl = h[3] - h[1]
    gap = N * 0.11                                        # espaço para o itálico entre as linhas
    total = hl * 2 + gap
    y = N / 2 - total / 2 - N * 0.01

    def desenha(d, cor):
        centro(d, N / 2, y, "CONEC", f, cor, esp=N * 0.006)
        centro(d, N / 2, y + hl + gap, "TADOS", f, cor, esp=N * 0.006)
    sombra_texto(img, desenha)
    # "rede jovem" em itálico, sobreposto entre as linhas (como o "pai" da Abba)
    def desenha_it(d, cor):
        bi = d.textbbox((0, 0), "rede jovem", font=fi)
        d.text((N / 2 - (bi[2] - bi[0]) / 2 - bi[0], y + hl + gap / 2 - (bi[3] + bi[1]) / 2), "rede jovem", font=fi, fill=cor)
    s = Image.new("RGBA", img.size, (0, 0, 0, 0)); desenha_it(ImageDraw.Draw(s), (10, 4, 0, 170))
    img.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    desenha_it(ImageDraw.Draw(img), (255, 250, 240, 255))
    d = ImageDraw.Draw(img)
    centro(d, N / 2, N * 0.87, "IGREJA LIVRES EM CRISTO", outfit(N * 0.017, 500), CREME + (200,), esp=N * 0.010)
    return img


res = []
for nome, fn in (("conectados_v2_A_escuro", v1), ("conectados_v2_B_dourado", v2)):
    im = fn().convert("RGB").resize((1080, 1080), Image.LANCZOS)
    im.save(os.path.join(OUT, nome + ".jpg"), quality=94)
    res.append(im)

# prévia: grande + círculo de perfil + tamanho real (110 px)
prev = Image.new("RGB", (2 * 460 + 60, 640), (238, 236, 232)); dp = ImageDraw.Draw(prev)
for i, im in enumerate(res):
    m = Image.new("L", (420, 420), 0); ImageDraw.Draw(m).ellipse([0, 0, 419, 419], fill=255)
    prev.paste(im.resize((420, 420), Image.LANCZOS), (40 + i * 460, 20), m)
    m2 = Image.new("L", (110, 110), 0); ImageDraw.Draw(m2).ellipse([0, 0, 109, 109], fill=255)
    prev.paste(im.resize((110, 110), Image.LANCZOS), (40 + i * 460 + 155, 470), m2)
    dp.text((40 + i * 460 + 210, 605), "AB"[i], fill=(60, 60, 60), anchor="mm", font=outfit(26, 700))
prev.save(os.path.join(OUT, "comparacao_v2.png"))
print("ok")
