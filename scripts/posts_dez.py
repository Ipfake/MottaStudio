# Propósito: carrossel "Dezembro na Livres" (1080x1350) com a agenda de dezembro da Agenda IBMLC 2026,
# no mesmo estilo do carrossel de novembro (referência Abba Pai), usando as fotos ORIGINAIS da pasta
# "membros da livres" (sem filtro de melhoria; só um ajuste leve de cor).
# Uso: python posts_dez.py <raiz_projeto>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = sys.argv[1]
SAIDA = os.path.join(RAIZ, "posts_dezembro")
MEMB = os.path.join(RAIZ, "membros da livres")
FONTES = os.path.join(RAIZ, "fontes")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
os.makedirs(SAIDA, exist_ok=True)
W, H = 1080, 1350
CREME = (241, 233, 220)
LARANJA = (228, 128, 80)
MARROM_E = (26, 19, 16)
MARROM_C = (118, 58, 32)

F = {   # fotos escolhidas (originais)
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


# ---------------------------------------------------------------- 1. CAPA
img = cobrir(foto("capa", quente=0.7), W, H, cx=0.5, cy=0.42).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), np.linspace(40, 10, H)))
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 640, H, 0, 205)))
d = ImageDraw.Draw(img)
y = 520
for ln in ["DE", "ZEM", "BRO"]:
    escrever(d, (46, y), ln, f_black(250), CREME, esp=-12)
    y += 212
escrever(d, (54, y + 55), "// NA LIVRES", f_leve(54), CREME, esp=1)
logo(img)
salvar(img, "01_capa.jpg")

# ---------------------------------------------------------------- 2. CALENDÁRIO
img = cobrir(foto("calend", quente=0.8, sat=0.7), W, H).filter(ImageFilter.GaussianBlur(28)).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (24, 17, 14), np.linspace(200, 145, H)))
img = Image.alpha_composite(img, camada_alfa(W, H, (175, 82, 40), rampa(H, 950, H, 0, 185)))
painel = Image.new("RGBA", (W, H))
ImageDraw.Draw(painel).rounded_rectangle((50, 150, 1030, 1110), 46, fill=(12, 10, 10, 120),
                                         outline=(255, 255, 255, 34), width=2)
img = Image.alpha_composite(img, painel)
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 200), "Eventos do mês", f_black(92), CREME, esp=-3, ancora="c")
cols = [90 + 64 + i * 128.6 for i in range(7)]
for i, dia in enumerate(["seg.", "ter.", "qua.", "qui.", "sex.", "sáb.", "dom."]):
    escrever(d, (cols[i], 372), dia, f_bold(34), LARANJA if i >= 5 else CREME, ancora="c")
# Dezembro de 2026 começa numa terça-feira (1/12)
semanas = [[30, 1, 2, 3, 4, 5, 6], list(range(7, 14)), list(range(14, 21)), list(range(21, 28)),
           [28, 29, 30, 31, 1, 2, 3]]
eventos = {6: ("Subida", "ao monte"), 12: ("Almoço", "Ceia da virada"), 19: ("Noite de", "Adoração"),
           20: ("Aniversário", "dos Pastores"), 31: ("Culto da", "virada")}
for r, sem in enumerate(semanas):
    y = 465 + r * 125
    for c, dia in enumerate(sem):
        fora = (r == 0 and dia > 7) or (r == 4 and dia < 7)
        cor = (110, 100, 92) if fora else (LARANJA if c >= 5 else CREME)
        ev = (not fora) and dia in eventos
        f = f_bold(46) if ev else f_semi(44)
        escrever(d, (cols[c], y), str(dia), f, cor, ancora="c")
        if ev:
            xb = cols[c] + larg(d, str(dia), f) / 2 + 8
            d.line((xb, y + 14, xb + 12, y + 14), fill=CREME, width=2)
            d.line((xb + 12, y + 14, xb + 12, y + 44), fill=CREME, width=2)
            l1, l2 = eventos[dia]
            escrever(d, (cols[c], y + 62), l1, f_leve(20), CREME, ancora="c")
            escrever(d, (cols[c], y + 84), l2, f_semi(20), CREME, ancora="c")
t1, t2 = "confira os ", "eventos do mês →"
f1, f2 = f_leve(38), f_bold(38)
tot = larg(d, t1, f1) + larg(d, t2, f2)
escrever(d, (W / 2 - tot / 2, 1190), t1, f1, CREME)
escrever(d, (W / 2 - tot / 2 + larg(d, t1, f1), 1190), t2, f2, CREME)
salvar(img, "02_calendario.jpg")

# ---------------------------------------------------------------- 3. TEMA DO MÊS
img = cobrir(foto("tema", quente=0.6), W, H, cx=0.55, cy=0.62).convert("RGBA")
# título embaixo (no alto ficaria em cima do rosto da pessoa)
img = Image.alpha_composite(img, camada_alfa(W, H, (30, 18, 13), rampa(H, 480, 800, 0, 235)))
d = ImageDraw.Draw(img)
escrever(d, (60, 655), "TEMA DE DEZEMBRO", f_bold(34), CREME, esp=8)
f = f_black(300)
esc = 980 / larg(d, "PLENITUDE", f, -10)
escrever(d, (W / 2, 690), "PLENITUDE", f_black(int(300 * esc)), CREME, esp=int(-10 * esc), ancora="c")
d.text((60, 905), "da glória de Deus", font=f_serif(86), fill=CREME)
verso = ["“E conhecer o amor de Cristo, que excede", "todo entendimento, para que sejais cheios",
         "de toda a plenitude de Deus.”"]
for i, ln in enumerate(verso):
    d.text((62, 1035 + i * 44), ln, font=f_semi(31), fill=CREME)
d.text((62, 1175), "EFÉSIOS 3.19", font=f_bold(30), fill=LARANJA)
d.text((850, 975), "ע", font=f_hebr(200), fill=LARANJA)
escrever(d, (905, 1210), "AYIN", f_bold(24), CREME, esp=6, ancora="c")
escrever(d, (905, 1244), "visão da glória", f_leve(22), CREME, ancora="c")
salvar(img, "03_tema.jpg")

# ---------------------------------------------------------------- 4. EVENTOS (3 cartões)
img = fundo_quente()
cw, chh = 960, 330
c1 = cartao_evento(foto("monte", quente=0.7), cw, chh, "06 DE DEZEMBRO", "3ª Subida", "ao Monte",
                   "para toda a igreja", lado="dir", cx=0.30, cy=0.30)
c2 = cartao_evento(foto("ceia", quente=0.7, gama=1.25), cw, chh, "12 DE DEZEMBRO", "Almoço", "da Ceia",
                   "para a celebração da Ceia da virada", lado="esq", cx=0.70, cy=0.5)
c3 = cartao_evento(foto("adoracao", quente=0.6), cw, chh, "19 DE DEZEMBRO", "6ª Noite de", "Adoração",
                   "Impactados pela Glória de Deus", lado="esq", cx=0.40, cy=0.20)
for i, c in enumerate([c1, c2, c3]):
    cartao(img, c, (60, 110 + i * 365, 1020, 110 + i * 365 + chh))
salvar(img, "04_eventos.jpg")

# ---------------------------------------------------------------- 5. ANIVERSÁRIO DOS PASTORES
img = fundo_quente()
c = cobrir(foto("pastores", quente=0.6), 960, 1130, cx=0.5, cy=0.40).convert("RGBA")
c = Image.alpha_composite(c, camada_alfa(960, 1130, (20, 14, 12), rampa(1130, 560, 860, 0, 225)))
dc = ImageDraw.Draw(c)
escrever(dc, (480, 760), "20 DE DEZEMBRO", f_bold(32), CREME, esp=2, ancora="c")
escrever(dc, (480, 805), "12º Aniversário", f_black(100), CREME, esp=-4, ancora="c")
dc.text((480, 915), "ministerial dos Pastores", font=f_serif(76), fill=CREME, anchor="ma")
cartao(img, c, (60, 110, 1020, 1240))
salvar(img, "05_aniversario.jpg")

# ---------------------------------------------------------------- 6. CULTO DA VIRADA
img = cobrir(foto("virada", quente=0.7), W, H, cx=0.5, cy=0.5).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), rampa(H, 0, 520, 190, 40)))
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 820, H, 0, 215)))
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 140), "31 DE DEZEMBRO", f_bold(36), CREME, esp=6, ancora="c")
escrever(d, (W / 2, 190), "CULTO DA", f_black(150), CREME, esp=-6, ancora="c")
d.text((W / 2, 345), "Virada", font=f_serif(190), fill=CREME, anchor="ma")
frase = ["QUE O ANO DA GLÓRIA DE DEUS NOS PREPARE", "PARA O ANO DA GRANDE CONQUISTA!"]
for i, ln in enumerate(frase):
    escrever(d, (W / 2, 1120 + i * 46), ln, f_bold(32), CREME, esp=2, ancora="c")
logo(img, tam=84, x=(W - 84) // 2, y=1225)
salvar(img, "06_virada.jpg")
