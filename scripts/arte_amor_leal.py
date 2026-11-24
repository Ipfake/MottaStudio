# Python (Pillow + numpy): artes "O AMOR LEAL DE DEUS" (Presb. Daniel Alves, Culto Imersão de 19/11/2026).
# Linguagem do Culto Imersão (sistema_visual_livres.md): imersiva, azul cinematográfico, uma família só (Outfit).
# Composição nova: título em 3 níveis com "LEAL" gigante em contorno branco que se preenche de baixo para cima,
# referência "JEREMIAS 31.3 · NVI" com traço vermelho (detalhe), tag com o nome, dia/hora e logo; foto nova
# (WhatsApp 19/11) com bordas e pessoas do fundo escurecidas.
# Qualidade: a foto tem 1080x1012; ampliação Lanczos pequena (≤1,15x) + nitidez leve + grão fino.
#   Sem filtro forte de "melhoria" (reprovado em 10/11: "ficou horrível").
# Saídas: stories 1080x1920 e telão 1920x1080.
# Uso (da raiz do projeto): py -3.12 scripts/arte_amor_leal.py . "post inst/amor_leal_daniel"
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
FOTO = os.path.join(RAIZ, "membros da livres", "presbítero", "WhatsApp Image 2026-11-19 at 18.14.31.jpeg")
OUTFIT = os.path.join(RAIZ, "fontes", "Outfit-VF.ttf")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
NAVY, NAVY2 = np.array([11, 31, 58], np.float32), np.array([20, 22, 26], np.float32)
BRANCO, CINZA, VERMELHO = (255, 255, 255), (200, 210, 224), (219, 0, 0)

L1, GIG, L3 = "O AMOR", "LEAL", "DE DEUS"
REF = "JEREMIAS 31.3 · NVI"
TAG = "Presb. Daniel Alves"
QUANDO = "QUINTA · 19H30 · IGREJA LIVRES"

# pontos da foto original (1080x1012), medidos na imagem
ROSTO_X, TOPO_CABECA = 570, 65


def fonte(tam, peso):
    f = ImageFont.truetype(OUTFIT, tam); f.set_variation_by_axes([peso]); return f


def foto_tratada(escala):
    """cor cinematográfica (sombras azuladas, pele natural) + ampliação leve e nitidez discreta"""
    im = Image.open(FOTO).convert("RGB")
    im = im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=3))
    a = np.asarray(im).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.08 + 0.5, 0, 1)
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * 0.84                                   # saturação um pouco menor
    a = a + (NAVY / 255 - a) * 0.30 * (1 - lum) ** 2            # sombras puxadas para o azul
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def suave(n, a=0.0, b=1.0):
    t = np.linspace(a, b, n); return t * t * (3 - 2 * t)


def fundo(W, H):
    yy = np.linspace(0, 1, H)[:, None, None]
    return NAVY * (1 - yy) + NAVY2 * yy * np.ones((1, W, 1))


def compor_foto(W, H, escala, x, y, esq, dir_, base, topo=0):
    """cola a foto sobre o fundo azul com as bordas esfumadas (esq/dir/base/topo em px)"""
    f = foto_tratada(escala); fw, fh = f.size
    m = np.ones((fh, fw), np.float32)
    if esq: m[:, :esq] *= suave(esq)[None, :]
    if dir_: m[:, -dir_:] *= suave(dir_, 1, 0)[None, :]
    if base: m[-base:] *= suave(base, 1, 0)[:, None] ** 1.4
    if topo: m[:topo] *= suave(topo)[:, None]
    tela = np.zeros((H, W, 3), np.float32); alfa = np.zeros((H, W), np.float32)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + fw, W), min(y + fh, H)
    tela[y0:y1, x0:x1] = np.asarray(f, np.float32)[y0 - y:y1 - y, x0 - x:x1 - x]
    alfa[y0:y1, x0:x1] = m[y0 - y:y1 - y, x0 - x:x1 - x]
    out = fundo(W, H) * (1 - alfa[..., None]) + tela * alfa[..., None]
    return out


def escurece_fora(arr, cx, cy, rx, ry, forca=0.55):
    """escurece o que está longe do pregador (pessoas do fundo), em elipse suave"""
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    k = 1 - forca * np.clip(d - 1, 0, 1) ** 1.2
    return arr * k[..., None] + NAVY * (1 - k[..., None]) * 0.6


def espacado(d, cx, y, txt, f, cor, esp):
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    x = cx - tot / 2
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp
    return tot


def altura(f, txt="ÁG"):
    b = f.getbbox(txt); return b[3] - b[1], b[1]


def leal(img, cx, y_topo, larg_alvo, traco):
    """"LEAL" gigante: contorno branco + preenchimento que sobe de baixo (0% no topo, 100% a 55% da altura)"""
    tam = 400
    while fonte(tam, 900).getlength(GIG) > larg_alvo:
        tam -= 4
    f = fonte(tam, 900)
    b = f.getbbox(GIG); w, h = b[2] - b[0], b[3] - b[1]
    x = cx - w / 2 - b[0]; y = y_topo - b[1]
    W, H = img.size
    cheio = Image.new("L", (W, H), 0); ImageDraw.Draw(cheio).text((x, y), GIG, font=f, fill=255)
    grad = np.zeros((H, 1), np.float32)
    ys = np.arange(H)
    t = np.clip((ys - y_topo) / (h * 0.55), 0, 1)
    grad[:, 0] = t * t * (3 - 2 * t)
    a = (np.asarray(cheio, np.float32) * grad).astype(np.uint8)
    camada = Image.new("RGBA", (W, H), BRANCO + (0,)); camada.putalpha(Image.fromarray(a))
    contorno = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(contorno).text((x, y), GIG, font=f, fill=(0, 0, 0, 0), stroke_width=traco, stroke_fill=BRANCO)
    img.alpha_composite(contorno); img.alpha_composite(camada)
    return h


def bloco(img, cx, y, esc):
    """título + informações centralizados em cx a partir de y; esc = escala dos textos. Devolve a altura."""
    d = ImageDraw.Draw(img)
    f1 = fonte(round(64 * esc), 600)
    h1, _ = altura(f1, L1)
    espacado(d, cx, y - f1.getbbox(L1)[1], L1, f1, BRANCO, round(18 * esc))
    y += h1 + round(26 * esc)
    hg = leal(img, cx, y, 900 * esc, max(3, round(5 * esc)))
    y += hg + round(26 * esc)
    espacado(d, cx, y - f1.getbbox(L3)[1], L3, f1, BRANCO, round(18 * esc))
    y += h1 + round(52 * esc)
    fr = fonte(round(30 * esc), 600)
    d.rectangle((cx - round(34 * esc), y, cx + round(34 * esc), y + max(3, round(5 * esc))), fill=VERMELHO)
    y += round(26 * esc)
    espacado(d, cx, y - fr.getbbox(REF)[1], REF, fr, CINZA, round(6 * esc))
    y += altura(fr, REF)[0] + round(48 * esc)
    ft = fonte(round(38 * esc), 600)
    wt = d.textlength(TAG, font=ft); ht = round(38 * esc * 1.75)
    d.rounded_rectangle((cx - wt / 2 - round(26 * esc), y, cx + wt / 2 + round(26 * esc), y + ht), radius=ht // 2,
                        outline=BRANCO, width=max(2, round(2 * esc)))
    d.text((cx, y + ht / 2), TAG, font=ft, fill=BRANCO, anchor="mm")
    y += ht + round(30 * esc)
    fq = fonte(round(30 * esc), 700)
    espacado(d, cx, y - fq.getbbox(QUANDO)[1], QUANDO, fq, BRANCO, round(5 * esc))
    y += altura(fq, QUANDO)[0]
    return y


def logo(img, cx, y, tam):
    lg = Image.open(LOGO).convert("RGBA").resize((tam, tam), Image.LANCZOS)
    img.alpha_composite(lg, (round(cx - tam / 2), round(y)))


def finaliza(arr, nome):
    H, W = arr.shape[:2]
    arr = arr + np.random.default_rng(11).normal(0, 2.2, (H, W))[..., None]      # grão fino
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


def medir_bloco(esc):
    tmp = Image.new("RGBA", (2000, 2400)); return bloco(tmp, 1000, 0, esc)


# ---------- stories 1080x1920 (área segura ~250 px em cima e ~300 px embaixo) ----------
W, H = 1080, 1920
esc_s = 1.148
x = round(540 - ROSTO_X * esc_s) + 20
arr = compor_foto(W, H, esc_s, x, 150, esq=170, dir_=230, base=430, topo=150)
arr = escurece_fora(arr, 560, 640, 430, 720, 0.6)
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
alt = medir_bloco(1.0); y0 = 1590 - alt
fim = bloco(img, 540, y0, 1.0)
logo(img, 540, fim + 34, 74)
finaliza(np.asarray(img.convert("RGB")).astype(np.float32), "amor_leal_stories_1080x1920.jpg")

# ---------- telão 1920x1080 ----------
W, H = 1920, 1080
esc_t = 1.12
x = round(1360 - ROSTO_X * esc_t)
arr = compor_foto(W, H, esc_t, x, -30, esq=380, dir_=170, base=200)
arr = escurece_fora(arr, 1380, 520, 520, 640, 0.6)
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
esc = 0.84
alt = medir_bloco(esc); tam_logo = 66
y0 = (H - (alt + 30 + tam_logo)) / 2
fim = bloco(img, 520, y0, esc)
logo(img, 520, fim + 30, tam_logo)
finaliza(np.asarray(img.convert("RGB")).astype(np.float32), "amor_leal_telao_1920x1080.jpg")
