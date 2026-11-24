# Propósito: carrossel "É novo aqui na Livres?" (7 slides, 1080x1350) para o Instagram da Igreja Livres em Cristo.
# Base de conteúdo: o modelo da pasta "post inst" (só como referência de assunto, não de estilo).
# Estilo novo a partir do Pinterest (posts de boas-vindas): fotos quentes de pessoas, serifada itálica,
# colagem, ingresso "reservado", linha do tempo, degraus. Dentro da identidade (off-white, azul, vermelho).
# Fotos com tratamento de filtro (quente, pretos levantados, grão). Telefones NÃO entram sem confirmação
# (política de dados pessoais): só com a variável TELEFONES preenchida pelo responsável.
# Uso: python posts_novo.py <raiz_projeto> <pasta_saida>
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

RAIZ, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
OFF, AZUL_ESC, AZUL, AZUL_CLARO, VERM, CINZA = (242, 239, 234), (11, 31, 58), (30, 77, 140), (214, 226, 242), (219, 0, 0), (84, 92, 106)
F = os.path.join(RAIZ, "fontes")
MEMB = os.path.join(RAIZ, "membros da livres", "membro")
# contatos públicos da igreja; divulgação confirmada pelo Matheus em 11/11/2026
TELEFONES = {"pastores": "(24) 98882-6319", "silas": "(24) 99250-4463", "laura": "(24) 99242-0091"}


def outfit(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=500):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def filtro(im, calor=1.0):
    """Tratamento de filme: quente, pretos levantados, leve dessaturação e grão."""
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = 0.06 + a * 0.92                                  # pretos levantados
    a = a ** 0.95
    a[..., 0] *= 1 + 0.05 * calor; a[..., 2] *= 1 - 0.06 * calor
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * 0.9
    a += np.random.default_rng(1).normal(0, 0.022, a.shape[:2] + (1,))
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))


def cobre(im, w, h, cx=0.5, cy=0.5):
    """Recorta a foto para preencher w x h, centrando no ponto (cx, cy) em fração."""
    s = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x = int(min(max(im.width * cx - w / 2, 0), im.width - w)); y = int(min(max(im.height * cy - h / 2, 0), im.height - h))
    return im.crop((x, y, x + w, y + h))


def arred(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    out = im.convert("RGBA"); out.putalpha(m); return out


def quebra(d, txt, f, larg):
    linhas, cur = [], ""
    for p in txt.split():
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= larg: cur = t
        else: linhas.append(cur); cur = p
    if cur: linhas.append(cur)
    return linhas


def paragrafo(d, xy, txt, f, larg, cor, entre=1.32):
    x, y = xy
    for ln in quebra(d, txt, f, larg):
        d.text((x, y), ln, font=f, fill=cor); y += int(f.size * entre)
    return y


def rodape(d, n, claro=True):
    cor = AZUL_ESC if claro else OFF
    d.text((80, H - 92), f"0{n}/07", font=outfit(24, 600), fill=cor)
    d.text((W // 2, H - 92), "IGREJA LIVRES EM CRISTO", font=outfit(20, 600), fill=cor, anchor="ma")
    if n < 7:
        d.text((W - 80, H - 96), "arraste  →", font=outfit(24, 500), fill=cor, anchor="ra")


def logo(cor):
    lg = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA")
    lum = lg.convert("L"); alfa = Image.composite(lum, Image.new("L", lg.size, 0), lg.getchannel("A"))
    out = Image.new("RGBA", lg.size, cor + (255,)); out.putalpha(alfa); return out


def foto(nome):
    return Image.open(os.path.join(MEMB, nome)).convert("RGB")


def selo(texto, raio, cor_fundo, cor_txt, ang):
    """Selo redondo com texto em volta (estilo carimbo)."""
    tam = raio * 2 + 20
    s = Image.new("RGBA", (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    c = tam // 2
    d.ellipse([10, 10, tam - 10, tam - 10], fill=cor_fundo)
    f = outfit(int(raio * 0.2), 700)
    n = len(texto)
    for i, ch in enumerate(texto):
        a = 2 * math.pi * i / n - math.pi / 2
        x, y = c + (raio - raio * 0.2) * math.cos(a), c + (raio - raio * 0.2) * math.sin(a)
        letra = Image.new("RGBA", (60, 60), (0, 0, 0, 0)); ImageDraw.Draw(letra).text((30, 30), ch, font=f, fill=cor_txt, anchor="mm")
        letra = letra.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        s.paste(letra, (int(x - 30), int(y - 30)), letra)
    d.text((c, c + 4), "olá!", font=fr(int(raio * 0.42), 600), fill=cor_txt, anchor="mm")
    return s.rotate(ang, resample=Image.BICUBIC)


# ---------- slide 1: foto em tela cheia + painel claro com o título ----------
def slide1():
    img = Image.new("RGB", (W, H), OFF)
    ph = filtro(cobre(foto("FB_IMG_1794265999069.jpg.jpeg"), W, 860, 0.5, 0.42))
    img.paste(ph, (0, 0))
    painel = Image.new("RGBA", (W, H - 760), OFF + (255,))
    painel = arred(painel, 56)
    img.paste(painel, (0, 760), painel)
    d = ImageDraw.Draw(img)
    d.text((80, 830), "É novo aqui", font=outfit(96, 800), fill=AZUL_ESC)
    d.text((80, 930), "na Livres?", font=fr(112, 600), fill=AZUL)
    paragrafo(d, (80, 1080), "Talvez você já tenha participado de alguns cultos, mas ainda não conseguiu criar vínculos por aqui.",
              outfit(34, 400), 900, CINZA)
    s = selo("BEM-VINDO · BEM-VINDA · ", 120, VERM, (255, 255, 255), 12)
    img.paste(s, (W - s.width - 50, 640), s)
    rodape(d, 1)
    return img


# ---------- slide 2: colagem de polaroides ligadas por um caminho tracejado ----------
def polaroid(ph, w, h, ang, legenda=None):
    borda = 18
    p = Image.new("RGB", (w + 2 * borda, h + 2 * borda + 56), (255, 255, 255))
    p.paste(filtro(cobre(ph, w, h)), (borda, borda))
    if legenda:
        ImageDraw.Draw(p).text((p.width // 2, h + borda + 12), legenda, font=fr(30, 500), fill=AZUL_ESC, anchor="ma")
    p = p.convert("RGBA")
    sombra = Image.new("RGBA", (p.width + 60, p.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle([30, 36, p.width + 30, p.height + 36], fill=(11, 31, 58, 70))
    sombra = sombra.filter(ImageFilter.GaussianBlur(14)); sombra.paste(p, (30, 30), p)
    return sombra.rotate(ang, resample=Image.BICUBIC, expand=True)


def tracejado(d, pts, cor, larg=5, tam=18, vazio=14):
    """Linha tracejada ao longo de toda a polilinha (o comprimento é acumulado entre os trechos)."""
    pts = np.array(pts, np.float64)
    seg = np.hypot(*(pts[1:] - pts[:-1]).T); acum = np.concatenate([[0], np.cumsum(seg)])
    def ponto(L):
        k = min(np.searchsorted(acum, L) - 1, len(seg) - 1); k = max(k, 0)
        t = (L - acum[k]) / seg[k] if seg[k] else 0
        return tuple(pts[k] + (pts[k + 1] - pts[k]) * t)
    L = 0.0
    while L < acum[-1]:
        fim = min(L + tam, acum[-1])
        d.line([ponto(L), ponto((L + fim) / 2), ponto(fim)], fill=cor, width=larg, joint="curve")
        L += tam + vazio


def curva(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])
            for t in np.linspace(0, 1, n)]


def slide2():
    img = Image.new("RGB", (W, H), OFF); d = ImageDraw.Draw(img)
    d.text((80, 96), "Aqui, ninguém", font=outfit(80, 800), fill=AZUL_ESC)
    d.text((80, 182), "caminha sozinho.", font=fr(96, 600), fill=AZUL)
    fotos = [("FB_IMG_1794265957416.jpg.jpeg", 420, 290, 5, (30, 330), "família"),
             ("FB_IMG_1794265966125.jpg.jpeg", 330, 380, -6, (600, 380), "cuidado"),
             ("FB_IMG_1794265948795.jpg.jpeg", 390, 250, 3, (120, 660), "juntos")]
    for nome, w, h, ang, pos, leg in fotos:
        p = polaroid(foto(nome), w, h, ang, leg)
        img.paste(p, pos, p)
    d = ImageDraw.Draw(img)
    # caminho tracejado com seta, no espaço livre (ninguém caminha sozinho)
    d = ImageDraw.Draw(img)
    pts = curva((640, 1040), (800, 1060), (960, 960))
    tracejado(d, pts, AZUL, larg=6, tam=16, vazio=12)
    fx, fy = pts[-1]; ang = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0])
    ponta = [(fx + 22 * math.cos(ang), fy + 22 * math.sin(ang)),
             (fx + 16 * math.cos(ang + 2.5), fy + 16 * math.sin(ang + 2.5)),
             (fx + 16 * math.cos(ang - 2.5), fy + 16 * math.sin(ang - 2.5))]
    d.polygon(ponta, fill=AZUL)
    d = ImageDraw.Draw(img)
    paragrafo(d, (80, 1110), "Na Livres, você encontra gente que vai te receber, caminhar com você e te ajudar a se sentir em casa.",
              outfit(34, 400), 920, CINZA)
    rodape(d, 2)
    return img


# ---------- slide 3: fundo azul, foto em arco e ingresso "reservado pra você" ----------
def ingresso(w, h):
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=OFF + (255,))
    r = 26
    for cy in (0, h):                                     # recortes laterais do canhoto
        d.ellipse([w * 0.70 - r, cy - r, w * 0.70 + r, cy + r], fill=(0, 0, 0, 0))
    for y in range(30, h - 30, 20):
        d.line([(w * 0.70, y), (w * 0.70, y + 10)], fill=CINZA + (255,), width=3)
    d.text((40, 36), "RESERVADO", font=outfit(52, 800), fill=AZUL_ESC + (255,))
    d.text((42, 98), "pra você", font=fr(56, 600), fill=VERM + (255,))
    d.text((42, h - 48), "LUGAR: AO SEU LADO", font=outfit(20, 600), fill=CINZA + (255,))
    d.text((w * 0.85, h / 2), "LIVRES", font=outfit(26, 800), fill=AZUL + (255,), anchor="mm")
    return t


def slide3():
    img = Image.new("RGB", (W, H), AZUL); d = ImageDraw.Draw(img)
    for ln, y in [("SUA HISTÓRIA", 96), ("TAMBÉM TEM", 184), ("LUGAR AQUI!", 272)]:
        d.text((80, y), ln, font=outfit(92, 800), fill=OFF)
    # foto em arco
    aw, ah = 560, 600
    ph = filtro(cobre(foto("FB_IMG_1794265348231.jpg.jpeg"), aw, ah, 0.5, 0.45))
    m = Image.new("L", (aw, ah), 0); dm = ImageDraw.Draw(m)
    dm.ellipse([0, 0, aw, aw], fill=255); dm.rectangle([0, aw // 2, aw, ah], fill=255)
    img.paste(ph, (W - aw - 80, 420), m)
    t = ingresso(540, 240).rotate(-7, resample=Image.BICUBIC, expand=True)
    img.paste(t, (46, 730), t)
    d = ImageDraw.Draw(img)
    y = paragrafo(d, (80, 420), "Cada pessoa chega de um jeito, e todo mundo é bem-vindo.", fr(44, 500), 400, OFF, 1.25)
    paragrafo(d, (80, 1080), "Aqui você vai encontrar gente disposta a ouvir, a servir junto e a te receber como parte da família!",
              outfit(34, 400), 920, OFF)
    rodape(d, 3, claro=False)
    return img


# ---------- slide 4: linha do tempo ----------
def slide4():
    img = Image.new("RGB", (W, H), OFF); d = ImageDraw.Draw(img)
    d.rectangle([80, 108, 116, 114], fill=VERM)
    d.text((132, 96), "QUEM SOMOS", font=outfit(30, 700), fill=AZUL_ESC)
    d.text((80, 150), "Somos uma", font=outfit(84, 800), fill=AZUL_ESC)
    d.text((80, 240), "Igreja Batista.", font=fr(96, 600), fill=AZUL)
    marcos = [("SÉCULO XVI", "Cristãos desejavam voltar ao Novo Testamento em sua forma mais pura."),
              ("1612  ·  LONDRES", "Surgiu a primeira Igreja Batista."),
              ("1889  ·  SALVADOR", "A primeira Igreja Batista no Brasil.")]
    x0, y = 110, 430
    d.line([(x0, y + 20), (x0, y + 3 * 150 - 60)], fill=AZUL, width=4)
    for tit, txt in marcos:
        d.ellipse([x0 - 16, y + 4, x0 + 16, y + 36], fill=VERM)
        d.text((x0 + 50, y), tit, font=outfit(36, 800), fill=AZUL_ESC)
        paragrafo(d, (x0 + 50, y + 50), txt, outfit(30, 400), 820, CINZA, 1.25)
        y += 150
    caixa = Image.new("RGBA", (W - 160, 330), AZUL + (255,)); caixa = arred(caixa, 36)
    img.paste(caixa, (80, 900), caixa); d = ImageDraw.Draw(img)
    d.text((124, 938), "Cremos", font=fr(52, 600), fill=OFF)
    paragrafo(d, (124, 1010), "na Bíblia como autoridade final de fé e prática, na salvação pela graça mediante a fé, no batismo, por imersão, e na liberdade de consciência e de culto.",
              outfit(31, 400), W - 250, OFF, 1.3)
    rodape(d, 4)
    return img


# ---------- slide 5: lista numerada ----------
def slide5():
    img = Image.new("RGB", (W, H), AZUL_CLARO); d = ImageDraw.Draw(img)
    d.text((80, 80), "No que", font=outfit(80, 800), fill=AZUL_ESC)
    d.text((370, 66), "cremos", font=fr(100, 600), fill=AZUL)
    itens = [("Cremos em um só Deus", "Dt 6.4"), ("Jesus Cristo é o Filho de Deus", "Mt 16.16"),
             ("O Espírito Santo é a Terceira Pessoa da Trindade", "Mt 28.19"),
             ("A Bíblia é a Palavra de Deus, inerrante e infalível", "Jo 10.35"),
             ("A Bíblia é a única regra de fé e prática", "2Tm 3.16"), ("Salvação pela fé somente", "Ef 2.8-10"),
             ("Separação entre Igreja e Estado, com independência da igreja", "Mt 22.21"),
             ("Cooperação entre as igrejas para a expansão do Reino de Deus", "1Co 16.1-4"),
             ("Batismo por imersão, ministrado somente aos que creem", "At 8.36-39"),
             ("Rejeição do batismo infantil", "Mt 28.19"),
             ("Batismo e Ceia do Senhor como símbolos de verdades espirituais, e não como sacramentos", "Rm 6.4; 1Co 11.24-25")]
    y = 232; ft, fref = outfit(30, 500), outfit(23, 700)
    for i, (t, r) in enumerate(itens):
        d.text((80, y + 2), f"{i + 1:02d}", font=outfit(30, 800), fill=VERM)
        linhas = quebra(d, t, ft, 640)
        for k, ln in enumerate(linhas):
            d.text((146, y + k * 37), ln, font=ft, fill=AZUL_ESC)
        d.text((W - 80, y + 4), r, font=fref, fill=AZUL, anchor="ra")
        y += 37 * len(linhas) + 30
        if i < len(itens) - 1:
            d.line([(140, y - 16), (W - 80, y - 16)], fill=(180, 196, 220), width=2)
    rodape(d, 5)
    return img


# ---------- slide 6: degraus até a Integração ----------
def slide6():
    img = Image.new("RGB", (W, H), OFF); d = ImageDraw.Draw(img)
    d.text((80, 96), "Que tal dar o", font=outfit(78, 800), fill=AZUL_ESC)
    d.text((80, 178), "próximo passo", font=fr(104, 600), fill=AZUL)
    d.text((80, 300), "com a gente?", font=outfit(78, 800), fill=AZUL_ESC)
    # degraus subindo para a direita
    base, larg, alt = 1000, 190, 120
    cores = [AZUL_CLARO, (150, 180, 222), (70, 118, 186), AZUL]
    for k in range(4):
        x = 80 + k * (larg + 10); topo = base - (k + 1) * alt
        d.rounded_rectangle([x, topo, x + larg, base], 18, fill=cores[k])
    d.text((80 + 3 * (larg + 10) + larg // 2, base - 4 * alt + 40), "INTEGRAÇÃO", font=outfit(26, 800), fill=OFF, anchor="ma")
    # caminho tracejado subindo os degraus, com seta até a Integração
    pts = []
    for k in range(3):
        x0 = 80 + k * (larg + 10) + 30; x1 = 80 + (k + 1) * (larg + 10) + 30
        yk = base - (k + 1) * alt - 40; yk1 = base - (k + 2) * alt - 40
        pts += curva((x0, yk), ((x0 + x1) / 2, yk - 70), (x1, yk1), 24)[(1 if pts else 0):]
    tracejado(d, pts, VERM, larg=6, tam=16, vazio=12)
    fx, fy = pts[-1]; ang = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0])
    d.polygon([(fx + 24 * math.cos(ang), fy + 24 * math.sin(ang)), (fx + 16 * math.cos(ang + 2.5), fy + 16 * math.sin(ang + 2.5)),
               (fx + 16 * math.cos(ang - 2.5), fy + 16 * math.sin(ang - 2.5))], fill=VERM)
    paragrafo(d, (80, 1060), "A Integração é um encontro para você conhecer a nossa história, se aproximar das pessoas e descobrir como pode viver o propósito que Deus tem para você aqui na Livres.",
              outfit(32, 400), 920, CINZA, 1.3)
    rodape(d, 6)
    return img


# ---------- slide 7: horários + pastores + líderes (fotos com filtro) ----------
def cartao_pessoas(ph, tw, th, titulo, nomes, contatos):
    c = Image.new("RGBA", (tw, th), (255, 255, 255, 255)); c = arred(c, 30)
    pw = 300
    img = filtro(ph); img = arred(cobre(img, pw, th - 40), 22)
    c.paste(img, (20, 20), img)
    d = ImageDraw.Draw(c)
    d.text((pw + 50, 34), titulo, font=outfit(22, 700), fill=VERM)
    y = 76
    for n in nomes:
        for ln in quebra(d, n, outfit(32, 700), tw - pw - 80):
            d.text((pw + 50, y), ln, font=outfit(32, 700), fill=AZUL_ESC); y += 40
        y += 6
    for ct in contatos:
        d.text((pw + 50, y + 6), ct, font=outfit(26, 500), fill=CINZA); y += 36
    return c


def slide7():
    img = Image.new("RGB", (W, H), OFF); d = ImageDraw.Draw(img)
    y = paragrafo(d, (80, 90), "Se você chegou recentemente na Livres em Cristo e quer nos conhecer melhor,", outfit(36, 500), 920, AZUL_ESC, 1.25)
    d.text((80, y + 6), "temos um lugar", font=fr(72, 600), fill=AZUL)
    d.text((80, y + 86), "esperando por você!", font=fr(72, 600), fill=AZUL)
    y += 196
    chips = [("QUINTA", "19h30", "Culto"), ("DOMINGO", "18h", "Culto"), ("TERÇA", "19h30", "Sala de oração")]
    cw = (W - 160 - 2 * 20) // 3
    for i, (dia, hora, tipo) in enumerate(chips):
        x = 80 + i * (cw + 20)
        d.rounded_rectangle([x, y, x + cw, y + 150], 26, fill=AZUL if i < 2 else AZUL_ESC)
        d.text((x + 26, y + 20), dia, font=outfit(24, 700), fill=AZUL_CLARO)
        d.text((x + 26, y + 52), hora, font=outfit(50, 800), fill=OFF)
        d.text((x + 26, y + 112), tipo, font=outfit(22, 500), fill=AZUL_CLARO)
    y += 190
    tel = TELEFONES or {}
    pastores = Image.open(os.path.join(RAIZ, "post inst", "IMG_4449.JPG.jpeg")).convert("RGB").crop((60, 380, 1340, 1500))
    jovens = Image.open(os.path.join(RAIZ, "post inst", "IMG_4450.JPG.jpeg")).convert("RGB").crop((520, 260, 1760, 1380))
    c1 = cartao_pessoas(pastores, W - 160, 300, "NOSSOS PASTORES", ["Saulo Silva de Oliveira", "Ana Paula Oliveira"],
                        [f"Contato: {tel['pastores']}"] if "pastores" in tel else [])
    img.paste(c1, (80, y), c1); y += 320
    c2 = cartao_pessoas(jovens, W - 160, 300, "LÍDERES DA REDE JOVEM", ["Silas Roque", "Laura Roque"],
                        [f"Silas: {tel['silas']}", f"Laura: {tel['laura']}"] if "silas" in tel else [])
    img.paste(c2, (80, y), c2)
    d = ImageDraw.Draw(img)
    rodape(d, 7)
    lg = logo(AZUL_ESC); lg.thumbnail((56, 56), Image.LANCZOS); img.paste(lg, (W - 80 - lg.width, H - 110), lg)
    return img


for i, fn in enumerate([slide1, slide2, slide3, slide4, slide5, slide6, slide7], 1):
    fn().save(os.path.join(OUT, f"slide_{i:02d}.png"))
    print("slide", i)
