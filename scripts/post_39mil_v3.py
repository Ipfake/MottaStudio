# Propósito: post "39 MIL INSCRITOS NO YOUTUBE" v3 — com FOTO DE FUNDO pedida pelo Matheus: tomada do fundo da
# igreja para a frente, congregação de costas e o Pr. Saulo pregando no púlpito (álbum "Livres em Cristo 01 de junho").
# O pregador fica visível no alto; embaixo a foto mergulha num degradê azul da identidade (sobre as costas da
# congregação) e ali entra o bloco centralizado: "39 MIL", botão "INSCRITOS ✓", "Obrigado!", logo e canal.
# Saídas: feed 1080x1350 e stories 1080x1920.
# Uso (da raiz): py -3.12 scripts/post_39mil_v3.py . <pasta_saida>
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
F = os.path.join(RAIZ, "fontes")
FOTO = os.path.join(RAIZ, "membros da livres", "facebook-umaigrejabiblica-11_11_2026-G5xAbWxJ",
                    "this_profile's_activity_across_facebook", "posts", "media",
                    "LIVREMEMCRISTO01DEJUNHOPrSauloOliveira_1015912864020135", "1015912234020198.jpg")
OFF, AZUL_ESC, AZUL, AZUL_CLARO, VERM, BRANCO = (246, 243, 237), (9, 26, 56), (30, 77, 140), (175, 203, 245), (230, 30, 40), (255, 255, 255)
URL = "youtube.com/c/ministeriolivresemcristo"
PASTOR_X = 1007 / 2048                       # centro do Pr. Saulo na foto (fração da largura)


def archivo(t, w=900, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), t); f.set_variation_by_axes([w, wd]); return f


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def base(W, H, ini_deg):
    im = Image.open(FOTO).convert("RGB")
    s = H / im.height
    im = im.resize((math.ceil(im.width * s), H), Image.LANCZOS)
    x = int(min(max(im.width * PASTOR_X - W / 2, 0), im.width - W))
    im = im.crop((x, 0, x + W, H))
    a = np.asarray(im).astype(np.float32) / 255
    a = 0.03 + a * 0.97; a[..., 0] *= 1.03                                      # leve calor
    a = a * 0.82 + np.array(AZUL, np.float32) / 255 * 0.18                      # véu azul da identidade
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    t = np.clip((yy - ini_deg) / (H - ini_deg) * 1.25, 0, 1) ** 0.85             # mergulho no azul embaixo
    a = a * (1 - t * 0.92) + np.array(AZUL_ESC, np.float32) / 255 * t * 0.92
    topo = np.clip(1 - yy / (H * 0.12), 0, 1) * 0.45                             # escurece o teto (rótulo)
    a = a * (1 - topo) + np.array(AZUL_ESC, np.float32) / 255 * topo
    a += np.random.default_rng(8).normal(0, 0.012, a.shape[:2] + (1,))
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


def centro(d, W, y, txt, f, cor, esp=0):
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    x = W / 2 - tot / 2
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp


def post(W, H, nome, s, ini_deg, y_rot, base_bloco):
    img = base(W, H, ini_deg); d = ImageDraw.Draw(img)
    centro(d, W, y_rot, "NOSSO CANAL NO YOUTUBE", outfit(int(24 * s), 700), BRANCO, esp=6)
    # bloco de baixo, medido para terminar em base_bloco
    f39 = archivo(int(400 * s)); b39 = d.textbbox((0, 0), "39", font=f39); w39, h39 = b39[2] - b39[0], b39[3] - b39[1]
    fmil = archivo(int(170 * s)); bm = d.textbbox((0, 0), "MIL", font=fmil); wm, hm = bm[2] - bm[0], bm[3] - bm[1]
    gap = int(20 * s); larg = w39 + gap + wm
    if larg > W - 140:                                       # nunca encostar nas bordas
        k = (W - 140) / larg
        f39, fmil = archivo(int(400 * s * k)), archivo(int(170 * s * k))
        b39 = d.textbbox((0, 0), "39", font=f39); w39, h39 = b39[2] - b39[0], b39[3] - b39[1]
        bm = d.textbbox((0, 0), "MIL", font=fmil); wm, hm = bm[2] - bm[0], bm[3] - bm[1]
        larg = w39 + gap + wm
    h_btn = int(78 * s); fob = fr(int(92 * s), 600); bo = d.textbbox((0, 0), "Obrigado!", font=fob); h_ob = bo[3] - bo[1]
    g1, g2, g3 = int(34 * s), int(34 * s), int(48 * s)
    lg_t = int(58 * s); h_url = int(22 * s)
    total = h39 + g1 + h_btn + g2 + h_ob + g3 + lg_t + 12 + h_url
    y = base_bloco - total
    x0 = W / 2 - larg / 2
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    ds.text((x0 - b39[0] + 8, y - b39[1] + 12), "39", font=f39, fill=(0, 8, 25, 150))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(img)
    d.text((x0 - b39[0], y - b39[1]), "39", font=f39, fill=OFF)
    d.text((x0 + w39 + gap - bm[0], y + h39 - hm - bm[1]), "MIL", font=fmil, fill=VERM)
    y += h39 + g1
    # botão INSCRITOS ✓
    fb = outfit(int(34 * s), 800); wt = d.textlength("INSCRITOS", font=fb); wb = wt + int(140 * s); bx0 = W / 2 - wb / 2
    d.rounded_rectangle([bx0, y, bx0 + wb, y + h_btn], h_btn // 2, fill=BRANCO)
    cxk, cyk, rk = bx0 + int(52 * s), y + h_btn / 2, int(19 * s)
    d.ellipse([cxk - rk, cyk - rk, cxk + rk, cyk + rk], fill=VERM)
    d.line([(cxk - rk * 0.45, cyk), (cxk - rk * 0.1, cyk + rk * 0.38), (cxk + rk * 0.5, cyk - rk * 0.35)], fill=BRANCO, width=max(3, int(5 * s)), joint="curve")
    d.text((bx0 + int(90 * s), y + h_btn / 2), "INSCRITOS", font=fb, fill=AZUL_ESC, anchor="lm")
    y += h_btn + g2
    d.text((W / 2 - (bo[2] - bo[0]) / 2 - bo[0], y - bo[1]), "Obrigado!", font=fob, fill=BRANCO)
    y += h_ob + g3
    lg = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA").resize((lg_t, lg_t), Image.LANCZOS)
    img.alpha_composite(lg, (W // 2 - lg_t // 2, y)); d = ImageDraw.Draw(img)
    centro(d, W, y + lg_t + 12, URL, outfit(h_url, 500), AZUL_CLARO)
    img.convert("RGB").save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


post(1080, 1350, "39mil_foto_feed_1080x1350.jpg", 0.86, 600, 60, 1305)
post(1080, 1920, "39mil_foto_stories_1080x1920.jpg", 1.05, 860, 240, 1610)
