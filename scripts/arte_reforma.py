# Propósito: artes da ministração "A URGÊNCIA DE UMA REFORMA" (Presb. Daniel, 12/11/2026) no mesmo estilo do
# 06_ceia.jpg (posts_instagram): foto quente do pregador, título pequeno + palavra gigante condensada creme
# ATRÁS da cabeça (recorte por máscara), sombra da pessoa sobre as letras, tag com o nome, textos nos cantos,
# logo no centro de baixo, vinheta e grão.
# Saídas: vertical 1080x1350 (feed) e duas 1920x1080: (A) composição central igual à do post,
#         (B) título à esquerda e pregador à direita.
# Uso (da raiz do projeto): py -3.12 scripts/arte_reforma.py . <pasta_saida>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
FOTO = os.path.join(RAIZ, "WhatsApp Image 2026-11-12 at 19.02.37.jpeg")      # foto nova enviada pelo Matheus (1365x2048)
MASC = os.path.join(RAIZ, "scripts", "mascaras", "m_daniel2.png")   # scripts/recorte_daniel2.py
FONTES = os.path.join(RAIZ, "fontes")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
CREME = (239, 231, 218)

ROTULO, GIGANTE = "A URGÊNCIA DE UMA", "REFORMA."
TAG = "Presb. Daniel Alves"
ESQ, DIR = [], ["QUINTA · 19H30", "IGREJA LIVRES"]


def fonte(tam, estilo="Bold Condensed"):
    if estilo == "Bold Condensed":
        f = ImageFont.truetype(os.path.join(FONTES, "Archivo-VF.ttf"), tam); f.set_variation_by_axes([820, 62]); return f
    f = ImageFont.truetype(os.path.join(FONTES, "Outfit-VF.ttf"), tam)
    f.set_variation_by_axes([{"Bold": 700, "SemiBold": 600}.get(estilo, 700)]); return f


def graduar(img):
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.12 + 0.5, 0, 1)
    lum = a.mean(axis=2, keepdims=True); a = lum + (a - lum) * 0.92
    a[..., 0] *= 1.07; a[..., 1] *= 1.02; a[..., 2] *= 0.92
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def largura(d, txt, f):
    b = d.textbbox((0, 0), txt, font=f); return b[2] - b[0]


def espacado(d, xy, txt, f, cor, esp=0, ancora="l"):
    x, y = xy
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    x -= tot / 2 if ancora == "c" else (tot if ancora == "r" else 0)
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp


class Arte:
    def __init__(self, W, H):
        self.W, self.H = W, H

    def camadas(self, escala, x, y_topo, desfoque=30, borda_topo=260, lado=160):
        W, H = self.W, self.H
        foto = graduar(Image.open(FOTO)); masc = Image.open(MASC).convert("L")
        fw, fh = int(foto.width * escala), int(foto.height * escala)
        foto = foto.resize((fw, fh), Image.LANCZOS); masc = masc.resize((fw, fh), Image.LANCZOS)
        s = max(W / foto.width, H / foto.height)
        fundo = foto.resize((int(foto.width * s) + 2, int(foto.height * s) + 2), Image.LANCZOS).crop((0, 0, W, H))
        fundo = Image.eval(fundo.filter(ImageFilter.GaussianBlur(desfoque)), lambda v: int(v * 0.6)).convert("RGBA")
        lat = np.ones((fh, fw), np.float32)               # esfumado das laterais e da base (vale também para o recorte)
        grad = lat
        b = min(borda_topo, fh // 3)
        if y_topo + fh < H:                                   # foto mais aberta: base também esfuma
            bb = min(320, fh // 3); grad[-bb:] *= (lambda t: t * t * (3 - 2 * t))(np.linspace(1, 0, bb))[:, None]
        if x > 0:
            grad[:, :lado] *= (lambda t: t * t * (3 - 2 * t))(np.linspace(0, 1, lado))[None, :]
        if x + fw < W:
            grad[:, -lado:] *= (lambda t: t * t * (3 - 2 * t))(np.linspace(1, 0, lado))[None, :]
        grad = lat.copy()
        if y_topo > 0:
            grad[:b] *= np.linspace(0, 1, b)[:, None]
        nitida = Image.new("RGBA", (W, H)); nitida.paste(foto.convert("RGBA"), (x, y_topo), Image.fromarray((grad * 255).astype(np.uint8)))
        # o topo da cabeça já vem cortado na foto original: em vez de uma linha reta no cabelo, o recorte
        # se dissolve nas primeiras linhas (as letras aparecem por cima dessa faixa, como se a cabeça saísse de trás)
        if y_topo > 0:
            m = np.asarray(masc, np.float32)
            faixa = max(40, int(fh * 0.16))
            m[:faixa] *= (np.linspace(0, 1, faixa) ** 1.6)[:, None]
            masc = Image.fromarray(m.astype(np.uint8))
        masc = Image.fromarray((np.asarray(masc, np.float32) * lat).astype(np.uint8))   # corpo some junto com as bordas da foto
        pessoa = Image.new("RGBA", (W, H)); pessoa.paste(foto.convert("RGBA"), (x, y_topo), masc)
        return fundo, nitida, pessoa

    def sombra(self, pessoa, txt, desfoque=18, desloc=(10, 14), forca=0.65):
        a = Image.new("L", (self.W, self.H), 0)
        a.paste(pessoa.getchannel("A").filter(ImageFilter.GaussianBlur(desfoque)), desloc)
        alfa = (np.asarray(a, np.float32) / 255) * (np.asarray(txt.getchannel("A"), np.float32) / 255) * forca
        s = Image.new("RGBA", (self.W, self.H), (8, 5, 4, 0)); s.putalpha(Image.fromarray((alfa * 255).astype(np.uint8)))
        return s

    def degrade_base(self, img, altura=420, forca=215):
        a = np.zeros((self.H, self.W), np.float32); a[self.H - altura:] = np.linspace(0, forca, altura)[:, None]
        g = Image.new("RGBA", (self.W, self.H)); g.putalpha(Image.fromarray(a.astype(np.uint8)))
        return Image.alpha_composite(img, g)

    def tag(self, img, xy, txt, tam=28):
        d = ImageDraw.Draw(img); f = fonte(tam, "SemiBold"); w = largura(d, txt, f); x, y = xy
        d.rounded_rectangle((x, y, x + w + 40, y + int(tam * 1.86)), radius=12, fill=(18, 18, 18, 235))
        d.text((x + 20, y + int(tam * 0.36)), txt, font=f, fill=(255, 255, 255))

    def cantos(self, img, esq, dir_, tam=30, margem=60, y=None):
        d = ImageDraw.Draw(img); f = fonte(tam, "Bold"); y = self.H - int(tam * 4.7) if y is None else y
        for i, ln in enumerate(esq):
            d.text((margem, y + i * int(tam * 1.2)), ln, font=f, fill=CREME)
        for i, ln in enumerate(dir_):
            espacado(d, (self.W - margem, y + i * int(tam * 1.2)), ln, f, CREME, ancora="r")

    def logo(self, img, tam=84, x=None, y=None):
        lg = Image.open(LOGO).convert("RGBA").resize((tam, tam), Image.LANCZOS)
        a = np.asarray(lg).copy(); a[..., 3] = (a[..., 3] * 0.9).astype(np.uint8)
        img.alpha_composite(Image.fromarray(a), (int((self.W - tam) / 2) if x is None else x, self.H - tam - 50 if y is None else y))

    def finaliza(self, img, nome):
        W, H = self.W, self.H
        a = np.asarray(img.convert("RGB")).astype(np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a *= (1 - 0.45 * np.clip(dd - 0.55, 0, 1) ** 1.5)[..., None]
        a += np.random.default_rng(7).normal(0, 2.5, a.shape[:2])[..., None]
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(SAIDA, nome), quality=95)
        print(nome)


def gigante_centro(arte, camada, txt, y, alvo):
    d = ImageDraw.Draw(camada); f = fonte(300); f = fonte(int(300 * alvo / largura(d, txt, f)))
    b = d.textbbox((0, 0), txt, font=f)
    d.text(((arte.W - (b[2] - b[0])) / 2 - b[0], y - b[1]), txt, font=f, fill=CREME)
    return b[3] - b[1]


def composicao_central(arte, nome, escala, cx, y_topo, y_gig, alvo, y_rot, tam_rot, tag_xy, tam_tag=28, tam_canto=30, tam_logo=84, lado=160):
    fw = int(1365 * escala)
    fundo, nitida, pessoa = arte.camadas(escala, int(arte.W / 2 - cx * fw), y_topo, lado=lado)
    img = Image.alpha_composite(fundo, nitida)
    txt = Image.new("RGBA", (arte.W, arte.H)); d = ImageDraw.Draw(txt)
    espacado(d, (arte.W / 2, y_rot), ROTULO, fonte(tam_rot, "Bold"), CREME, esp=6, ancora="c")
    gigante_centro(arte, txt, GIGANTE, y_gig, alvo)
    img = Image.alpha_composite(img, txt)
    img = Image.alpha_composite(img, arte.sombra(pessoa, txt))
    img = Image.alpha_composite(img, pessoa)
    img = arte.degrade_base(img, altura=int(arte.H * 0.31))
    arte.tag(img, tag_xy, TAG, tam_tag)
    arte.cantos(img, ESQ, DIR, tam_canto)
    arte.logo(img, tam_logo)
    arte.finaliza(img, nome)


def composicao_esquerda(arte, nome, esc, rosto_x, topo_cabeca, tx, ty, larg_gig, tam_rot, tam_tag, tam_canto, tam_logo,
                       lado=260, sombra_larg=None, margem=None, centro_x=None):
    """Estilo aprovado pelo Matheus (12/11): título à esquerda, pregador grande à direita, sem sobreposição."""
    W, H = arte.W, arte.H
    fw = int(1365 * esc)
    fundo, nitida, _ = arte.camadas(esc, int(rosto_x - 0.586 * fw), int(topo_cabeca - 560 * esc), borda_topo=200, lado=lado)
    img = Image.alpha_composite(fundo, nitida)
    sl = sombra_larg or int(W * 0.57)
    a = np.zeros((H, W), np.float32); a[:, :sl] = np.linspace(200, 0, sl)[None, :]
    g = Image.new("RGBA", (W, H)); g.putalpha(Image.fromarray(a.astype(np.uint8))); img = Image.alpha_composite(img, g)
    d = ImageDraw.Draw(img)
    # bloco de texto CENTRALIZADO (pedido do Matheus): rótulo, palavra gigante e tag alinhados pelo centro,
    # e o bloco no meio da altura (16:9) ou no centro da largura (vertical) — harmonia entre os elementos
    frot = fonte(tam_rot, "Bold")
    f = fonte(300); f = fonte(int(300 * larg_gig / largura(d, GIGANTE, f)))
    b = d.textbbox((0, 0), GIGANTE, font=f); hg = b[3] - b[1]
    ftag = fonte(tam_tag, "SemiBold"); wtag = largura(d, TAG, ftag) + 40; htag = int(tam_tag * 1.86)
    gap1, gap2 = int(tam_rot * 0.75), int(tam_tag * 1.3)
    total = tam_rot + gap1 + hg + gap2 + htag
    cx = centro_x if centro_x is not None else tx + larg_gig / 2
    y0 = int(H / 2 - total / 2) if ty is None else ty
    espacado(d, (cx, y0), ROTULO, frot, CREME, esp=6, ancora="c")
    yg = y0 + tam_rot + gap1
    d.text((cx - (b[2] - b[0]) / 2 - b[0], yg - b[1]), GIGANTE, font=f, fill=CREME)
    arte.tag(img, (int(cx - wtag / 2), yg + hg + gap2), TAG, tam_tag)
    img = arte.degrade_base(img, altura=int(H * 0.28), forca=170)
    arte.cantos(img, ESQ, DIR, tam_canto, margem=margem or tx)
    arte.logo(img, tam_logo)
    arte.finaliza(img, nome)


if __name__ == "__main__":                     # só gera as artes do Daniel quando rodado direto (outros scripts importam as funções)
    # 1920x1080 (A): pregador maior (perto do estilo da imagem de referência), mas mostrando microfone e mão
    composicao_esquerda(Arte(1920, 1080), "reforma_1920x1080_A.jpg", 0.74, 1460, 110, 110, None, 1000, 62, 38, 38, 88, lado=200)
    # 1920x1080 (B): enquadramento mais aberto
    composicao_esquerda(Arte(1920, 1080), "reforma_1920x1080_B.jpg", 0.60, 1400, 150, 110, None, 1000, 62, 38, 38, 88, lado=300)
    # vertical 1080x1350 (feed): título no alto à esquerda, pregador grande embaixo à direita
    composicao_esquerda(Arte(1080, 1350), "reforma_feed_1080x1350.jpg", 0.80, 660, 560, 65, 92, 950, 52, 34, 34, 88, centro_x=540,
                        lado=200, sombra_larg=760, margem=70)
