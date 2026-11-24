# Propósito: marca da Rede Jovem "Conectados" v3 — sistema completo (v1 vetor e v2 Abba simples reprovadas).
# Conceito: "Conectados" em Fraunces itálica Black macia (retrô/acolhedora, como as marcas de jovens do Pinterest);
# o "t" vira uma cruz vermelha inclinada no ângulo da itálica (Cristo no centro da conexão) e uma linha vermelha
# contínua liga a primeira à última letra por baixo ("conectados"). Apoio em Archivo extra-larga.
# Gera: marca principal (clara e negativa), selo de perfil, monograma, aplicação em foto (modelo Abba Pai)
# e um painel da marca com tudo + paleta.
# Uso (da raiz): py -3.12 scripts/rede_jovem_marca_v3.py
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = os.path.join(RAIZ, "fontes")
OUT = os.path.join(RAIZ, "rede_jovem_conectados", "v3")
os.makedirs(OUT, exist_ok=True)
FOTO = os.path.join(RAIZ, "membros da livres", "facebook-umaigrejabiblica-11_11_2026-G5xAbWxJ",
                    "this_profile's_activity_across_facebook", "posts", "media", "Fotos_495368702741223",
                    "1421939020084182.jpg")
MAR, AZUL, VERM, CREME, PAPEL = (14, 33, 66), (30, 77, 140), (226, 43, 42), (246, 238, 222), (241, 233, 218)
INCL = math.tan(math.radians(11))      # inclinação da itálica da Fraunces


def fr_it(t, w=900):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), int(t)); f.set_variation_by_axes([144, w, 100, 1]); return f


def arch(t, w=900, wd=125):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), int(t)); f.set_variation_by_axes([w, wd]); return f


def espacado(d, x, y, txt, f, cor, esp, ancora="c"):
    tot = sum(d.textlength(c, font=f) for c in txt) + esp * (len(txt) - 1)
    b = d.textbbox((0, 0), txt, font=f)
    x0 = x - tot / 2 if ancora == "c" else x
    for c in txt:
        d.text((x0, y - b[1]), c, font=f, fill=cor); x0 += d.textlength(c, font=f) + esp
    return tot, b[3] - b[1]


def papel(w, h, cor, seed=1, forca=5.0):
    a = np.full((h, w, 3), cor, np.float32)
    a += np.random.default_rng(seed).normal(0, forca, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def palavra(tam, cor, cor_cruz, cor_linha, linha=True):
    """Desenha a palavra-marca 'Conec✝ados' + linha de conexão; devolve RGBA recortado."""
    f = fr_it(tam)
    W, H = int(tam * 6.2), int(tam * 2.0)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x0, base = tam * 0.25, tam * 1.15                       # base = linha de base
    asc = f.getmetrics()[0]
    yt = base - asc
    d.text((x0, yt), "Conec", font=f, fill=cor)
    xt = x0 + d.textlength("Conec", font=f)
    adv_t = d.textlength("Conect", font=f) - d.textlength("Conec", font=f)
    d.text((x0 + d.textlength("Conect", font=f), yt), "ados", font=f, fill=cor)
    # cruz no lugar do t: altura do ascendente do "d", espessura da haste
    bd = d.textbbox((x0, yt), "d", font=f)
    topo = bd[1]
    bl = d.textbbox((0, 0), "l", font=f); haste = (bl[2] - bl[0]) * 0.50
    h_cruz = (base - topo) * 1.04
    cruz = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(cruz)
    cx = xt + adv_t * 0.60
    r = haste * 0.32
    dc.rounded_rectangle([cx - haste / 2, base - h_cruz, cx + haste / 2, base], r, fill=cor_cruz)
    by = base - h_cruz * 0.71
    braco = haste * 2.9                                   # braço bem visível (a cruz precisa ler como cruz)
    dc.rounded_rectangle([cx - braco / 2, by - haste * 0.40, cx + braco / 2, by + haste * 0.40], r, fill=cor_cruz)
    # inclina a cruz no ângulo da itálica (em torno da linha de base)
    cruz = cruz.transform(cruz.size, Image.AFFINE, (1, INCL, -INCL * base, 0, 1, 0), resample=Image.BICUBIC)
    img.alpha_composite(cruz)
    if linha:
        # linha de conexão: curva suave afinando nas pontas, da base do "C" até depois do "s"
        bb = img.getbbox()
        xa, xb = bb[0] + tam * 0.18, bb[2] - tam * 0.02
        ya = base + tam * 0.16
        pts_c, pts_b = [], []
        n = 160
        for i in range(n + 1):
            u = i / n
            x = xa + (xb - xa) * u
            y = ya + math.sin(u * math.pi) * tam * 0.07 - (u ** 6) * tam * 0.30   # leve barriga + subida no fim
            esp = tam * 0.045 * math.sin(math.pi * min(1, u * 1.15)) ** 0.7 + tam * 0.004
            pts_c.append((x, y - esp / 2)); pts_b.append((x, y + esp / 2))
        ImageDraw.Draw(img).polygon(pts_c + pts_b[::-1], fill=cor_linha)
    return img.crop(img.getbbox())


def lockup(larg, cor, cor_cruz, cor_linha, cor_apoio, fundo=None, sub=True):
    """Bloco: REDE JOVEM (Archivo larga) / palavra-marca / IGREJA LIVRES EM CRISTO, centralizado."""
    pm = palavra(400, cor, cor_cruz, cor_linha)
    k = larg / pm.width
    pm = pm.resize((int(pm.width * k), int(pm.height * k)), Image.LANCZOS)
    fa = arch(larg * 0.040, 800, 125)
    fb = arch(larg * 0.024, 700, 125)
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    h_a = tmp.textbbox((0, 0), "REDE JOVEM", font=fa)[3] - tmp.textbbox((0, 0), "REDE JOVEM", font=fa)[1]
    h_b = tmp.textbbox((0, 0), "IGREJA", font=fb)[3] - tmp.textbbox((0, 0), "IGREJA", font=fb)[1]
    g1, g2 = larg * 0.045, larg * 0.05
    H = int(h_a + g1 + pm.height + (g2 + h_b if sub else 0)) + 4
    W = int(larg) + 4
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    espacado(d, W / 2, 0, "REDE JOVEM", fa, cor_apoio, larg * 0.018)
    img.alpha_composite(pm, (int(W / 2 - pm.width / 2), int(h_a + g1)))
    if sub:
        espacado(d, W / 2, h_a + g1 + pm.height + g2, "IGREJA LIVRES EM CRISTO", fb, cor_apoio, larg * 0.011)
    return img


def monograma(tam, cor, cor_cruz):
    """'C' itálico Black com a cruz no vão."""
    f = fr_it(tam)
    img = Image.new("RGBA", (int(tam * 1.4), int(tam * 1.4)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    b = d.textbbox((0, 0), "C", font=f)
    x, y = img.width / 2 - (b[0] + b[2]) / 2, img.height / 2 - (b[1] + b[3]) / 2
    d.text((x, y), "C", font=f, fill=cor)
    cx, cy = img.width / 2 + tam * 0.06, img.height / 2
    hc, hs = tam * 0.42, tam * 0.085
    cr = Image.new("RGBA", img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(cr)
    dc.rounded_rectangle([cx - hs / 2, cy - hc / 2, cx + hs / 2, cy + hc / 2], hs * 0.3, fill=cor_cruz)
    by = cy - hc / 2 + hc * 0.32
    dc.rounded_rectangle([cx - hc * 0.30, by - hs * 0.42, cx + hc * 0.30, by + hs * 0.42], hs * 0.3, fill=cor_cruz)
    cr = cr.transform(cr.size, Image.AFFINE, (1, INCL, -INCL * (cy + hc / 2), 0, 1, 0), resample=Image.BICUBIC)
    img.alpha_composite(cr)
    return img.crop(img.getbbox())


def selo(N):
    """Foto de perfil: círculo azul-marinho, texto circular em Archivo larga, monograma no centro."""
    img = papel(N, N, MAR, seed=3, forca=4)
    d = ImageDraw.Draw(img)
    cx = cy = N / 2
    d.ellipse([cx - N * 0.335, cy - N * 0.335, cx + N * 0.335, cy + N * 0.335], outline=CREME + (90,), width=max(2, int(N * 0.003)))
    txt = "REDE JOVEM  ✦  CONECTADOS  ✦  "
    f = arch(N * 0.042, 800, 125)
    rr = N * 0.39
    larg = [d.textlength(c, font=f) for c in txt]
    esp = (2 * math.pi * rr - sum(larg)) / len(txt)
    w_ini = sum(larg[:10]) + esp * 9
    ang = -math.pi / 2 - (w_ini / 2) / rr
    for c, w in zip(txt, larg):
        meio = ang + (w / 2) / rr
        if c.strip():
            t = Image.new("RGBA", (int(N * 0.09), int(N * 0.09)), (0, 0, 0, 0))
            cor = VERM + (255,) if c == "✦" else CREME + (255,)
            fc = f if c != "✦" else ImageFont.truetype("C:/Windows/Fonts/seguisym.ttf", int(N * 0.032))
            ImageDraw.Draw(t).text((t.width / 2, t.height / 2), c, font=fc, fill=cor, anchor="mm")
            t = t.rotate(-math.degrees(meio) - 90, resample=Image.BICUBIC)
            img.alpha_composite(t, (int(cx + rr * math.cos(meio) - t.width / 2), int(cy + rr * math.sin(meio) - t.height / 2)))
        ang += (w + esp) / rr
    m = monograma(N * 0.50, CREME, VERM)
    img.alpha_composite(m, (int(cx - m.width / 2), int(cy - m.height / 2)))
    return img


def foto_quente(w, h):
    im = Image.open(FOTO).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x0, y0 = (im.width - w) // 2, int((im.height - h) * 0.35)
    im = im.crop((x0, y0, x0 + w, y0 + h)).filter(ImageFilter.GaussianBlur(w * 0.004))
    a = np.asarray(im).astype(np.float32) / 255
    lum = a @ np.array([0.3, 0.59, 0.11], np.float32)
    esc, cla = np.array([20, 10, 6], np.float32) / 255, np.array([255, 168, 84], np.float32) / 255
    out = esc + np.clip(lum, 0, 1)[..., None] ** 1.1 * (cla - esc)
    out = np.clip(out, 0, 1) ** 1.15
    out += np.clip((lum - 0.55) / 0.45, 0, 1)[..., None] * np.array([0.3, 0.16, 0.02], np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    out *= (1 - 0.5 * np.clip(((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) / 0.5, 0, 1))[..., None] * 0.85
    out += np.random.default_rng(8).normal(0, 0.02, (h, w, 1))
    return Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8)).convert("RGBA")


def cola_centro(base, peca, cx, cy):
    base.alpha_composite(peca, (int(cx - peca.width / 2), int(cy - peca.height / 2)))


def cartao(w, h, raio, conteudo):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], raio, fill=255)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); out.paste(conteudo, (0, 0), m); return out


# ---------------- peças avulsas (1080)
claro = papel(1080, 1080, PAPEL)
cola_centro(claro, lockup(820, MAR, VERM, VERM, AZUL), 540, 540)
claro.convert("RGB").save(os.path.join(OUT, "marca_principal_clara.png"))

negativo = papel(1080, 1080, MAR, seed=2, forca=4)
cola_centro(negativo, lockup(820, CREME, VERM, VERM, (170, 196, 236)), 540, 540)
negativo.convert("RGB").save(os.path.join(OUT, "marca_principal_negativa.png"))

perfil = selo(1080)
perfil.convert("RGB").save(os.path.join(OUT, "foto_perfil_instagram.png"))

aplic = foto_quente(1080, 1350)
cola_centro(aplic, lockup(860, CREME, VERM, VERM, CREME), 540, 640)
aplic.convert("RGB").save(os.path.join(OUT, "aplicacao_foto_1080x1350.jpg"), quality=94)

# ---------------- painel da marca 1920x1200
P = papel(1920, 1200, (232, 224, 208), seed=9, forca=4)
g, R = 28, 30
# coluna esquerda: marca principal grande
c1 = papel(1060, 700, PAPEL, seed=11); cola_centro(c1, lockup(820, MAR, VERM, VERM, AZUL), 530, 350)
P.alpha_composite(cartao(1060, 700, R, c1), (g * 2, g * 2))
# direita alto: aplicação em foto (recorte horizontal)
fq = foto_quente(712, 700); cola_centro(fq, lockup(560, CREME, VERM, VERM, CREME, sub=False), 356, 360)
P.alpha_composite(cartao(712, 700, R, fq), (g * 2 + 1060 + g, g * 2))
# baixo: negativo, perfil, monograma, paleta
yb, hb = g * 2 + 700 + g, 1200 - (g * 2 + 700 + g) - g * 2
c3 = papel(560, hb, MAR, seed=12, forca=4); cola_centro(c3, lockup(440, CREME, VERM, VERM, (170, 196, 236), sub=False), 280, hb / 2)
P.alpha_composite(cartao(560, hb, R, c3), (g * 2, yb))
c4 = papel(380, hb, PAPEL, seed=13)
s = selo(int(hb * 0.82)); mk = Image.new("L", s.size, 0); ImageDraw.Draw(mk).ellipse([0, 0, s.width - 1, s.height - 1], fill=255)
sc = Image.new("RGBA", s.size, (0, 0, 0, 0)); sc.paste(s, (0, 0), mk); cola_centro(c4, sc, 190, hb / 2)
P.alpha_composite(cartao(380, hb, R, c4), (g * 2 + 560 + g, yb))
c5 = papel(300, hb, VERM, seed=14, forca=4); cola_centro(c5, monograma(hb * 0.62, CREME, MAR), 150, hb / 2)
P.alpha_composite(cartao(300, hb, R, c5), (g * 2 + 560 + g + 380 + g, yb))
# paleta
xp = g * 2 + 560 + g + 380 + g + 300 + g
wp = 1920 - g * 2 - xp
dP = ImageDraw.Draw(P)
cores = [(MAR, "#0E2142"), (AZUL, "#1E4D8C"), (VERM, "#E22B2A"), (CREME, "#F6EEDE")]
hc = (hb - g * 3) / 4
fl = arch(15, 700, 110)
for i, (c, hx) in enumerate(cores):
    y0 = yb + i * (hc + g)
    dP.rounded_rectangle([xp, y0, xp + wp, y0 + hc], 18, fill=c + (255,), outline=(0, 0, 0, 25) if c == CREME else None)
    dP.text((xp + 18, y0 + hc / 2), hx, font=fl, fill=(MAR if c == CREME else CREME) + (255,), anchor="lm")
P.convert("RGB").save(os.path.join(OUT, "painel_marca_conectados.png"))

# prévia do perfil no tamanho real
pv = Image.new("RGB", (560, 300), (250, 250, 250)); mk = Image.new("L", (240, 240), 0); ImageDraw.Draw(mk).ellipse([0, 0, 239, 239], fill=255)
pv.paste(perfil.convert("RGB").resize((240, 240), Image.LANCZOS), (30, 30), mk)
mk2 = Image.new("L", (110, 110), 0); ImageDraw.Draw(mk2).ellipse([0, 0, 109, 109], fill=255)
pv.paste(perfil.convert("RGB").resize((110, 110), Image.LANCZOS), (330, 95), mk2)
pv.save(os.path.join(OUT, "conferencia_perfil.png"))
print("ok")
