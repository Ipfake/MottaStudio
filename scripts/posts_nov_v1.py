# Propósito: carrossel "Novembro na Livres" (1080x1350) no estilo dos posts de agenda da Abba Pai:
# capa com o mês gigante, calendário "Eventos do mês", tema do mês com título atrás da pessoa,
# cartões de eventos e convocação da assembleia. Conteúdo tirado da Agenda IBMLC 2026 e do post
# de convocação. Uso: python posts_nov.py <raiz_projeto> <pasta_mascaras>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, MASC = sys.argv[1], sys.argv[2]
SAIDA = os.path.join(RAIZ, "posts_novembro")
MEMB = os.path.join(RAIZ, "membros da livres")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
os.makedirs(SAIDA, exist_ok=True)
W, H = 1080, 1350
CREME = (239, 230, 216)
LARANJA = (226, 122, 76)
MARROM_E = (28, 20, 17)
MARROM_C = (122, 58, 31)
FT = "C:/Windows/Fonts/"


def f_black(t): return ImageFont.truetype(FT + "seguibl.ttf", t)
def f_bold(t): return ImageFont.truetype(FT + "segoeuib.ttf", t)
def f_semi(t): return ImageFont.truetype(FT + "seguisb.ttf", t)
def f_leve(t): return ImageFont.truetype(FT + "segoeuil.ttf", t)
def f_serif(t): return ImageFont.truetype(FT + "BOD_BLAI.TTF", t)        # Bodoni MT Black Italic
def f_hebr(t): return ImageFont.truetype(FT + "arialbd.ttf", t)


def foto(rel):
    return Image.open(os.path.join(MEMB, rel)).convert("RGB")


def graduar(img, quente=1.0, sat=0.85, gama=1.0, contraste=1.08):
    """Tom quente e levemente dessaturado, como nas referências."""
    a = np.asarray(img).astype(np.float32) / 255
    a = a ** (1 / gama)
    a = np.clip((a - 0.5) * contraste + 0.5, 0, 1)
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * sat
    a[..., 0] *= 1 + 0.08 * quente
    a[..., 1] *= 1 + 0.01 * quente
    a[..., 2] *= 1 - 0.14 * quente
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def cobrir(img, w, h, cx=0.5, cy=0.5, escala=1.0):
    """Redimensiona para cobrir w x h e recorta centrando no ponto (cx, cy) da foto."""
    s = max(w / img.width, h / img.height) * escala
    r = img.resize((int(img.width * s + 0.5), int(img.height * s + 0.5)), Image.LANCZOS)
    x = int(min(max(cx * r.width - w / 2, 0), r.width - w))
    y = int(min(max(cy * r.height - h / 2, 0), r.height - h))
    return r.crop((x, y, x + w, y + h)), (s, x, y)


def degrade_vertical(w, h, c1, c2):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(c1, np.float32) * (1 - t) + np.array(c2, np.float32) * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8)).convert("RGBA")


def camada_alfa(w, h, cor, alfas):
    """Camada de uma cor com alfa variando na vertical (lista de alfas por linha)."""
    c = Image.new("RGBA", (w, h), cor + (0,))
    c.putalpha(Image.fromarray(np.repeat(np.asarray(alfas, np.uint8)[:, None], w, axis=1)))
    return c


def grao(img, forca=6):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(3).normal(0, forca, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def larg(d, t, f, esp=0):
    if not t:
        return 0
    return sum(d.textbbox((0, 0), c, font=f)[2] - d.textbbox((0, 0), c, font=f)[0] for c in t) + esp * (len(t) - 1)


def escrever(d, xy, t, f, cor, esp=0, ancora="l"):
    """Texto com espaçamento entre letras (negativo = mais apertado)."""
    x, y = xy
    tot = larg(d, t, f, esp)
    x = x - tot / 2 if ancora == "c" else (x - tot if ancora == "r" else x)
    for c in t:
        b = d.textbbox((0, 0), c, font=f)
        d.text((x - b[0], y), c, font=f, fill=cor)
        x += (b[2] - b[0]) + esp


def cartao(base, img, caixa, raio=30):
    x0, y0, x1, y1 = caixa
    m = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), raio, fill=255)
    base.paste(img.convert("RGBA"), (x0, y0), m)


def salvar(img, nome):
    grao(img).save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


def fundo_quente():
    img = degrade_vertical(W, H, MARROM_E, MARROM_C)
    return img


# ---------------------------------------------------------------- 1. CAPA
p16 = graduar(foto("pastor/WhatsApp Image 2026-11-09 at 16.55.09 (1).jpeg"), quente=1.2, sat=0.75, gama=1.1)
cena, _ = cobrir(p16, W, H, cx=0.40, cy=0.5)
img = cena.convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (20, 14, 12), np.linspace(70, 40, H)))
alf = np.zeros(H)
alf[700:] = np.linspace(0, 215, H - 700)
img = Image.alpha_composite(img, camada_alfa(W, H, (176, 84, 42), alf))   # brilho laranja embaixo
d = ImageDraw.Draw(img)
y = 250
for ln in ["NO", "VEM", "BRO"]:
    f = f_black(330)
    escrever(d, (52, y), ln, f, CREME, esp=-14)
    y += 262
escrever(d, (64, y + 150), "// NA LIVRES", f_leve(58), CREME)
lg = Image.open(LOGO).convert("RGBA").resize((96, 96), Image.LANCZOS)
img.alpha_composite(lg, (W - 96 - 50, H - 96 - 50))
salvar(img, "01_capa.jpg")

# ---------------------------------------------------------------- 2. CALENDÁRIO
p17 = graduar(foto("pastor/WhatsApp Image 2026-11-09 at 16.55.09 (2).jpeg"), quente=1.2, sat=0.6)
cena, _ = cobrir(p17, W, H)
img = cena.filter(ImageFilter.GaussianBlur(28)).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (24, 17, 14), np.linspace(205, 150, H)))
alf = np.zeros(H)
alf[950:] = np.linspace(0, 190, H - 950)
img = Image.alpha_composite(img, camada_alfa(W, H, (170, 80, 40), alf))
painel = Image.new("RGBA", (W, H))
dp = ImageDraw.Draw(painel)
dp.rounded_rectangle((50, 150, 1030, 1190), 46, fill=(12, 10, 10, 120), outline=(255, 255, 255, 34), width=2)
img = Image.alpha_composite(img, painel)
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 205), "Eventos do mês", f_black(92), CREME, esp=-4, ancora="c")
cols = [90 + 64 + i * 128.6 for i in range(7)]
for i, dia in enumerate(["seg.", "ter.", "qua.", "qui.", "sex.", "sáb.", "dom."]):
    escrever(d, (cols[i], 375), dia, f_bold(34), LARANJA if i >= 5 else CREME, ancora="c")
# Novembro de 2026 começa num domingo (1/11); grade de segunda a domingo
semanas = [[26, 27, 28, 29, 30, 31, 1], list(range(2, 9)), list(range(9, 16)), list(range(16, 23)),
           list(range(23, 30)), [30, 1, 2, 3, 4, 5, 6]]
eventos = {8: ("Consagração", "toda a igreja"), 14: ("Almoço", "Desconectados"), 15: ("Assembleia", "geral")}
for r, sem in enumerate(semanas):
    y = 470 + r * 118
    for c, dia in enumerate(sem):
        fora = (r == 0 and dia > 7) or (r == 5 and dia < 7)
        cor = (110, 100, 92) if fora else (LARANJA if c >= 5 else CREME)
        ev = (not fora) and dia in eventos
        f = f_bold(46) if ev else f_semi(44)
        escrever(d, (cols[c], y), str(dia), f, cor, ancora="c")
        if ev:
            w = larg(d, str(dia), f)
            xb = cols[c] + w / 2 + 8
            d.line((xb, y + 14, xb + 12, y + 14), fill=CREME, width=2)
            d.line((xb + 12, y + 14, xb + 12, y + 44), fill=CREME, width=2)
            l1, l2 = eventos[dia]
            escrever(d, (cols[c], y + 62), l1, f_leve(21), CREME, ancora="c")
            escrever(d, (cols[c], y + 84), l2, f_semi(21), CREME, ancora="c")
x = W / 2
f1, f2 = f_leve(40), f_bold(40)
t1, t2 = "confira os ", "eventos do mês →"
tot = larg(d, t1, f1) + larg(d, t2, f2) + 10
escrever(d, (x - tot / 2, 1235), t1, f1, CREME)
escrever(d, (x - tot / 2 + larg(d, t1, f1) + 10, 1235), t2, f2, CREME)
salvar(img, "02_calendario.jpg")

# ---------------------------------------------------------------- 3. TEMA DO MÊS
m5 = foto("membro/WhatsApp Image 2026-11-09 at 16.51.39 (1).jpeg")
mk = Image.open(os.path.join(MASC, "m_membro5.png")).convert("L")
m5g = graduar(m5, quente=1.0, sat=0.8)
s = max(W / m5.width, H / m5.height) * 1.04
tw, th = int(m5.width * s), int(m5.height * s)
ox, oy = (W - tw) // 2 + 60, 40
cena = Image.new("RGBA", (W, H), MARROM_E + (255,))
cena.paste(m5g.resize((tw, th), Image.LANCZOS), (ox, oy))
pessoa = Image.new("RGBA", (W, H))
pessoa.paste(m5g.resize((tw, th), Image.LANCZOS).convert("RGBA"), (ox, oy), mk.resize((tw, th), Image.LANCZOS))
img = Image.alpha_composite(cena, camada_alfa(W, H, (20, 14, 12), np.concatenate(
    [np.linspace(150, 40, 520), np.full(H - 520, 40)])))
txt = Image.new("RGBA", (W, H))
dt = ImageDraw.Draw(txt)
escrever(dt, (60, 150), "TEMA DE NOVEMBRO", f_bold(34), CREME, esp=8)
f = f_black(300)
esc = 990 / larg(dt, "EXALTAÇÃO", f, -10)
f = f_black(int(300 * esc))
escrever(dt, (W / 2, 205), "EXALTAÇÃO", f, CREME, esp=int(-10 * esc), ancora="c")
img = Image.alpha_composite(img, txt)
img = Image.alpha_composite(img, pessoa)                                   # pessoa na frente do título
alf = np.zeros(H)
alf[760:] = np.concatenate([np.linspace(0, 235, 260), np.full(H - 1020, 235)])
img = Image.alpha_composite(img, camada_alfa(W, H, (30, 18, 13), alf))
d = ImageDraw.Draw(img)
d.text((60, 905), "pela glória de Deus", font=f_serif(86), fill=CREME)
verso = ["“Humilhai-vos, portanto, sob a poderosa", "mão de Deus, para que Ele, em tempo",
         "oportuno, vos exalte.”"]
for i, ln in enumerate(verso):
    d.text((62, 1035 + i * 44), ln, font=f_semi(32), fill=CREME)
d.text((62, 1175), "1 PEDRO 5.6", font=f_bold(30), fill=LARANJA)
d.text((830, 960), "ס", font=f_hebr(230), fill=LARANJA)
escrever(d, (895, 1210), "SAMEKH", f_bold(24), CREME, esp=6, ancora="c")
escrever(d, (895, 1244), "escudo e sustentação", f_leve(22), CREME, ancora="c")
salvar(img, "03_tema.jpg")

# ---------------------------------------------------------------- 4. EVENTOS (cartões)
img = fundo_quente()
alf = np.linspace(0, 120, H)
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 95, 50), alf))
# cartão 1: almoço
c1 = graduar(foto("membro/WhatsApp Image 2026-11-09 at 16.51.37 (1).jpeg"), quente=1.1, sat=0.8)
c1, _ = cobrir(c1, 960, 330, cx=0.25, cy=0.42)
c1 = Image.alpha_composite(c1.convert("RGBA"), camada_alfa(960, 330, (0, 0, 0), np.full(330, 0)))
grad = np.tile(np.concatenate([np.zeros(380), np.linspace(0, 225, 300), np.full(280, 225)]), (330, 1))
sombra = Image.new("RGBA", (960, 330), (18, 14, 12, 0))
sombra.putalpha(Image.fromarray(grad.astype(np.uint8)))
c1 = Image.alpha_composite(c1, sombra)
dc = ImageDraw.Draw(c1)
escrever(dc, (900, 70), "14 DE NOVEMBRO", f_bold(30), CREME, ancora="r")
dc.text((900, 110), "Almoço", font=f_serif(108), fill=CREME, anchor="ra")
escrever(dc, (900, 250), "para o Desconectados", f_semi(30), CREME, ancora="r")
cartao(img, c1, (60, 120, 1020, 450))
# cartão 2: assembleia (grande)
c2 = graduar(foto("membro/WhatsApp Image 2026-11-09 at 16.51.37.jpeg"), quente=1.1, sat=0.8)
c2, _ = cobrir(c2, 960, 760, cx=0.55, cy=0.52)
grad = np.concatenate([np.zeros(300), np.linspace(0, 230, 260), np.full(200, 230)])
c2 = Image.alpha_composite(c2.convert("RGBA"), camada_alfa(960, 760, (18, 14, 12), grad))
dc = ImageDraw.Draw(c2)
escrever(dc, (480, 470), "15 DE NOVEMBRO ÀS 9H", f_bold(32), CREME, esp=1, ancora="c")
escrever(dc, (480, 515), "Assembleia", f_black(110), CREME, esp=-5, ancora="c")
dc.text((480, 630), "Extraordinária", font=f_serif(96), fill=CREME, anchor="ma")
cartao(img, c2, (60, 490, 1020, 1250))
salvar(img, "04_eventos.jpg")

# ---------------------------------------------------------------- 5. CONVOCAÇÃO
img = fundo_quente()
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 95, 50), np.linspace(0, 110, H)))
c3 = graduar(foto("membro/WhatsApp Image 2026-11-09 at 16.55.07.jpeg"), quente=1.1, sat=0.8, gama=1.2)
c3, _ = cobrir(c3, 960, 300, cx=0.5, cy=0.42)
cartao(img, c3, (60, 90, 1020, 390))
d = ImageDraw.Draw(img)
escrever(d, (60, 432), "CONVOCAÇÃO PARA OS MEMBROS", f_bold(30), LARANJA, esp=6)
escrever(d, (56, 480), "Assembleia Geral", f_black(92), CREME, esp=-4)
d.text((60, 590), "Extraordinária", font=f_serif(92), fill=CREME)
caixas = Image.new("RGBA", (W, H))
dcx = ImageDraw.Draw(caixas)
for i in range(2):
    x0 = 60 + i * 490
    dcx.rounded_rectangle((x0, 730, x0 + 470, 840), 24, fill=(0, 0, 0, 90), outline=(255, 255, 255, 50), width=2)
img = Image.alpha_composite(img, caixas)
d = ImageDraw.Draw(img)
for i, (rot, val) in enumerate([("DATA", "15 de novembro"), ("HORÁRIO", "9h da manhã")]):
    x0 = 60 + i * 490
    escrever(d, (x0 + 30, 745), rot, f_bold(24), LARANJA, esp=4)
    escrever(d, (x0 + 30, 778), val, f_bold(40), CREME)
escrever(d, (60, 880), "PROPÓSITO DA ASSEMBLEIA", f_bold(28), LARANJA, esp=5)
itens = [["Anunciar a nova diretoria administrativa", "para o período de 2027 a 2029."],
         ["Orientar os membros sobre seus direitos,", "deveres e responsabilidades."],
         ["Apresentar novas atividades e cargos que", "estarão em exercício a partir de 2027."]]
for i, linhas in enumerate(itens):
    y = 930 + i * 100
    d.ellipse((60, y + 4, 106, y + 50), fill=LARANJA)
    escrever(d, (83, y + 4), str(i + 1), f_bold(32), MARROM_E, ancora="c")
    for j, ln in enumerate(linhas):
        d.text((130, y + j * 38), ln, font=f_semi(31), fill=CREME)
d.text((60, 1240), "Administração da IBMLC", font=f_semi(30), fill=CREME)
lg = Image.open(LOGO).convert("RGBA").resize((84, 84), Image.LANCZOS)
img.alpha_composite(lg, (W - 84 - 60, H - 84 - 50))
salvar(img, "05_convocacao.jpg")
