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


