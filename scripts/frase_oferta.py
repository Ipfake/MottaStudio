# Propósito: arte com a frase para ministrar a oferta (12/11/2026), no estilo da noite ("A urgência de uma
# reforma"): fundo escuro e quente (mãos levantadas em adoração, bem desfocadas), frase em serifada creme
# com destaque, bloco CENTRALIZADO (regra de harmonia), rótulo "MOMENTO DA OFERTA", logo embaixo.
# Saídas: 1920x1080 (telão) e 1080x1350 (feed). Texto exatamente como enviado pelo Matheus.
# Uso (da raiz): py -3.12 scripts/frase_oferta.py . <pasta_saida>
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
F = os.path.join(RAIZ, "fontes")
CREME, CREME_ESC, VERM = (239, 231, 218), (196, 186, 170), (219, 0, 0)
FRASE = "Não permita que a frequência com que Deus cuida de você faça com que você deixe de reconhecer o cuidado dEle."
DESTAQUE = {"frequência", "cuidado", "dEle."}
ROTULO = "MOMENTO DA OFERTA"
FUNDO = os.path.join(RAIZ, "membros da livres", "facebook-umaigrejabiblica-11_11_2026-G5xAbWxJ",
                     "this_profile's_activity_across_facebook", "posts", "media", "Fotos_495368702741223", "1421939020084182.jpg")


def fr(t, w=420):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 30, 1]); return f


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fundo(W, H):
    im = Image.open(FUNDO).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    im = im.filter(ImageFilter.GaussianBlur(22))
    a = np.asarray(im).astype(np.float32) / 255
    a = a * 0.42; a[..., 0] *= 1.08; a[..., 2] *= 0.9                         # escuro e quente
    yy, xx = np.mgrid[0:H, 0:W]
    dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - 0.55 * np.clip(dd - 0.35, 0, 1) ** 1.3)[..., None]             # vinheta forte: centro respira
    a += np.random.default_rng(3).normal(0, 0.012, a.shape[:2] + (1,))
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


def quebra(d, palavras, f, larg):
    linhas, cur = [], []
    for p in palavras:
        t = " ".join(cur + [p])
        if d.textlength(t, font=f) <= larg or not cur: cur.append(p)
        else: linhas.append(cur); cur = [p]
    if cur: linhas.append(cur)
    return linhas


def arte(W, H, nome, tam, larg, tam_rot, tam_logo):
    img = fundo(W, H); d = ImageDraw.Draw(img)
    f, fd = fr(tam, 420), fr(tam, 650)
    linhas = quebra(d, FRASE.split(), f, larg)
    alt_l = int(tam * 1.24)
    aspas_h = int(tam * 1.1)
    gap_rot, gap_aspas = int(tam_rot * 1.6), int(tam * 0.25)
    total = tam_rot + gap_rot + aspas_h + gap_aspas + alt_l * len(linhas) + int(tam * 0.9) + 10
    y = (H - total) // 2 - int(H * 0.02)
    # rótulo com traços vermelhos dos dois lados (centralizado)
    fr_rot = outfit(tam_rot, 700)
    esp = 6; wrot = sum(d.textlength(c, font=fr_rot) for c in ROTULO) + esp * (len(ROTULO) - 1)
    x = W / 2 - wrot / 2
    for c in ROTULO:
        d.text((x, y), c, font=fr_rot, fill=CREME_ESC); x += d.textlength(c, font=fr_rot) + esp
    yl = y + tam_rot // 2 + 2
    d.line([(W / 2 - wrot / 2 - 70, yl), (W / 2 - wrot / 2 - 24, yl)], fill=VERM, width=4)
    d.line([(W / 2 + wrot / 2 + 24, yl), (W / 2 + wrot / 2 + 70, yl)], fill=VERM, width=4)
    y += tam_rot + gap_rot
    fa = fr(int(tam * 2.0), 600); ba = d.textbbox((0, 0), "“", font=fa)
    d.text((W / 2 - (ba[0] + ba[2]) / 2, y + (aspas_h - (ba[3] - ba[1])) / 2 - ba[1]), "“", font=fa, fill=VERM)   # aspas centradas na própria faixa
    y += aspas_h + gap_aspas
    for ln in linhas:
        partes = [(p, fd if p in DESTAQUE else f, CREME if p in DESTAQUE else CREME_ESC) for p in ln]
        w = sum(d.textlength(p + " ", font=fo) for p, fo, _ in partes) - d.textlength(" ", font=f)
        x = W / 2 - w / 2
        for p, fo, cor in partes:
            d.text((x, y), p, font=fo, fill=cor); x += d.textlength(p + " ", font=fo)
        y += alt_l
    y += int(tam * 0.5)
    d.line([(W / 2 - 40, y), (W / 2 + 40, y)], fill=CREME_ESC, width=2)
    lg = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA").resize((tam_logo, tam_logo), Image.LANCZOS)
    a = np.asarray(lg).copy(); a[..., 3] = (a[..., 3] * 0.85).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a), ((W - tam_logo) // 2, H - tam_logo - int(H * 0.05)))
    img.convert("RGB").save(os.path.join(SAIDA, nome), quality=95)
    print(nome, len(linhas), "linhas")


arte(1920, 1080, "frase_oferta_1920x1080.jpg", 90, 1440, 32, 84)
arte(1080, 1350, "frase_oferta_1080x1350.jpg", 70, 900, 26, 80)
