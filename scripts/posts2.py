# Propósito: carrossel de Instagram (1080x1350) no estilo das referências da Abba Pai:
# foto colorida em tela cheia com cor quente/cinematográfica, título gigante ATRÁS da pessoa
# (recorte por máscara), tag com o nome, textos pequenos nos cantos e granulação.
# Frases tiradas da transcrição da ministração. Uso: python posts2.py <raiz_projeto> <pasta_mascaras>
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, MASC = sys.argv[1], sys.argv[2]
SAIDA = os.path.join(RAIZ, "posts_instagram")
FOTOS = os.path.join(RAIZ, "membros da livres", "Prebistero")   # fotos originais (sem filtro)
FONTES = os.path.join(RAIZ, "fontes")                          # Google Fonts (OFL)
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
W, H = 1080, 1350
CREME = (239, 231, 218)
VERM = (219, 0, 0)
CORAL = (226, 110, 86)

FOTO = {
    # fotos de maior resolução do Presb. Ronaldo (2048 px) no lugar das de 1170 px
    "ronaldo": ("FB_IMG_1794266059796.jpg.jpeg", "m_ronaldo_mic.png"),   # com microfone, 2048x1365
    "orando": ("FB_IMG_1794265970206.jpg.jpeg", "m_orando2.png"),        # orando, 1365x2048
    "ronaldo2": ("FB_IMG_1794266113681.jpg.jpeg", None),                 # camisa marrom, 2048x1365
    "ronaldo3": ("FB_IMG_1794266116448.jpg.jpeg", None),                 # no púlpito, 2048x1596
    "daniel": ("FB_IMG_1794253862052.jpg.jpeg", "m_daniel.png"),         # 1365x909 (única do Daniel)
}


def fonte(tam, estilo="Bold Condensed"):
    """'Bold Condensed' = Archivo extra condensada (títulos gigantes); demais = Outfit."""
    if estilo == "Bold Condensed":
        f = ImageFont.truetype(os.path.join(FONTES, "Archivo-VF.ttf"), tam)
        f.set_variation_by_axes([820, 62])          # peso, largura (62 = extra condensada)
        return f
    pesos = {"Bold": 700, "SemiBold": 600, "Regular": 400}
    f = ImageFont.truetype(os.path.join(FONTES, "Outfit-VF.ttf"), tam)
    f.set_variation_by_axes([pesos.get(estilo, 700)])
    return f


def bodoni(tam):
    """Serifada das frases: Fraunces com alto contraste (tamanho óptico máximo)."""
    f = ImageFont.truetype(os.path.join(FONTES, "Fraunces-VF.ttf"), tam)
    f.set_variation_by_axes([144, 560, 0, 0])
    return f


EXPOSICAO = {"ronaldo": 1.05, "orando": 1.1, "ronaldo2": 1.05, "ronaldo3": 1.05, "daniel": 1.0}


def graduar(img, quente=1.0, escuro=0.0, gama=1.0):
    """Cor cinematográfica quente: exposição, contraste, médios quentes."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255
    a = a ** (1 / gama)
    a = np.clip((a - 0.5) * 1.12 + 0.5, 0, 1)
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * 0.92                                    # saturação um pouco menor
    a[..., 0] *= 1 + 0.07 * quente
    a[..., 1] *= 1 + 0.02 * quente
    a[..., 2] *= 1 - 0.08 * quente
    a = a * (1 - escuro)
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def vinheta_grao(img, forca=0.45, grao=2.5):
    a = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - forca * np.clip(d - 0.55, 0, 1) ** 1.5)[..., None]
    a += np.random.default_rng(7).normal(0, grao, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def camadas_foto(nome, escala, cx, y_topo, desfoque_fundo=30):
    """Devolve (fundo, foto nítida com topo esfumado, pessoa recortada), todas RGBA 1080x1350.
    cx = fração da largura da foto que fica no centro do quadro."""
    arq, marq = FOTO[nome]
    foto = graduar(Image.open(os.path.join(FOTOS, arq)), gama=EXPOSICAO[nome])
    masc = Image.open(os.path.join(MASC, marq)).convert("L") if marq else Image.new("L", foto.size, 0)
    escala = escala * masc.width / foto.width       # escalas foram definidas para a foto original
    fw, fh = int(foto.width * escala), int(foto.height * escala)
    foto = foto.resize((fw, fh), Image.LANCZOS)
    masc = masc.resize((fw, fh), Image.LANCZOS)
    x = int(W / 2 - cx * fw)
    # fundo: a própria foto cobrindo o quadro, bem desfocada e escura
    s = max(W / foto.width, H / foto.height)
    fundo = foto.resize((int(foto.width * s) + 2, int(foto.height * s) + 2), Image.LANCZOS)
    fundo = fundo.crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(desfoque_fundo))
    fundo = Image.eval(fundo, lambda v: int(v * 0.6)).convert("RGBA")
    nitida = Image.new("RGBA", (W, H))
    alfa = Image.new("L", (fw, fh), 255)
    grad = np.ones((fh, fw), np.float32)
    borda = min(260, fh // 3)
    if y_topo > 0:
        grad[:borda] = np.linspace(0, 1, borda)[:, None]
    lado = 120                                                    # esfuma as laterais, se sobrarem
    if x > 0:
        grad[:, :lado] *= np.linspace(0, 1, lado)[None, :]
    if x + fw < W:
        grad[:, -lado:] *= np.linspace(1, 0, lado)[None, :]
    alfa = Image.fromarray((grad * 255).astype(np.uint8))
    nitida.paste(foto.convert("RGBA"), (x, y_topo), alfa)
    pessoa = Image.new("RGBA", (W, H))
    pessoa.paste(foto.convert("RGBA"), (x, y_topo), masc)
    return fundo, nitida, pessoa


def largura(d, txt, f, esp=0):
    b = d.textbbox((0, 0), txt, font=f)
    return b[2] - b[0] + esp * (len(txt) - 1)


def texto_espacado(d, xy, txt, f, cor, esp=0, ancora="l"):
    # avança pela largura tipográfica de cada letra (respeita o espaço lateral do desenho da fonte)
    x, y = xy
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    if ancora == "c":
        x -= tot / 2
    elif ancora == "r":
        x -= tot
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor)
        x += d.textlength(ch, font=f) + esp


def gigante(camada, linhas, y, alvo=990, cor=CREME, entrelinha=0.86, estilo="Bold Condensed"):
    """Escreve linhas enormes, cada uma ajustada para ocupar `alvo` px de largura."""
    d = ImageDraw.Draw(camada)
    for ln in linhas:
        tam = 300
        f = fonte(tam, estilo)
        tam = int(tam * alvo / largura(d, ln, f))
        f = fonte(tam, estilo)
        b = d.textbbox((0, 0), ln, font=f)
        d.text(((W - (b[2] - b[0])) / 2 - b[0], y - b[1]), ln, font=f, fill=cor)
        y += int((b[3] - b[1]) / entrelinha * 0.98)
    return y


def degrade_base(img, altura=420, forca=210):
    g = Image.new("RGBA", (W, H))
    a = np.zeros((H, W), np.float32)
    a[H - altura:] = np.linspace(0, forca, altura)[:, None]
    g.putalpha(Image.fromarray(a.astype(np.uint8)))
    return Image.alpha_composite(img, g)


def tag(img, xy, txt):
    d = ImageDraw.Draw(img)
    f = fonte(28, "SemiBold")
    w = largura(d, txt, f)
    x, y = xy
    d.rounded_rectangle((x, y, x + w + 40, y + 52), radius=12, fill=(18, 18, 18, 235))
    d.text((x + 20, y + 10), txt, font=f, fill=(255, 255, 255))


def cantos(img, esq, dir_, cor=CREME):
    d = ImageDraw.Draw(img)
    f = fonte(30, "Bold")
    for i, ln in enumerate(esq):
        d.text((60, H - 140 + i * 36), ln, font=f, fill=cor)
    for i, ln in enumerate(dir_):
        texto_espacado(d, (W - 60, H - 140 + i * 36), ln, f, cor, ancora="r")


def logo(img, tam=84, y=None, x=None, opac=0.9):
    lg = Image.open(LOGO).convert("RGBA").resize((tam, tam), Image.LANCZOS)
    a = np.asarray(lg).copy()
    a[..., 3] = (a[..., 3] * opac).astype(np.uint8)
    lg = Image.fromarray(a)
    img.alpha_composite(lg, (int((W - tam) / 2) if x is None else x, H - tam - 50 if y is None else y))


def salvar(img, nome):
    img = vinheta_grao(img.convert("RGB"))
    img.save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


def sombra_sobre_texto(pessoa, txt, desfoque=18, desloc=(10, 14), forca=0.65):
    """Sombra suave da pessoa projetada só sobre as letras: dá profundidade e disfarça a borda do recorte."""
    a = pessoa.getchannel("A").filter(ImageFilter.GaussianBlur(desfoque))
    a = Image.new("L", (W, H), 0).copy()
    a.paste(pessoa.getchannel("A").filter(ImageFilter.GaussianBlur(desfoque)), desloc)
    alfa = (np.asarray(a, np.float32) / 255) * (np.asarray(txt.getchannel("A"), np.float32) / 255) * forca
    s = Image.new("RGBA", (W, H), (8, 5, 4, 0))
    s.putalpha(Image.fromarray((alfa * 255).astype(np.uint8)))
    return s


def realcar_cabeca(pessoa, y0, y1):
    """Cabelo preto sobre fundo preto fica invisível e a letra parece 'cortada' do nada.
    Clareia levemente os tons escuros da cabeça e acende uma luz de recorte (rim light) suave
    no contorno, só na faixa da cabeça (linhas y0-y1, com transição suave)."""
    a = np.asarray(pessoa).astype(np.float32)
    faixa = np.zeros(H, np.float32)
    faixa[y0:y1] = 1
    faixa = cv2_suave(faixa, 40)[:, None]
    rgb = a[..., :3] / 255
    clareado = rgb ** (1 / 1.55)                                    # levanta sombras (cabelo aparece)
    rgb = rgb * (1 - faixa[..., None] * 0.85) + clareado * faixa[..., None] * 0.85
    alfa = a[..., 3] / 255
    miolo = np.asarray(Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)),
                       np.float32) / 255
    borda = np.clip(alfa - miolo, 0, 1)
    borda = np.asarray(Image.fromarray((borda * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)),
                       np.float32) / 255 * faixa
    luz = np.array([1.0, 0.9, 0.78], np.float32)                     # luz quente
    rgb = rgb * (1 - borda[..., None] * 0.55) + luz * borda[..., None] * 0.55
    a[..., :3] = np.clip(rgb, 0, 1) * 255
    return Image.fromarray(a.astype(np.uint8))


def cv2_suave(v, s):
    k = np.exp(-0.5 * (np.arange(-3 * s, 3 * s + 1) / s) ** 2)
    return np.convolve(v, k / k.sum(), mode="same")


def slide_foto(nome_arq, foto, escala, cx, y_topo, rotulo, linhas, y_txt, tag_txt, tag_xy, esq, dir_,
               cor_gig=CREME, y_rot=None, tam_rot=46, realce=None):
    fundo, nitida, pessoa = camadas_foto(foto, escala, cx, y_topo)
    if realce:
        pessoa = realcar_cabeca(pessoa, *realce)
    img = Image.alpha_composite(fundo, nitida)
    txt = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(txt)
    if rotulo:
        texto_espacado(d, (W / 2, y_rot if y_rot else y_txt - 70), rotulo, fonte(tam_rot, "Bold"), CREME, esp=6, ancora="c")
    gigante(txt, linhas, y_txt, cor=cor_gig)
    img = Image.alpha_composite(img, txt)
    img = Image.alpha_composite(img, sombra_sobre_texto(pessoa, txt))   # efeito: pessoa projeta sombra nas letras
    img = Image.alpha_composite(img, pessoa)                      # pessoa na frente do título
    img = degrade_base(img)
    if tag_txt:
        tag(img, tag_xy, tag_txt)
    cantos(img, esq, dir_)
    logo(img)
    salvar(img, nome_arq)


def slide_frase(nome_arq, foto, escala, cx, y_topo, rotulo, linhas, destaque, credito):
    """Frase grande em Bodoni condensada sobre foto escurecida."""
    fundo, nitida, _ = camadas_foto(foto, escala, cx, y_topo)
    img = Image.alpha_composite(fundo, nitida)
    escurece = Image.new("RGBA", (W, H))
    a = np.zeros((H, W), np.float32)
    a[:] = np.linspace(185, 40, H)[:, None]                       # mais escuro em cima, onde fica a frase
    escurece.putalpha(Image.fromarray(a.astype(np.uint8)))
    img = Image.alpha_composite(img, escurece)
    d = ImageDraw.Draw(img)
    texto_espacado(d, (80, 150), rotulo, fonte(34, "Bold"), CORAL, esp=7)
    tam = 116
    maior = max(largura(d, ln, bodoni(tam)) for ln in linhas)
    if maior > 920:                                   # ajusta para a linha mais longa caber na largura
        tam = int(tam * 920 / maior)
    f = bodoni(tam)
    y = 215
    for ln in linhas:
        x = 80
        for pal in ln.split(" "):
            cor = CORAL if pal.strip(".,").upper() in destaque else CREME
            d.text((x, y), pal, font=f, fill=cor)
            x += largura(d, pal + " ", f)
        y += int(tam * 1.02)
    d.rectangle((80, y + 40, 200, y + 48), fill=CORAL)
    d.text((80, y + 75), credito, font=fonte(32, "SemiBold"), fill=CREME)
    logo(img)
    salvar(img, nome_arq)


os.makedirs(SAIDA, exist_ok=True)

# 1. Capa: título atrás do Presb. Ronaldo
slide_foto("01_capa.jpg", "ronaldo", 0.86, 0.51, 300, "DEUS TEM UM", ["PLANO DE", "REDENÇÃO"], 150,
           "presb. ronaldo", (700, 990), ["EFÉSIOS", "1:9-10"], ["CULTO DE CEIA", "IGREJA LIVRES"],
           realce=(430, 640))   # topo da cabeça (cabelo preto sobre fundo preto)

# 2. Frase
slide_frase("02_controle.jpg", "ronaldo2", 0.78, 0.52, 560, "DEUS TEM UM PLANO DE REDENÇÃO",
            ["O mundo está em", "crise, mas Deus não", "perdeu o controle", "da história."],
            {"CONTROLE"}, "Presb. Ronaldo")

# 3. Foto orando + "ESPIRITUAL" atrás
slide_foto("03_espiritual.jpg", "orando", 0.80, 0.52, 190, "O MAIOR PROBLEMA DA HUMANIDADE HOJE É",
           ["ESPIRITUAL."], 345, None, None, ["PRESB.", "RONALDO"], ["CULTO DE CEIA", "IGREJA LIVRES"],
           y_rot=265, tam_rot=32)

# 4. Frase
slide_frase("04_sinais.jpg", "orando", 0.80, 0.52, 260, "MATEUS 24",
            ["Não basta", "conhecermos os sinais.", "Precisamos conhecer", "o Senhor dos sinais."],
            {"SENHOR", "SINAIS"}, "Presb. Ronaldo")

# 5. Frase
slide_frase("05_governo.jpg", "ronaldo3", 0.80, 0.36, 420, "APOCALIPSE 21:1-5",
            ["A história não", "termina em caos,", "mas no governo", "de Deus."],
            {"GOVERNO", "DEUS"}, "Presb. Ronaldo")

# 6. Ceia: título atrás do Presb. Daniel
slide_foto("06_ceia.jpg", "daniel", 1.12, 0.60, 330, "JESUS ME", ["SUBSTITUIU."], 160,
           "presb. daniel", (90, 980), ["CEIA DO", "SENHOR"], ["1 CORÍNTIOS 11", "IGREJA LIVRES"])

# 7. Encerramento
fundo, nitida, _ = camadas_foto("daniel", 1.12, 0.60, 330, desfoque_fundo=40)
img = Image.alpha_composite(fundo, Image.eval(nitida, lambda v: v).filter(ImageFilter.GaussianBlur(18)))
esc = Image.new("RGBA", (W, H), (0, 0, 0, 150))
img = Image.alpha_composite(img, esc)
logo(img, tam=260, y=250, opac=1.0)
d = ImageDraw.Draw(img)
f = bodoni(104)
for i, (ln, cor) in enumerate([("Salve e compartilhe", CREME), ("com alguém que", CREME),
                                ("precisa ouvir isso.", CORAL)]):
    w = largura(d, ln, f)
    d.text(((W - w) / 2, 640 + i * 108), ln, font=f, fill=cor)
texto_espacado(d, (W / 2, 1040), "@igrejalivres_em_cristo", fonte(36, "SemiBold"), CREME, ancora="c")
texto_espacado(d, (W / 2, 1230), "IGREJA LIVRES  ·  JOÃO 8:36", fonte(26, "Bold"), (190, 180, 170), esp=6, ancora="c")
salvar(img, "07_final.jpg")
