# Propósito: agenda semanal da Livres seguindo o Projeto de Identidade Visual (contexto geral):
# azul profundo + branco + neutros, uma família tipográfica (Outfit), cor cinematográfica consistente,
# espaço vazio intencional e uma linguagem própria para cada programação dentro do mesmo sistema.
# Uso: python agenda_identidade.py <raiz_projeto>
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = sys.argv[1]
SAIDA = os.path.join(RAIZ, "posts_agenda_semanal")
MEMB = os.path.join(RAIZ, "membros da livres")
FONTES = os.path.join(RAIZ, "fontes")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
os.makedirs(SAIDA, exist_ok=True)
W, H, M = 1080, 1350, 64
AZUL = (11, 31, 58)          # #0B1F3A
AZUL2 = (30, 77, 140)        # #1E4D8C
BRANCO = (255, 255, 255)
OFF = (242, 239, 234)        # #F2EFEA
GRAFITE = (20, 22, 26)       # #14161A
CINZA = (138, 147, 163)      # #8A93A3
VERM = (219, 0, 0)           # #DB0000 (só detalhe)
INSTA = "@igrejalivres_em_cristo"


def fo(t, peso=800):
    f = ImageFont.truetype(os.path.join(FONTES, "Outfit-VF.ttf"), t)
    f.set_variation_by_axes([peso])
    return f


def abrir(rel):
    return Image.open(os.path.join(MEMB, rel)).convert("RGB")


def cinema(img, sat=0.88, contraste=1.08, frio=1.0, gama=1.0):
    """Cor cinematográfica do sistema: sombras azuladas, pele natural, saturação contida."""
    a = np.asarray(img).astype(np.float32) / 255
    a = a ** (1 / gama)
    a = np.clip((a - 0.5) * contraste + 0.5, 0, 1)
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * sat
    sombra = (1 - lum) ** 2                                   # só nas sombras
    a[..., 2:3] += 0.06 * frio * sombra
    a[..., 0:1] -= 0.03 * frio * sombra
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def cobrir(img, w, h, cx=0.5, cy=0.5):
    s = max(w / img.width, h / img.height)
    r = img.resize((int(img.width * s + 0.5), int(img.height * s + 0.5)), Image.LANCZOS)
    x = int(min(max(cx * r.width - w / 2, 0), r.width - w))
    y = int(min(max(cy * r.height - h / 2, 0), r.height - h))
    return r.crop((x, y, x + w, y + h))


def degrade(w, h, cor, a0, a1, y0=0, y1=None, horizontal=False):
    n = w if horizontal else h
    y1 = n if y1 is None else y1
    v = np.zeros(n, np.float32)
    v[y0:y1] = np.linspace(a0, a1, y1 - y0)
    v[y1:] = a1
    v[:y0] = a0
    alfa = np.tile(v, (h, 1)) if horizontal else np.tile(v[:, None], (1, w))
    c = Image.new("RGBA", (w, h), cor + (0,))
    c.putalpha(Image.fromarray(alfa.astype(np.uint8)))
    return c


def texto(d, xy, t, f, cor, esp=0, ancora="l"):
    x, y = xy
    tot = sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1)
    x = x - tot / 2 if ancora == "c" else (x - tot if ancora == "r" else x)
    for c in t:
        d.text((x, y), c, font=f, fill=cor)
        x += d.textlength(c, font=f) + esp
    return tot


def assinatura(img, cor=BRANCO, y=None, centro=False, logo_tam=72):
    """Assinatura do sistema: logo + @ da igreja."""
    y = H - M - logo_tam if y is None else y
    lg = Image.open(LOGO).convert("RGBA").resize((logo_tam, logo_tam), Image.LANCZOS)
    if cor != BRANCO:
        a = lg.getchannel("A")
        lg = Image.new("RGBA", lg.size, cor + (0,))
        lg.putalpha(a)
    d = ImageDraw.Draw(img)
    f = fo(26, 500)
    if centro:
        img.alpha_composite(lg, ((W - logo_tam) // 2, y))
        texto(d, (W / 2, y + logo_tam + 14), INSTA, f, cor, ancora="c")
    else:
        img.alpha_composite(lg, (W - M - logo_tam, y))
        texto(d, (W - M - logo_tam - 20, y + logo_tam / 2 - 16), INSTA, f, cor, ancora="r")


def salvar(img, nome):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(1).normal(0, 1.4, a.shape[:2])[..., None]     # granulação mínima
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


# ================================================================== 1. CAPA: PROGRAMAÇÃO DA SEMANA
img = Image.new("RGBA", (W, H), AZUL + (255,))
igreja = cinema(abrir("membro/FB_IMG_1794265348231.jpg.jpeg"), sat=0.0)          # foto em P&B, só textura
topo = cobrir(igreja, W, 560, cy=0.45).convert("L")
duo = Image.merge("RGB", [topo.point(lambda v: int(11 + v * 0.35)), topo.point(lambda v: int(31 + v * 0.45)),
                          topo.point(lambda v: int(58 + v * 0.6))]).convert("RGBA")
img.alpha_composite(duo, (0, 0))
img = Image.alpha_composite(img, degrade(W, H, AZUL, 0, 255, 260, 560))
d = ImageDraw.Draw(img)
texto(d, (M, 330), "PROGRAMAÇÃO", fo(30, 600), (170, 190, 220), esp=8)
texto(d, (M - 6, 372), "Agenda", fo(150, 800), BRANCO, esp=-3)
texto(d, (M - 6, 520), "semanal", fo(150, 300), BRANCO, esp=-3)
d.line((M, 712, M + 60, 712), fill=VERM, width=5)
linhas = [("TERÇA", "Sala de Oração", "19:30"),
          ("QUINTA", "Culto Imersão", "19:30"),
          ("SÁBADO 14/11", "Feijoada da Livres", ""),
          ("DOMINGO", "Culto de Domingo", "18:00")]
y = 770
for dia, prog, hora in linhas:
    texto(d, (M, y), dia, fo(26, 600), (170, 190, 220), esp=5)
    texto(d, (M, y + 36), prog, fo(46, 600), BRANCO)
    if hora:
        texto(d, (W - M, y + 30), hora, fo(52, 300), BRANCO, ancora="r")
    y += 112
    d.line((M, y - 18, W - M, y - 18), fill=(52, 72, 102), width=1)
texto(d, (M, H - M - 30), "ARRASTE PARA O LADO  →", fo(24, 600), (170, 190, 220), esp=4)
assinatura(img)
salvar(img, "01_agenda_semanal.jpg")

# ================================================================== 2. CULTO DE DOMINGO (editorial)
foto = cinema(abrir("membro/FB_IMG_1794265999069.jpg.jpeg"), sat=0.8, frio=1.2)
img = cobrir(foto, W, H, cx=0.30, cy=0.45).convert("RGBA")
img = Image.alpha_composite(img, degrade(W, H, AZUL, 0, 235, 520, 1150))
img = Image.alpha_composite(img, degrade(W, H, AZUL, 120, 0, 0, 260))
d = ImageDraw.Draw(img)
texto(d, (M, M + 4), "IGREJA LIVRES EM CRISTO", fo(24, 600), BRANCO, esp=6)
texto(d, (M - 4, 830), "Culto de", fo(84, 300), BRANCO, esp=-2)
texto(d, (M - 6, 910), "Domingo", fo(170, 800), BRANCO, esp=-5)
d.line((M, 1110, M + 60, 1110), fill=VERM, width=5)
texto(d, (M, 1140), "DOMINGO", fo(24, 600), (190, 205, 230), esp=6)
texto(d, (M, 1172), "18:00", fo(56, 600), BRANCO)
texto(d, (W - M, 1150), "Rua Dr. Oswaldo Terra, nº 55", fo(26, 500), BRANCO, ancora="r")
texto(d, (W - M, 1186), "Centro • Valença", fo(26, 500), (190, 205, 230), ancora="r")
lg = Image.open(LOGO).convert("RGBA").resize((72, 72), Image.LANCZOS)
img.alpha_composite(lg, (W - M - 72, M - 10))
salvar(img, "02_culto_domingo.jpg")

# ================================================================== 3. SALA DE ORAÇÃO (silenciosa)
img = Image.new("RGBA", (W, H), OFF + (255,))
foto = cinema(abrir("membro/FB_IMG_1794265966125.jpg.jpeg"), sat=0.55, frio=1.4, gama=1.05)
img.alpha_composite(cobrir(foto, W, 780, cx=0.62, cy=0.40).convert("RGBA"), (0, 0))
d = ImageDraw.Draw(img)
texto(d, (M, 850), "TERÇA-FEIRA", fo(26, 600), AZUL2, esp=7)
texto(d, (M - 4, 890), "Sala de Oração", fo(108, 800), AZUL, esp=-3)
d.line((M, 1050, W - M, 1050), fill=(205, 203, 198), width=2)
texto(d, (M, 1080), "19:30 — 20:30", fo(48, 500), AZUL)
d.line((M, 1160, M + 60, 1160), fill=VERM, width=5)        # detalhe vermelho (mesmo traço dos outros posts)
assinatura(img, cor=AZUL)
salvar(img, "03_sala_de_oracao.jpg")

# ================================================================== 4. CULTO IMERSÃO (imersiva, central)
foto = cinema(abrir("membro/FB_IMG_1794265934315.jpg.jpeg"), sat=0.95, frio=1.6)   # jovem em adoração (a foto da guitarra saiu da pasta)
img = cobrir(foto, W, H, cx=0.5, cy=0.38).convert("RGBA")
img = Image.alpha_composite(img, degrade(W, H, (6, 14, 32), 0, 225, 620, 1080))
img = Image.alpha_composite(img, degrade(W, H, (6, 14, 32), 140, 0, 0, 300))
d = ImageDraw.Draw(img)
lg = Image.open(LOGO).convert("RGBA").resize((72, 72), Image.LANCZOS)
img.alpha_composite(lg, ((W - 72) // 2, M))
texto(d, (W / 2, 880), "CULTO", fo(30, 600), (170, 195, 235), esp=14, ancora="c")
f = fo(300, 800)
esc = (W - 2 * M) / (sum(d.textlength(c, font=f) for c in "IMERSÃO") + 6 * -6)
texto(d, (W / 2, 912), "IMERSÃO", fo(int(300 * esc), 800), BRANCO, esp=int(-6 * esc), ancora="c")
texto(d, (W / 2, 1172), "QUINTA-FEIRA  •  19:30", fo(34, 500), BRANCO, esp=4, ancora="c")
texto(d, (W / 2, H - M - 26), INSTA, fo(26, 500), (170, 195, 235), ancora="c")
salvar(img, "04_culto_imersao.jpg")

# ================================================================== 5. FEIJOADA (evento, claro e acolhedor)
img = Image.new("RGBA", (W, H), OFF + (255,))
orig = abrir("FB_IMG_1794266182005.jpg.jpeg")
x0c, y0c = 215, 630
prato = orig.crop((x0c, y0c, 870, 1075))
pa = np.asarray(prato).astype(np.int32)
fora = (pa[..., 0] - pa[..., 1] > 70) & (pa[..., 0] - pa[..., 2] > 70)
fora |= (pa[..., 0] < 120) & (pa[..., 1] < 50) & (pa[..., 2] < 45) & (np.arange(pa.shape[0])[:, None] < 120)
yy, xx = np.mgrid[0:pa.shape[0], 0:pa.shape[1]]
fora |= (xx - (855 - x0c)) ** 2 + (yy - (760 - y0c)) ** 2 < 104 ** 2
fora |= (xx < 120) & (yy < 220) & (pa.mean(axis=2) < 100)
mpa = cv2.morphologyEx((~fora).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(mpa)
maior = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
mk = Image.fromarray(((lab == maior) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
s = 820 / prato.width
pr = prato.resize((int(prato.width * s), int(prato.height * s)), Image.LANCZOS).convert("RGBA")
mk = mk.resize(pr.size, Image.LANCZOS)
pr.putalpha(mk)
px, py = (W - pr.width) // 2, 500
sa = Image.new("L", (W, H), 0)
sa.paste(mk, (px + 10, py + 30))
sombra = Image.new("RGBA", (W, H), (11, 31, 58, 0))
sombra.putalpha(sa.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.35)))
img = Image.alpha_composite(img, sombra)
img.alpha_composite(pr, (px, py))
# selo azul da data sobre o ponto onde ficava o selo antigo do post
sx, sy = int(px + (855 - x0c) * s), int(py + (760 - y0c) * s)
d = ImageDraw.Draw(img)
d.ellipse((sx - 118, sy - 118, sx + 118, sy + 118), fill=AZUL)
d.text((sx, sy - 16), "14/11", font=fo(76, 800), fill=BRANCO, anchor="mm")
d.text((sx, sy + 44), "SÁBADO", font=fo(24, 600), fill=(170, 190, 220), anchor="mm")
texto(d, (M, M + 4), "EVENTO DA IGREJA", fo(24, 600), AZUL2, esp=6)
texto(d, (M - 4, 120), "Feijoada", fo(150, 800), AZUL, esp=-4)
texto(d, (M - 2, 290), "completa da Livres", fo(64, 400), AZUL, esp=-1)
d.line((M, 1080, W - M, 1080), fill=(205, 203, 198), width=2)
texto(d, (M, 1110), "Feijoada, arroz, farofa de couve", fo(36, 500), AZUL)
texto(d, (M, 1166), "FAÇA SEU PEDIDO", fo(26, 700), VERM, esp=5)
assinatura(img, cor=AZUL)
salvar(img, "05_feijoada.jpg")
