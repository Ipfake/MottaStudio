# Propósito: arte do culto com o convidado Otho Rodegheri, "UMA HERANÇA MELHOR", refeita no ESTILO APROVADO
# (arte "A urgência de uma reforma", 12/11): foto quente e escura com grão, título à esquerda (rótulo + palavra
# gigante creme em Archivo condensada), pregador grande à direita sem sobreposição, tag escura com o nome,
# canto com "IGREJA LIVRES", logo no centro de baixo, bloco de texto centralizado (regra de harmonia).
# Fonte da imagem: a arte enviada (convidado_otho/referencia_convidado.png) — pessoa recortada (scripts/recorte_otho.py)
# e fundo limpo (texto e logo antigos apagados por inpainting, depois bem desfocado).
# Saídas: YouTube 1920x1080 e Instagram feed 1080x1350.
# Uso (da raiz): py -3.12 scripts/arte_convidado_otho.py
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PASTA = os.path.join(RAIZ, "convidado_otho")
sys.argv = [sys.argv[0], RAIZ, PASTA]                       # arte_reforma lê RAIZ e SAIDA da linha de comando
import arte_reforma as AR  # noqa: E402  (fonte, graduar, Arte.tag/cantos/logo/finaliza/degrade_base, espacado)

ROTULO, GIGANTE = "UMA HERANÇA", "MELHOR."
TAG = "Convidado · Otho Rodegheri"
DIR = ["IGREJA LIVRES"]
COR_ORIGINAL = True          # 15/11: "faz na mesma cor do original" (azul-ciano do palco, sem aquecer)
REF = os.path.join(PASTA, "referencia_convidado.png")
MASC = os.path.join(RAIZ, "scripts", "mascaras", "m_otho.png")


def placa_fundo():
    """Fundo sem o texto e a logo antigos: máscara do que é claro e pouco saturado (letras) + inpainting."""
    im = cv2.imread(REF)
    pessoa = cv2.imread(MASC, 0)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    letras = ((hsv[..., 2] > 150) & (hsv[..., 1] < 90)).astype(np.uint8) * 255
    letras[pessoa > 40] = 0
    letras[:, :] = cv2.dilate(letras, np.ones((9, 9), np.uint8))
    tira = np.zeros_like(letras); tira[pessoa > 40] = 255
    tira = cv2.dilate(tira, np.ones((25, 25), np.uint8))          # a pessoa também sai do fundo
    alvo = cv2.max(letras, tira)
    peq = cv2.resize(im, None, fx=0.5, fy=0.5); mp = cv2.resize(alvo, None, fx=0.5, fy=0.5)
    limpo = cv2.inpaint(peq, mp, 9, cv2.INPAINT_TELEA)
    limpo = limpo[18:522, 16:944]                                  # tira a moldura azul da arte original
    return Image.fromarray(cv2.cvtColor(limpo, cv2.COLOR_BGR2RGB))


def pessoa_rgba():
    im = Image.open(REF).convert("RGB")
    m = Image.open(MASC).convert("L")
    rgba = (im if COR_ORIGINAL else AR.graduar(im)).convert("RGBA"); rgba.putalpha(m)
    return rgba.crop(m.getbbox())


def compor(W, H, nome, esc, dir_px, larg_gig, tam_rot, tam_tag, tam_canto, tam_logo, cx_txt=None, y_txt=None,
           sombra_larg=None, margem=110, assinatura="abaixo"):
    arte = AR.Arte(W, H)
    placa = placa_fundo() if COR_ORIGINAL else AR.graduar(placa_fundo())
    s = max(W / placa.width, H / placa.height)
    fundo = placa.resize((int(placa.width * s) + 2, int(placa.height * s) + 2), Image.LANCZOS)
    fundo = fundo.crop(((fundo.width - W) // 2, (fundo.height - H) // 2, (fundo.width - W) // 2 + W, (fundo.height - H) // 2 + H))
    fundo = Image.eval(fundo.filter(ImageFilter.GaussianBlur(26)), lambda v: int(v * (0.85 if COR_ORIGINAL else 0.62))).convert("RGBA")
    img = fundo
    # pessoa: ancorada embaixo (o corpo já vem cortado na base), mão a dir_px da borda direita
    p = pessoa_rgba()
    p = p.resize((int(p.width * esc), int(p.height * esc)), Image.LANCZOS)
    x = W - dir_px - p.width
    y = H - p.height
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    gx, gy, gr = x + p.width * 0.38, y + p.height * 0.18, H * 0.62
    brilho = np.exp(-(((xx - gx) / gr) ** 2 + ((yy - gy) / (gr * 0.8)) ** 2)) * (70 if COR_ORIGINAL else 95)
    gl = Image.new("RGBA", (W, H), ((40, 185, 225) if COR_ORIGINAL else (255, 150, 70)) + (0,)); gl.putalpha(Image.fromarray(brilho.astype(np.uint8)))
    img = Image.alpha_composite(img, gl)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel("A").point(lambda v: int(v * 0.55)))
    sombra.alpha_composite(sh, (x + 14, y + 10)); img = Image.alpha_composite(img, sombra.filter(ImageFilter.GaussianBlur(22)))
    # escurecido à esquerda (para o título)
    sl = sombra_larg or int(W * 0.57)
    a = np.zeros((H, W), np.float32); a[:, :sl] = np.linspace(200, 0, sl)[None, :]
    g = Image.new("RGBA", (W, H)); g.putalpha(Image.fromarray(a.astype(np.uint8))); img = Image.alpha_composite(img, g)
    img.alpha_composite(p, (x, y))
    # bloco de texto centralizado
    d = ImageDraw.Draw(img)
    frot = AR.fonte(tam_rot, "Bold")
    f = AR.fonte(300); f = AR.fonte(int(300 * larg_gig / AR.largura(d, GIGANTE, f)))
    b = d.textbbox((0, 0), GIGANTE, font=f); hg = b[3] - b[1]
    ftag = AR.fonte(tam_tag, "SemiBold"); wtag = AR.largura(d, TAG, ftag) + 40; htag = int(tam_tag * 1.86)
    gap1, gap2 = int(tam_rot * 0.75), int(tam_tag * 1.3)
    total = tam_rot + gap1 + hg + gap2 + htag
    cx = cx_txt if cx_txt is not None else margem + larg_gig / 2
    y0 = int(H / 2 - total / 2) if y_txt is None else y_txt
    AR.espacado(d, (cx, y0), ROTULO, frot, AR.CREME, esp=6, ancora="c")
    yg = y0 + tam_rot + gap1
    d.text((cx - (b[2] - b[0]) / 2 - b[0], yg - b[1]), GIGANTE, font=f, fill=AR.CREME)
    arte.tag(img, (int(cx - wtag / 2), yg + hg + gap2), TAG, tam_tag)
    img = arte.degrade_base(img, altura=int(H * 0.28), forca=170)
    d = ImageDraw.Draw(img)
    fc = AR.fonte(tam_canto, "Bold")
    if assinatura == "abaixo":                       # 16:9: logo + nome juntos, centralizados no eixo do título
        wn = AR.largura(d, DIR[0], fc); tot = tam_logo + 22 + wn
        xl = int(cx - tot / 2); yl = H - tam_logo - 56
        arte.logo(img, tam_logo, x=xl, y=yl)
        d.text((xl + tam_logo + 22, yl + tam_logo / 2), DIR[0], font=fc, fill=AR.CREME, anchor="lm")
    else:                                            # 4:5: logo no canto esquerdo, nome no canto direito, mesma linha
        yl = H - tam_logo - 56
        arte.logo(img, tam_logo, x=margem, y=yl)
        AR.espacado(d, (W - margem, yl + tam_logo / 2 - tam_canto * 0.62), DIR[0], fc, AR.CREME, ancora="r")
    arte.finaliza(img, nome)
    print("  pessoa x", x, "a", x + p.width, "| texto x", int(cx - larg_gig / 2), "a", int(cx + larg_gig / 2), "| texto y", y0, "a", yg + hg + gap2 + htag)


# YouTube 16:9: título à esquerda, Otho à direita com a mão perto da borda
compor(1920, 1080, "otho_youtube_1920x1080.jpg", 1.0, 30, 860, 62, 38, 38, 88)
# Instagram feed 4:5: título no alto, Otho grande embaixo à direita
compor(1080, 1350, "otho_feed_1080x1350.jpg", 0.98, 8, 900, 52, 34, 34, 88, cx_txt=540, y_txt=70, sombra_larg=760, margem=70,
       assinatura="cantos")
