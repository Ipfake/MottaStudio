# Propósito: refazer os posts da "Agenda Semanal" da Livres (capa, culto de domingo, sala de oração,
# culto imersão, feijoada) no estilo colagem dos modelos do Pinterest de referência: papel com textura,
# papel rasgado, fita adesiva, pessoas como "adesivo" com contorno branco e sombra, tipografia
# condensada pesada e anotações manuscritas. Usa as melhores fotos da pasta "membros da livres".
# Uso: python agenda_semanal.py <raiz_projeto> <pasta_mascaras>
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

RAIZ, MASC = sys.argv[1], sys.argv[2]
SAIDA = os.path.join(RAIZ, "posts_agenda_semanal")
MEMB = os.path.join(RAIZ, "membros da livres")
FONTES = os.path.join(RAIZ, "fontes")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
os.makedirs(SAIDA, exist_ok=True)
W, H = 1080, 1350
VERM = (214, 28, 28)
VERM_E = (150, 16, 16)
PRETO = (20, 18, 17)
CREME = (238, 231, 219)
BRANCO = (250, 248, 244)
rng = np.random.default_rng(11)


# ------------------------------------------------------------------ fontes
def f_cond(t, peso=900):
    f = ImageFont.truetype(os.path.join(FONTES, "Archivo-VF.ttf"), t)
    f.set_variation_by_axes([peso, 62])           # peso, largura extra condensada
    return f


def f_outfit(t, peso=700):
    f = ImageFont.truetype(os.path.join(FONTES, "Outfit-VF.ttf"), t)
    f.set_variation_by_axes([peso])
    return f


def f_mao(t):
    return ImageFont.truetype("C:/Windows/Fonts/segoeprb.ttf", t)     # manuscrita (Segoe Print Bold)


# ------------------------------------------------------------------ texturas e elementos
def papel(cor, w=W, h=H, grao=7, fibras=True):
    """Papel: cor base + granulação + manchas suaves + fibras finas."""
    a = np.ones((h, w, 3), np.float32) * np.array(cor, np.float32)
    manchas = Image.fromarray((rng.random((h // 24, w // 24)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    a += (np.asarray(manchas, np.float32)[..., None] - 128) * 0.06
    a += rng.normal(0, grao, (h, w))[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    if fibras:
        d = ImageDraw.Draw(img)
        for _ in range(140):
            x, y = rng.integers(0, w), rng.integers(0, h)
            c = tuple(int(v) for v in np.clip(np.array(cor) + rng.integers(-18, 18), 0, 255)) + (60,)
            d.line((x, y, x + rng.integers(-30, 30), y + rng.integers(-6, 6)), fill=c, width=1)
    return img


def borda_rasgada(w, h, amp=9, lados="tblr", semente=0):
    """Máscara de retângulo com bordas rasgadas (passeio aleatório nos lados escolhidos)."""
    r = np.random.default_rng(semente)

    def ruido(n):
        v = np.cumsum(r.normal(0, amp * 0.35, n))
        v -= np.linspace(v[0], v[-1], n)
        return np.clip(v, -amp, amp) + r.normal(0, amp * 0.25, n)

    pts = []
    n = 60
    xs = np.linspace(0, w, n)
    ys = np.linspace(0, h, n)
    t = ruido(n) if "t" in lados else np.zeros(n)
    rr = ruido(n) if "r" in lados else np.zeros(n)
    b = ruido(n) if "b" in lados else np.zeros(n)
    l_ = ruido(n) if "l" in lados else np.zeros(n)
    m = amp + 2
    pts += [(x, m + t[i]) for i, x in enumerate(xs)]
    pts += [(w - m + rr[i], y) for i, y in enumerate(ys)]
    pts += [(x, h - m + b[i]) for i, x in enumerate(xs[::-1])]
    pts += [(m + l_[i], y) for i, y in enumerate(ys[::-1])]
    mk = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mk).polygon(pts, fill=255)
    return mk


def peca_papel(cor, w, h, semente, lados="tblr", textura=True):
    base = papel(cor, w, h, grao=5, fibras=textura)
    base.putalpha(borda_rasgada(w, h, lados=lados, semente=semente))
    return base


def com_sombra(peca, desf=10, desloc=(6, 10), forca=0.45):
    """Devolve (camada, deslocamento extra) com sombra projetada embaixo da peça."""
    pad = desf * 3
    w, h = peca.size
    out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad))
    a = peca.getchannel("A").point(lambda v: int(v * forca))
    sombra = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sombra.putalpha(a)
    out.alpha_composite(sombra, (pad + desloc[0], pad + desloc[1]))
    out = out.filter(ImageFilter.GaussianBlur(desf))
    out.alpha_composite(peca, (pad, pad))
    return out, pad


def colar(base, peca, xy, angulo=0, sombra=True):
    p = peca.rotate(angulo, resample=Image.BICUBIC, expand=True) if angulo else peca
    if sombra:
        p, pad = com_sombra(p)
        base.alpha_composite(p, (int(xy[0] - pad), int(xy[1] - pad)))
    else:
        base.alpha_composite(p, (int(xy[0]), int(xy[1])))


def fita(base, centro, larg=190, alt=54, angulo=-20, semente=0):
    """Fita adesiva semitransparente com pontas serrilhadas."""
    t = Image.new("RGBA", (larg, alt), (232, 224, 205, 170))
    mk = borda_rasgada(larg, alt, amp=4, lados="lr", semente=semente)
    t.putalpha(ImageChops.multiply(t.getchannel("A"), mk))
    t = t.rotate(angulo, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(t, (int(centro[0] - t.width / 2), int(centro[1] - t.height / 2)))


def adesivo(foto, masc, alt_final, contorno=16):
    """Pessoa recortada como adesivo: contorno branco grosso + leve textura (o contorno disfarça
    qualquer imperfeição do recorte, como nos modelos de referência)."""
    s = alt_final / foto.height
    fw, fh = int(foto.width * s), int(foto.height * s)
    f = foto.resize((fw, fh), Image.LANCZOS).convert("RGBA")
    m = masc.resize((fw, fh), Image.LANCZOS)
    pad = contorno + 4
    alfa = Image.new("L", (fw + 2 * pad, fh + 2 * pad), 0)
    alfa.paste(m, (pad, pad))
    borda = alfa.filter(ImageFilter.MaxFilter(2 * contorno + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new("RGBA", alfa.size, BRANCO + (0,))
    out.putalpha(borda)
    pessoa = Image.new("RGBA", alfa.size)
    pessoa.paste(f, (pad, pad), m)
    out.alpha_composite(pessoa)
    return out


def recorta_baixo(img, y_corte):
    """Corta a imagem (adesivo) na altura y: a pessoa 'sai' da borda de baixo do post."""
    return img.crop((0, 0, img.width, min(img.height, y_corte)))


def foto_rasgada(foto, w, h, cx=0.5, cy=0.5, semente=0, borda_branca=14):
    """Foto recortada em retângulo com borda branca rasgada (polaroid de papel)."""
    s = max(w / foto.width, h / foto.height)
    r = foto.resize((int(foto.width * s) + 1, int(foto.height * s) + 1), Image.LANCZOS)
    x = int(min(max(cx * r.width - w / 2, 0), r.width - w))
    y = int(min(max(cy * r.height - h / 2, 0), r.height - h))
    r = r.crop((x, y, x + w, y + h)).convert("RGBA")
    fundo = peca_papel(BRANCO, w + 2 * borda_branca, h + 2 * borda_branca, semente, textura=False)
    fundo.alpha_composite(r, (borda_branca, borda_branca))
    return fundo


def texto(d, xy, t, f, cor, esp=0, ancora="l"):
    x, y = xy
    tot = sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1)
    x = x - tot / 2 if ancora == "c" else (x - tot if ancora == "r" else x)
    for c in t:
        d.text((x, y), c, font=f, fill=cor)
        x += d.textlength(c, font=f) + esp
    return tot


def etiqueta(linhas, cor_papel, semente, pad=(40, 26), lados="tblr", alinh="c", entre=10):
    """Pedaço de papel rasgado do tamanho exato do texto (nunca corta letra).
    linhas = [(texto, fonte, cor, espaçamento)]."""
    med = ImageDraw.Draw(Image.new("L", (1, 1)))
    caixas = []
    for t, f, cor, esp in linhas:
        b = med.textbbox((0, 0), t, font=f)
        larg = sum(med.textlength(c, font=f) for c in t) + esp * (len(t) - 1)
        caixas.append((larg, b[1], b[3]))
    w = int(max(c[0] for c in caixas) + 2 * pad[0])
    h = int(sum(c[2] - c[1] for c in caixas) + entre * (len(linhas) - 1) + 2 * pad[1])
    p = peca_papel(cor_papel, w, h, semente, lados=lados)
    d = ImageDraw.Draw(p)
    y = pad[1]
    for (t, f, cor, esp), (larg, topo, base) in zip(linhas, caixas):
        x = {"c": (w - larg) / 2, "l": pad[0], "r": w - pad[0] - larg}[alinh]
        texto(d, (x, y - topo), t, f, cor, esp=esp)
        y += (base - topo) + entre
    return p


def larg_texto(t, f, esp=0):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    return sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1)


def fundo_repetido(base, palavra, cor, tam=250, passo=215, inclin=0, contorno=False):
    """Palavra repetida em faixas ocupando o fundo (como 'NEXT NEXT' nas referências)."""
    camada = Image.new("RGBA", (W + 400, H + 400))
    d = ImageDraw.Draw(camada)
    f = f_cond(tam)
    linha = (palavra + " ") * 8
    for i, y in enumerate(range(-60, H + 400, passo)):
        x0 = -200 * (i % 2) - 40
        if contorno:
            d.text((x0, y), linha, font=f, fill=(0, 0, 0, 0), stroke_width=3, stroke_fill=cor)
        else:
            d.text((x0, y), linha, font=f, fill=cor)
    if inclin:
        camada = camada.rotate(inclin, resample=Image.BICUBIC)
    base.alpha_composite(camada.crop((200, 200, W + 200, H + 200)))


def rabisco_seta(d, inicio, fim, cor, larg=5, semente=0):
    """Seta desenhada à mão (traço levemente tremido)."""
    r = np.random.default_rng(semente)
    xs = np.linspace(inicio[0], fim[0], 24)
    ys = np.linspace(inicio[1], fim[1], 24) + np.sin(np.linspace(0, np.pi, 24)) * -40
    pts = [(x + r.normal(0, 1.2), y + r.normal(0, 1.2)) for x, y in zip(xs, ys)]
    d.line(pts, fill=cor, width=larg, joint="curve")
    ang = np.arctan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0])
    for da in (2.6, -2.6):
        d.line((pts[-1], (pts[-1][0] + 34 * np.cos(ang + da), pts[-1][1] + 34 * np.sin(ang + da))), fill=cor, width=larg)


def logo(base, tam=84, xy=None, cor_escura=False):
    lg = Image.open(LOGO).convert("RGBA").resize((tam, tam), Image.LANCZOS)
    if cor_escura:                                  # logo branca vira preta em fundo claro
        a = lg.getchannel("A")
        lg = Image.new("RGBA", lg.size, PRETO + (0,))
        lg.putalpha(a)
    base.alpha_composite(lg, xy if xy else ((W - tam) // 2, H - tam - 46))


def grao_final(img, forca=4):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    a += np.random.default_rng(5).normal(0, forca, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def salvar(img, nome):
    grao_final(img).save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


def abrir(rel):
    return Image.open(os.path.join(MEMB, rel)).convert("RGB")


def mascara(nome, tamanho):
    return Image.open(os.path.join(MASC, nome)).convert("L").resize(tamanho, Image.LANCZOS)


# ================================================================== 1. CAPA: AGENDA SEMANAL
img = papel(CREME)
fundo_repetido(img, "LIVRES", (205, 196, 182, 255), tam=230, passo=200, inclin=-6, contorno=True)
pastor = abrir("pastor/FB_IMG_1794254036008.jpg.jpeg")
louvor = abrir("membro/FB_IMG_1794265432415.jpg.jpeg")
igreja = abrir("membro/FB_IMG_1794265348231.jpg.jpeg")
colar(img, foto_rasgada(pastor, 420, 300, cx=0.45, cy=0.35, semente=1), (40, 120), angulo=5)
colar(img, foto_rasgada(louvor, 330, 400, cx=0.5, cy=0.25, semente=2), (690, 90), angulo=-6)
colar(img, foto_rasgada(igreja, 440, 300, cx=0.5, cy=0.45, semente=3), (580, 880), angulo=4)
fita(img, (250, 130), angulo=-14, semente=4)
fita(img, (860, 110), angulo=18, semente=5)
fita(img, (800, 895), angulo=-10, semente=6)
bloco = etiqueta([("AGENDA", f_cond(240), CREME, 2)], PRETO, semente=7, pad=(60, 34))
colar(img, bloco, ((W - bloco.width) // 2 - 20, 480), angulo=-3)
faixa = etiqueta([("SEMANAL", f_cond(170), BRANCO, 2)], VERM, semente=8, pad=(70, 30), lados="tb")
colar(img, faixa, ((W - faixa.width) // 2 + 40, 760), angulo=2)
d = ImageDraw.Draw(img)
d.text((80, 990), "arrasta pro lado", font=f_mao(46), fill=PRETO)
rabisco_seta(d, (150, 1080), (420, 1090), PRETO, semente=9)
texto(d, (60, 40), "UMA IGREJA BÍBLICA", f_outfit(28, 800), PRETO, esp=4)
texto(d, (W - 60, 1272), "DE FAMÍLIAS RESTAURADAS", f_outfit(28, 800), PRETO, esp=4, ancora="r")
logo(img, tam=90, xy=(60, 1226), cor_escura=True)
salvar(img, "01_agenda_semanal.jpg")

# ================================================================== 2. CULTO DE DOMINGO
img = papel(VERM, grao=6)
fundo_repetido(img, "DOMINGO", VERM_E + (255,), tam=260, passo=225)
m16 = mascara("m_pastor16.png", pastor.size)
ad = adesivo(pastor, m16, alt_final=1500, contorno=18)
ad = ad.crop(ad.getchannel("A").getbbox())
colar(img, ad, (W - ad.width + 330, H - 1020), sombra=True)
et = etiqueta([("CULTO DE", f_cond(110), PRETO, 1), ("DOMINGO", f_cond(170), VERM, 1)], BRANCO,
              semente=10, pad=(42, 30), alinh="l", entre=14)
colar(img, et, (50, 160), angulo=-4)
fita(img, (90 + et.width // 2, 170), angulo=-8, semente=11)
hora = etiqueta([("18H", f_cond(170), CREME, 2)], PRETO, semente=12, pad=(50, 26))
colar(img, hora, (110, 170 + et.height + 30), angulo=5)
fita(img, (130, 190 + et.height + 30), larg=150, angulo=35, semente=13)
end = etiqueta([("RUA DR. OSWALDO TERRA, Nº 55", f_outfit(30, 800), PRETO, 0),
                ("CENTRO • VALENÇA", f_outfit(30, 500), PRETO, 0)], CREME, semente=14,
               pad=(34, 24), alinh="l", entre=16)
colar(img, end, (40, 1130), angulo=-2)
d = ImageDraw.Draw(img)
texto(d, (60, 70), "IGREJA LIVRES EM CRISTO", f_outfit(30, 800), BRANCO, esp=5)
salvar(img, "02_culto_domingo.jpg")

# ================================================================== 3. SALA DE ORAÇÃO
img = papel(CREME)
fundo_repetido(img, "ORAÇÃO", (214, 205, 190, 255), tam=230, passo=205, contorno=True)
daniel = abrir("Prebistero/FB_IMG_1794253862052.jpg.jpeg")
md = mascara("m_daniel.png", daniel.size)
_m = np.asarray(md).copy()
_m[int(0.62 * _m.shape[0]):, :int(0.168 * _m.shape[1])] = 0    # tira um pedaço de fundo no canto do recorte
_hm = _m.shape[0]
# atrás da mão há um objeto escuro (fundo) que entrou no recorte: nessa área fica só o que é claro (a mão)
_y0, _x1 = int(0.76 * _hm), int(0.30 * _m.shape[1])
_m[_y0:, :_x1] = np.minimum(_m[_y0:, :_x1],
                            ((np.asarray(daniel.convert("L"))[_y0:, :_x1] > 70) * 255).astype(np.uint8))
md = Image.fromarray(_m)
ad = adesivo(daniel, md, alt_final=620, contorno=18)
ad = ad.crop(ad.getchannel("A").getbbox())
xd, yd = W - ad.width + 60, H - ad.height + 40
colar(img, ad, (xd, yd), sombra=True)   # rosto livre, embaixo à direita
fita(img, (xd + int(ad.width * 0.48), yd + 6), larg=230, angulo=-4, semente=30)   # fita no topo (foto cortada no cabelo)
tag = etiqueta([("TERÇA-FEIRA", f_cond(96), BRANCO, 2)], VERM, semente=15, pad=(40, 22))
colar(img, tag, (60, 90), angulo=-3)
fita(img, (95, 105), larg=140, angulo=-40, semente=16)
titulo = etiqueta([("SALA DE", f_cond(190), CREME, 1), ("ORAÇÃO", f_cond(190), CREME, 1)], PRETO,
                  semente=17, pad=(44, 34), alinh="l", entre=18)
colar(img, titulo, (40, 110 + tag.height), angulo=2)
hora = etiqueta([("19:30 – 20:30", f_cond(100), PRETO, 1)], BRANCO, semente=18, pad=(40, 22))
y_hora = 140 + tag.height + titulo.height
colar(img, hora, (70, y_hora), angulo=-2)
fita(img, (70 + hora.width - 20, y_hora + 10), larg=150, angulo=25, semente=19)
logo(img, tam=88, xy=(60, 1226), cor_escura=True)
salvar(img, "03_sala_de_oracao.jpg")

# ================================================================== 4. CULTO IMERSÃO
img = papel(PRETO, grao=6)
fundo_repetido(img, "IMERSÃO", (44, 40, 38, 255), tam=250, passo=215)
colar(img, foto_rasgada(louvor, 720, 860, cx=0.5, cy=0.27, semente=20), (300, 300), angulo=-4)
fita(img, (650, 300), larg=220, angulo=6, semente=21)
titulo = Image.new("RGBA", (W, 560))
dt = ImageDraw.Draw(titulo)
texto(dt, (60, 0), "CULTO", f_cond(250), CREME, esp=2)
texto(dt, (60, 240), "IMERSÃO", f_cond(250), CREME, esp=2)
colar(img, titulo, (0, 70), sombra=True)
tag = etiqueta([("QUINTA • 19:30", f_cond(110), BRANCO, 1)], VERM, semente=22, pad=(44, 24))
colar(img, tag, (50, 1090), angulo=-3)
fita(img, (85, 1100), larg=140, angulo=-35, semente=23)
logo(img, tam=88, xy=(W - 88 - 60, H - 88 - 50))
salvar(img, "04_culto_imersao.jpg")

# ================================================================== 5. FEIJOADA
img = papel(CREME)
fundo_repetido(img, "FEIJOADA", (220, 210, 195, 255), tam=220, passo=195, inclin=-5, contorno=True)
# prato recortado do post original da igreja: o fundo vermelho liso é separado pela cor
orig = abrir("FB_IMG_1794266182005.jpg.jpeg")
x0c, y0c = 215, 630
prato = orig.crop((x0c, y0c, 870, 1075))
pa = np.asarray(prato).astype(np.int32)
vermelho = (pa[..., 0] - pa[..., 1] > 70) & (pa[..., 0] - pa[..., 2] > 70)   # qualquer tom de vermelho do fundo
marrom = (pa[..., 0] < 120) & (pa[..., 1] < 50) & (pa[..., 2] < 45) & (np.arange(pa.shape[0])[:, None] < 120)
fora = vermelho | marrom
yy, xx = np.mgrid[0:pa.shape[0], 0:pa.shape[1]]
fora |= (xx - (855 - x0c)) ** 2 + (yy - (760 - y0c)) ** 2 < 104 ** 2      # tira o selo "14/11" antigo
fora |= (xx < 120) & (yy < 220) & (pa.mean(axis=2) < 100)                  # resto do fundo marrom à esquerda
import cv2  # noqa: E402
mpa = cv2.morphologyEx((~fora).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(mpa)
maior = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
mp = Image.fromarray(((lab == maior) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))
ad = adesivo(prato, mp, alt_final=600, contorno=14)
ad = ad.crop(ad.getchannel("A").getbbox())
colar(img, ad, ((W - ad.width) // 2 - 20, 560), angulo=-4)
d = ImageDraw.Draw(img)
d.text((W / 2, 150), "feijoada", font=f_mao(170), fill=VERM, anchor="mm")
faixa = etiqueta([("COMPLETA DA LIVRES", f_cond(112), CREME, 2)], PRETO, semente=24, pad=(50, 24), lados="tb")
colar(img, faixa, ((W - faixa.width) // 2, 300), angulo=-2)
selo = Image.new("RGBA", (250, 250))
ds = ImageDraw.Draw(selo)
ds.ellipse((6, 6, 244, 244), fill=VERM)
ds.ellipse((22, 22, 228, 228), outline=BRANCO, width=3)
ds.text((125, 112), "14/11", font=f_cond(104), fill=BRANCO, anchor="mm")
ds.text((125, 182), "SÁBADO", font=f_outfit(26, 800), fill=BRANCO, anchor="mm")
colar(img, selo, (810, 600), angulo=10)    # cobre o ponto do prato onde ficava o selo antigo
inf = etiqueta([("FEIJOADA, ARROZ, FAROFA DE COUVE", f_outfit(36, 800), PRETO, 0),
                ("FAÇA SEU PEDIDO", f_outfit(32, 500), VERM, 3)], BRANCO, semente=25, pad=(50, 28), entre=18)
colar(img, inf, ((W - inf.width) // 2, 1150), angulo=1)
fita(img, ((W - inf.width) // 2 + 40, 1160), larg=140, angulo=-30, semente=26)
fita(img, ((W + inf.width) // 2 - 40, 1170), larg=140, angulo=30, semente=27)
salvar(img, "05_feijoada.jpg")
