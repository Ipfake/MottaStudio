# Propósito: carrossel "Dezembro na Livres" (1080x1350) com a agenda de dezembro da Agenda IBMLC 2026,
# no mesmo estilo do carrossel de novembro (referência Abba Pai), usando as fotos ORIGINAIS da pasta
# "membros da livres" (sem filtro de melhoria; só um ajuste leve de cor).
# Uso: python posts_dez.py <raiz_projeto>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = sys.argv[1]
SAIDA = os.path.join(RAIZ, "posts_agenda_semanal")
MEMB = os.path.join(RAIZ, "membros da livres")
FONTES = os.path.join(RAIZ, "fontes")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
os.makedirs(SAIDA, exist_ok=True)
W, H = 1080, 1350
CREME = (241, 233, 220)
LARANJA = (228, 128, 80)
MARROM_E = (26, 19, 16)
MARROM_C = (118, 58, 32)

F = {   # fotos escolhidas (originais) -- agenda semanal
    "capa": "pastor/FB_IMG_1794265380306.jpg.jpeg",        # pastor de braço erguido, palco com fumaça
    "calend": "membro/FB_IMG_1794265432415.jpg.jpeg",      # ministro de louvor com violão
    "tema": "membro/FB_IMG_1794253785064.jpg.jpeg",        # membro olhando para cima, adorando
    "monte": "membro/FB_IMG_1794265934315.jpg.jpeg",       # jovem adorando de mãos abertas
    "ceia": "membro/FB_IMG_1794254068275.jpg.jpeg",        # cálice da ceia
    "adoracao": "membro/FB_IMG_1794265432415.jpg.jpeg",    # ministro de louvor com violão
    "pastores": "pastor/FB_IMG_1794254012607.jpg.jpeg",    # pastor no púlpito
    "virada": "membro/FB_IMG_1794265348231.jpg.jpeg",      # igreja em adoração
}


def _outfit(t, peso):
    f = ImageFont.truetype(os.path.join(FONTES, "Outfit-VF.ttf"), t)
    f.set_variation_by_axes([peso])
    return f


def _fraunces(t, peso=800):
    f = ImageFont.truetype(os.path.join(FONTES, "Fraunces-Italic-VF.ttf"), t)
    f.set_variation_by_axes([144, peso, 100, 0])
    return f


def f_black(t): return _outfit(t, 850)
def f_bold(t): return _outfit(t, 700)
def f_semi(t): return _outfit(t, 500)
def f_leve(t): return _outfit(t, 300)
def f_serif(t): return _fraunces(t)
def f_hebr(t): return ImageFont.truetype("C:/Windows/Fonts/timesbd.ttf", t)


def foto(chave, quente=0.5, sat=0.95, gama=1.0):
    """Abre a foto original e aplica só um ajuste leve de cor (sem nitidez/redução de ruído)."""
    img = Image.open(os.path.join(MEMB, F[chave])).convert("RGB")
    a = np.asarray(img).astype(np.float32) / 255
    a = a ** (1 / gama)
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * sat
    a[..., 0] *= 1 + 0.05 * quente
    a[..., 2] *= 1 - 0.08 * quente
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def cobrir(img, w, h, cx=0.5, cy=0.5):
    s = max(w / img.width, h / img.height)
    r = img.resize((int(img.width * s + 0.5), int(img.height * s + 0.5)), Image.LANCZOS)
    x = int(min(max(cx * r.width - w / 2, 0), r.width - w))
    y = int(min(max(cy * r.height - h / 2, 0), r.height - h))
    return r.crop((x, y, x + w, y + h))


def camada_alfa(w, h, cor, alfas):
    c = Image.new("RGBA", (w, h), cor + (0,))
    c.putalpha(Image.fromarray(np.repeat(np.asarray(alfas, np.uint8)[:, None], w, axis=1)))
    return c


def rampa(h, ini, fim, a0, a1):
    a = np.zeros(h)
    a[ini:fim] = np.linspace(a0, a1, fim - ini)
    a[fim:] = a1
    return a


def degrade_vertical(w, h, c1, c2):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(c1, np.float32) * (1 - t) + np.array(c2, np.float32) * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8)).convert("RGBA")


def larg(d, t, f, esp=0):
    return sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1) if t else 0


def escrever(d, xy, t, f, cor, esp=0, ancora="l"):
    x, y = xy
    tot = larg(d, t, f, esp)
    x = x - tot / 2 if ancora == "c" else (x - tot if ancora == "r" else x)
    for c in t:
        d.text((x, y), c, font=f, fill=cor)
        x += d.textlength(c, font=f) + esp


def cartao(base, img, caixa, raio=30):
    x0, y0, x1, y1 = caixa
    m = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), raio, fill=255)
    base.paste(img.convert("RGBA"), (x0, y0), m)


def logo(img, tam=88, x=None, y=None):
    lg = Image.open(LOGO).convert("RGBA").resize((tam, tam), Image.LANCZOS)
    img.alpha_composite(lg, (W - tam - 50 if x is None else x, H - tam - 50 if y is None else y))


def salvar(img, nome):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(3).normal(0, 1.6, a.shape[:2])[..., None]   # granulação bem leve
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


def fundo_quente():
    img = degrade_vertical(W, H, MARROM_E, MARROM_C)
    return Image.alpha_composite(img, camada_alfa(W, H, (190, 95, 50), np.linspace(0, 110, H)))


def cartao_evento(foto_img, w, h, data, linha1, linha2, sub=None, lado="dir", cx=0.5, cy=0.5):
    """Cartão com foto e texto (sans + serifada itálica) do lado indicado, como nas referências."""
    c = cobrir(foto_img, w, h, cx, cy).convert("RGBA")
    g = np.zeros(w)
    if lado == "dir":
        g[int(w * 0.36):int(w * 0.66)] = np.linspace(0, 220, int(w * 0.66) - int(w * 0.36))
        g[int(w * 0.66):] = 220
    else:
        g[:int(w * 0.34)] = 220
        g[int(w * 0.34):int(w * 0.64)] = np.linspace(220, 0, int(w * 0.64) - int(w * 0.34))
    s = Image.new("RGBA", (w, h), (22, 15, 12, 0))
    s.putalpha(Image.fromarray(np.tile(g, (h, 1)).astype(np.uint8)))
    c = Image.alpha_composite(c, s)
    d = ImageDraw.Draw(c)
    x, anc = (w - 50, "r") if lado == "dir" else (50, "l")
    y = h / 2 - (95 if sub else 75)
    escrever(d, (x, y - 10), data, f_bold(28), CREME, esp=1, ancora=anc)
    escrever(d, (x, y + 30), linha1, f_black(76), CREME, esp=-3, ancora=anc)
    d.text((x, y + 104), linha2, font=f_serif(76), fill=CREME, anchor="ra" if lado == "dir" else "la")
    if sub:
        escrever(d, (x, y + 200), sub, f_semi(26), CREME, ancora=anc)
    return c



# ==================================================================================================
# Agenda semanal no estilo Abba Pai (refeita): foto colorida quente em tela cheia, título com
# sans pesada + serifada itálica, textos pequenos nos cantos. Fotos diferentes da versão colagem.
F = {
    "capa": "pastor/FB_IMG_1794266069341.jpg.jpeg",      # pastor sorrindo com microfone (2048x1365)
    "domingo": "membro/FB_IMG_1794265999069.jpg.jpeg",   # casal ouvindo a palavra (2048x1365)
    "oracao": "membro/FB_IMG_1794265966125.jpg.jpeg",    # irmãos orando, mão no peito (2048x1540)
    "imersao": "membro/FB_IMG_1794265434550.jpg.jpeg",   # ministro com guitarra (1365x2048)
    "prato": "FB_IMG_1794266182005.jpg.jpeg",            # post original da feijoada (prato)
}


def cantos(img, esq, dir_, y=1222):
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(esq):
        escrever(d, (60, y + i * 38), ln, f_bold(30), CREME)
    for i, ln in enumerate(dir_):
        escrever(d, (W - 60, y + i * 38), ln, f_bold(30), CREME, ancora="r")


def titulo_duplo(d, x, y, sans, serif, tam_s=110, tam_f=124, ancora="l"):
    """'Culto de' (sans pesada) + 'Domingo' (serifada itálica), como 'Café com o pastor'."""
    escrever(d, (x, y), sans, f_black(tam_s), CREME, esp=-4, ancora=ancora)
    a = {"l": "la", "r": "ra", "c": "ma"}[ancora]
    d.text((x, y + int(tam_s * 0.98)), serif, font=f_serif(tam_f), fill=CREME, anchor=a)


# ---------------------------------------------------------------- 1. CAPA "AGENDA SEMANAL"
img = cobrir(foto("capa", quente=0.7), W, H, cx=0.40, cy=0.5).convert("RGBA")   # pastor mais à direita
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), np.linspace(70, 20, H)))
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 700, H, 0, 210)))
d = ImageDraw.Draw(img)
y = 300
for ln in ["AGEN", "DA"]:
    escrever(d, (48, y), ln, f_black(300), CREME, esp=-14)
    y += 262
d.text((56, y + 20), "semanal", font=f_serif(120), fill=CREME)
escrever(d, (60, y + 190), "// NA LIVRES", f_leve(50), CREME, esp=1)
escrever(d, (60, 1240), "ARRASTE PARA O LADO →", f_bold(30), CREME, esp=3)
logo(img)
salvar(img, "01_agenda_semanal.jpg")

# ---------------------------------------------------------------- 2. CULTO DE DOMINGO
img = cobrir(foto("domingo", quente=0.6), W, H, cx=0.30, cy=0.45).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 640, H, 0, 215)))
d = ImageDraw.Draw(img)
escrever(d, (W - 60, 790), "DOMINGO ÀS 18H", f_bold(34), CREME, esp=2, ancora="r")
titulo_duplo(d, W - 60, 838, "Culto de", "Domingo", tam_s=118, tam_f=150, ancora="r")
cantos(img, ["RUA DR. OSWALDO TERRA, Nº 55", "CENTRO • VALENÇA"], [])
logo(img, tam=84, x=W - 84 - 50, y=H - 84 - 50)
salvar(img, "02_culto_domingo.jpg")

# ---------------------------------------------------------------- 3. SALA DE ORAÇÃO
img = cobrir(foto("oracao", quente=0.7, gama=1.1), W, H, cx=0.62, cy=0.42).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), rampa(H, 0, 380, 150, 0)))
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 700, H, 0, 210)))
d = ImageDraw.Draw(img)
escrever(d, (60, 120), "TERÇA-FEIRA", f_bold(34), CREME, esp=6)
titulo_duplo(d, 56, 900, "Sala de", "Oração", tam_s=124, tam_f=168)
cantos(img, ["DAS 19:30", "ÀS 20:30"], ["IGREJA", "LIVRES"])
logo(img, tam=84, x=(W - 84) // 2, y=H - 84 - 50)
salvar(img, "03_sala_de_oracao.jpg")

# ---------------------------------------------------------------- 4. CULTO IMERSÃO
img = cobrir(foto("imersao", quente=0.4, sat=0.9), W, H, cx=0.5, cy=0.40).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), rampa(H, 0, 420, 140, 0)))
img = Image.alpha_composite(img, camada_alfa(W, H, (175, 82, 48), rampa(H, 680, H, 0, 215)))
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 880), "QUINTA ÀS 19:30", f_bold(34), CREME, esp=4, ancora="c")
titulo_duplo(d, W / 2, 925, "CULTO", "Imersão", tam_s=130, tam_f=170, ancora="c")
cantos(img, ["QUINTA", "19:30"], ["IGREJA", "LIVRES"])
logo(img, tam=84, x=(W - 84) // 2, y=H - 84 - 50)
salvar(img, "04_culto_imersao.jpg")

# ---------------------------------------------------------------- 5. FEIJOADA
import cv2  # noqa: E402
img = degrade_vertical(W, H, MARROM_E, MARROM_C)
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 95, 50), np.linspace(0, 120, H)))
orig = Image.open(os.path.join(MEMB, F["prato"])).convert("RGB")
x0c, y0c = 215, 630
prato = orig.crop((x0c, y0c, 870, 1075))
pa = np.asarray(prato).astype(np.int32)
fora = (pa[..., 0] - pa[..., 1] > 70) & (pa[..., 0] - pa[..., 2] > 70)
fora |= (pa[..., 0] < 120) & (pa[..., 1] < 50) & (pa[..., 2] < 45) & (np.arange(pa.shape[0])[:, None] < 120)
yy, xx = np.mgrid[0:pa.shape[0], 0:pa.shape[1]]
fora |= (xx - (855 - x0c)) ** 2 + (yy - (760 - y0c)) ** 2 < 104 ** 2       # selo antigo
fora |= (xx < 120) & (yy < 220) & (pa.mean(axis=2) < 100)
mpa = cv2.morphologyEx((~fora).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(mpa)
maior = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
mk = Image.fromarray(((lab == maior) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
s = 760 / prato.width
pr = prato.resize((int(prato.width * s), int(prato.height * s)), Image.LANCZOS).convert("RGBA")
mk = mk.resize(pr.size, Image.LANCZOS)
pr.putalpha(mk)
px, py = (W - pr.width) // 2, 560
sombra = Image.new("RGBA", (W, H))
sa = Image.new("L", (W, H), 0)
sa.paste(mk, (px + 14, py + 26))
sombra.putalpha(sa.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.55)))
img = Image.alpha_composite(img, sombra)
img.alpha_composite(pr, (px, py))
# selo da data em cima do ponto do prato onde ficava o selo do post antigo
sx, sy = int(px + (855 - x0c) * s), int(py + (760 - y0c) * s)
selo = Image.new("RGBA", (W, H))
ds = ImageDraw.Draw(selo)
ds.ellipse((sx - 128, sy - 128, sx + 128, sy + 128), fill=(196, 92, 52))
ds.ellipse((sx - 112, sy - 112, sx + 112, sy + 112), outline=CREME, width=3)
ds.text((sx, sy - 14), "14/11", font=f_black(84), fill=CREME, anchor="mm")
ds.text((sx, sy + 52), "SÁBADO", font=f_bold(28), fill=CREME, anchor="mm")
selo = selo.rotate(-8, center=(sx, sy), resample=Image.BICUBIC)
img = Image.alpha_composite(img, selo)
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 150), "IGREJA LIVRES EM CRISTO", f_bold(34), CREME, esp=4, ancora="c")
d.text((W / 2, 196), "Feijoada", font=f_serif(190), fill=CREME, anchor="ma")
escrever(d, (W / 2, 420), "COMPLETA DA LIVRES", f_black(70), CREME, esp=0, ancora="c")
escrever(d, (W / 2, 1150), "FEIJOADA, ARROZ, FAROFA DE COUVE", f_bold(34), CREME, esp=1, ancora="c")
escrever(d, (W / 2, 1200), "FAÇA SEU PEDIDO", f_semi(30), LARANJA, esp=4, ancora="c")
logo(img, tam=80, x=(W - 80) // 2, y=H - 80 - 40)
salvar(img, "05_feijoada.jpg")
