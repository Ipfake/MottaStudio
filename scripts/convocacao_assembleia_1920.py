# Propósito: versão 1920x1080 da arte "CONVOCAÇÃO — Assembleia Geral Extraordinária" (original vertical enviado
# pelo Matheus em convocacao_assembleia/referencia_vertical.jpg). Mesmos textos, mesma identidade (azul, amarelo,
# crachá "MEMBRO" com cordinha recortado do original, "CONVOCAÇÃO" grande na vertical, logo como marca-d'água).
# Layout em 3 faixas: conteúdo | CONVOCAÇÃO vertical | crachá (cordinha saindo pela borda direita).
# Uso (da raiz): py -3.12 scripts/convocacao_assembleia_1920.py
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PASTA = os.path.join(RAIZ, "convocacao_assembleia")
F = os.path.join(RAIZ, "fontes")
W, H = 1920, 1080
AMAR, BRANCO, AZUL_ESC = (253, 203, 8), (255, 255, 255), (6, 40, 92)


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), int(t)); f.set_variation_by_axes([w]); return f


def fundo():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # azul do original: (0,81,155) nas bordas -> (0,110,200) no meio
    t = np.clip(np.sqrt(((xx - W * 0.42) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.85)) ** 2), 0, 1)[..., None]
    a = np.array([8, 112, 205], np.float32) * (1 - t) + np.array([0, 62, 128], np.float32) * t
    # textura de fumaça suave (ruído em várias escalas)
    rng = np.random.default_rng(4)
    nuv = np.zeros((H, W), np.float32)
    for esc, peso in ((110, 0.7), (240, 1.0), (480, 0.8)):
        r = rng.normal(0, 1, (H // esc + 2, W // esc + 2)).astype(np.float32)
        nuv += peso * np.asarray(Image.fromarray(r).resize((W, H), Image.BICUBIC))
    nuv = (nuv - nuv.mean()) / nuv.std()
    a += nuv[..., None] * np.array([4, 12, 20], np.float32)
    a += rng.normal(0, 1.2, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def texto(d, x, y, s, f, cor, esp=0):
    b = d.textbbox((0, 0), s, font=f)
    for c in s:
        d.text((x, y - b[1]), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp
    return b[3] - b[1]


def painel(img, caixa, raio=26):
    x0, y0, x1, y1 = caixa
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(camada)
    d.rounded_rectangle(caixa, raio, fill=(40, 120, 215, 95), outline=(255, 255, 255, 40), width=2)
    sombra = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((x0, y0 + 10, x1, y1 + 10), raio, fill=(0, 20, 60, 70))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(16)))
    img.alpha_composite(camada)


def quebra(d, partes, f_norm, f_neg, larg):
    """Quebra texto com trechos em negrito. partes = [(texto, negrito)]. Devolve linhas = [[(palavra, negrito)]]."""
    palavras = [(p, neg) for txt, neg in partes for p in txt.split()]
    linhas, atual, w = [], [], 0
    for p, neg in palavras:
        f = f_neg if neg else f_norm
        wp = d.textlength(p + " ", font=f)
        if atual and w + d.textlength(p, font=f) > larg:
            linhas.append(atual); atual, w = [], 0
        atual.append((p, neg)); w += wp
    if atual:
        linhas.append(atual)
    return linhas


def icone_calendario(d, cx, cy, s, cor):
    w = max(3, int(s * 0.07))
    d.rounded_rectangle([cx - s / 2, cy - s * 0.42, cx + s / 2, cy + s * 0.5], s * 0.1, outline=cor, width=w)
    d.line([(cx - s / 2, cy - s * 0.15), (cx + s / 2, cy - s * 0.15)], fill=cor, width=w)
    for dx in (-0.22, 0.22):
        d.line([(cx + s * dx, cy - s * 0.55), (cx + s * dx, cy - s * 0.32)], fill=cor, width=w)
    for i in range(3):
        for j in range(2):
            px, py = cx + s * (-0.25 + 0.25 * i), cy + s * (0.08 + 0.2 * j)
            r = s * 0.05
            d.ellipse([px - r, py - r, px + r, py + r], fill=cor)


def icone_relogio(d, cx, cy, s, cor):
    w = max(3, int(s * 0.07))
    d.ellipse([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], outline=cor, width=w)
    d.line([(cx, cy - s * 0.3), (cx, cy), (cx + s * 0.22, cy + s * 0.12)], fill=cor, width=w, joint="curve")


def main():
    img = fundo()
    # marca-d'água da logo (como no original, atrás do cabeçalho)
    logo = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA").resize((380, 380), Image.LANCZOS)
    a = logo.getchannel("A").point(lambda v: int(v * 0.22)); logo.putalpha(a)
    img.alpha_composite(logo, (470, 18))
    d = ImageDraw.Draw(img)
    M = 80
    # ---- cabeçalho e título (coluna esquerda, alto)
    y = 78
    y += texto(d, M, y, "IGREJA BATISTA", outfit(32, 400), BRANCO, esp=6) + 14
    y += texto(d, M, y, "LIVRES EM CRISTO", outfit(44, 800), BRANCO, esp=1) + 22
    d.rounded_rectangle([M, y, M + 170, y + 7], 3, fill=AMAR); y += 7 + 44
    y_tit = y
    y += texto(d, M, y, "ASSEMBLEIA GERAL", outfit(82, 800), BRANCO) + 16
    y += texto(d, M, y, "EXTRAORDINÁRIA", outfit(82, 800), AMAR) + 26
    d.rounded_rectangle([M, y, M + 210, y + 7], 3, fill=AMAR)
    y_fim_tit = y + 7
    # ---- data e horário (à direita do título, centralizado na altura do título)
    cx0, cx1 = 925, 1400
    ch = 250
    cy0 = int((y_tit + y_fim_tit) / 2 - ch / 2)
    painel(img, (cx0, cy0, cx1, cy0 + ch)); d = ImageDraw.Draw(img)
    for i, (rot, val, ico) in enumerate((("DATA", "22 DE NOVEMBRO", icone_calendario), ("HORÁRIO", "8H", icone_relogio))):
        yc = cy0 + ch * (0.27 + 0.47 * i)
        ico(d, cx0 + 62, yc, 54, BRANCO)
        d.line([(cx0 + 112, yc - 36), (cx0 + 112, yc + 36)], fill=(255, 255, 255, 140), width=3)
        texto(d, cx0 + 134, yc - 38, rot, outfit(28, 700), AMAR)
        texto(d, cx0 + 134, yc - 2, val, outfit(36, 800), BRANCO)
    d.line([(cx0 + 30, cy0 + ch / 2), (cx1 - 30, cy0 + ch / 2)], fill=(255, 255, 255, 70), width=2)
    # ---- linha de baixo: convocação (esquerda) | propósito (direita)
    yb0, yb1 = 478, 1010
    lx0, lx1 = M, 860
    painel(img, (lx0, yb0, lx1, yb1)); d = ImageDraw.Draw(img)
    pad = 40
    yy = yb0 + pad
    fh = outfit(38, 800)
    yy += texto(d, lx0 + pad, yy, "CONVOCAÇÃO PARA OS MEMBROS", fh, AMAR) + 34
    fn, fb = outfit(30, 400), outfit(30, 700)
    partes = [("Se você é membro da Igreja Batista Livres em Cristo,", False), ("esta convocação é para você.", True),
              ("Os assuntos a serem tratados nesta Assembleia Geral Extraordinária são de extrema importância "
               "para o bom funcionamento da igreja e de suas atividades institucionais.", False)]
    for ln in quebra(d, partes, fn, fb, lx1 - lx0 - pad * 2):
        x = lx0 + pad
        for p, neg in ln:
            f = fb if neg else fn
            d.text((x, yy), p, font=f, fill=BRANCO); x += d.textlength(p + " ", font=f)
        yy += 44
    # propósito
    px0, px1 = 925, 1400
    yy = yb0 + pad                                  # mesmo topo do título do painel da esquerda
    texto(d, px0, yy, "PROPÓSITO DA ASSEMBLEIA:", outfit(33, 800), AMAR)
    itens = ["Anunciar a nova diretoria administrativa para o período de 2027 a 2029.",
             "Orientar os membros sobre seus direitos, deveres e responsabilidades.",
             "Apresentar novas atividades e cargos que estarão em exercício a partir do ano de 2027."]
    fi = outfit(27, 500)
    yy += 64
    for k, it in enumerate(itens):
        r = 25
        d.ellipse([px0, yy + 4, px0 + 2 * r, yy + 4 + 2 * r], fill=AMAR)
        d.text((px0 + r, yy + 4 + r), str(k + 1), font=outfit(30, 800), fill=AZUL_ESC, anchor="mm")
        lns = quebra(d, [(it, False)], fi, fi, px1 - px0 - 74)
        for j, ln in enumerate(lns):
            d.text((px0 + 74, yy + j * 33), " ".join(p for p, _ in ln), font=fi, fill=BRANCO)
        alt = max(2 * r + 8, len(lns) * 33)
        yy += alt + 14
        if k < 2:
            d.line([(px0 + 74, yy), (px1, yy)], fill=AMAR + (200,), width=2); yy += 18
    # assinatura: fechamento da carta, dentro do painel da convocação (alinhada à base do painel)
    fa1, fa2 = outfit(28, 400), outfit(32, 800)
    ys = yb1 - pad - 92
    texto(d, lx0 + pad, ys, "Atenciosamente,", fa1, BRANCO)
    texto(d, lx0 + pad, ys + 40, "Administração da IBMLC.", fa2, BRANCO)
    d.arc([lx0 + pad - 10, ys + 66, lx0 + pad + 400, ys + 130], 200, 340, fill=AMAR, width=5)
    # ---- CONVOCAÇÃO vertical (faixa do meio-direita)
    fv = outfit(10, 800)
    alvo = H - 120
    tam = 10
    while True:
        fv = outfit(tam, 800)
        b = d.textbbox((0, 0), "CONVOCAÇÃO", font=fv)
        if b[2] - b[0] >= alvo:
            break
        tam += 4
    camada = Image.new("RGBA", (b[2] - b[0] + 40, b[3] - b[1] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(camada).text((20 - b[0], 20 - b[1]), "CONVOCAÇÃO", font=fv, fill=BRANCO)
    camada = camada.rotate(90, expand=True, resample=Image.BICUBIC)
    xv = 1420
    sombra = Image.new("RGBA", img.size, (0, 0, 0, 0)); sombra.alpha_composite(
        Image.merge("RGBA", (*[Image.new("L", camada.size, 0)] * 3, camada.getchannel("A").point(lambda v: v // 3))),
        (xv + 6, int(H / 2 - camada.height / 2) + 10))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(10)))
    img.alpha_composite(camada, (xv, int(H / 2 - camada.height / 2)))
    # ---- crachá com a cordinha (recorte do original), cordinha saindo pela borda direita
    cr = Image.open(os.path.join(PASTA, "cracha_cordinha_recorte.png")).convert("RGBA")
    k = (H - 40) / cr.height
    cr = cr.resize((int(cr.width * k), int(cr.height * k)), Image.LANCZOS)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.alpha_composite(Image.merge("RGBA", (*[Image.new("L", cr.size, 0)] * 3, cr.getchannel("A").point(lambda v: int(v * 0.45)))),
                       (W - cr.width + 8, 30 + 14))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(cr, (W - cr.width, 30))
    img.convert("RGB").save(os.path.join(PASTA, "convocacao_assembleia_1920x1080.jpg"), quality=95)
    print("ok", tam, cr.size)


main()
