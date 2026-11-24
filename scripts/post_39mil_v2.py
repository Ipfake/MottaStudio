# Propósito: post "39 MIL INSCRITOS NO YOUTUBE" v2 — SEM PESSOAS (o mosaico de fotos da v1 foi reprovado).
# Só tipografia e grafismo de celebração: fundo azul vivo da identidade, confetes, "39" gigante + "MIL",
# botão "INSCRITOS ✓" (lembra o botão de inscrição, sem usar logotipo do YouTube), barra de progresso de vídeo
# completa até "39 MIL", "Obrigado!" em itálico, logo + canal no rodapé. Tudo centralizado (regra de harmonia).
# Saídas: feed 1080x1350 e stories 1080x1920.
# Uso (da raiz): py -3.12 scripts/post_39mil_v2.py . <pasta_saida>
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
F = os.path.join(RAIZ, "fontes")
OFF, AZUL_ESC, AZUL_CLARO, VERM, BRANCO = (246, 243, 237), (11, 31, 58), (170, 200, 245), (230, 30, 40), (255, 255, 255)
URL = "youtube.com/c/ministeriolivresemcristo"


def archivo(t, w=900, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), t); f.set_variation_by_axes([w, wd]); return f


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def fundo(W, H):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c1, c2 = np.array([48, 108, 214], np.float32), np.array([22, 62, 140], np.float32)
    t = np.clip(yy / H * 0.7 + xx / W * 0.3, 0, 1)[..., None]
    a = c1 * (1 - t) + c2 * t
    brilho = np.exp(-(((xx - W / 2) / (W * 0.55)) ** 2 + ((yy - H * 0.42) / (H * 0.38)) ** 2))[..., None]
    a += brilho * np.array([40, 50, 60], np.float32)
    a += np.random.default_rng(9).normal(0, 4, (H, W, 1))
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    # anéis finos concêntricos atrás do número
    an = Image.new("RGBA", (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(an)
    cx, cy = W / 2, H * 0.40
    for r in range(int(W * 0.30), int(W * 0.95), int(W * 0.09)):
        da.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, 22), width=3)
    img.alpha_composite(an)
    return img


def confetes(img, zonas, n, seed):
    """Confetes só nas zonas livres (lista de retângulos), nunca sobre o texto."""
    rng = np.random.default_rng(seed); d = ImageDraw.Draw(img)
    cores = [VERM, BRANCO, AZUL_CLARO, (255, 214, 64)]
    for _ in range(n):
        x0, y0, x1, y1 = zonas[rng.integers(len(zonas))]
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        cor = cores[rng.integers(len(cores))]
        if rng.random() < 0.5:
            w, h, ang = rng.uniform(10, 22), rng.uniform(4, 8), rng.uniform(0, math.pi)
            pts = [(x + dx * math.cos(ang) - dy * math.sin(ang), y + dx * math.sin(ang) + dy * math.cos(ang))
                   for dx, dy in ((-w, -h), (w, -h), (w, h), (-w, h))]
            d.polygon(pts, fill=cor)
        else:
            r = rng.uniform(4, 8); d.ellipse([x - r, y - r, x + r, y + r], fill=cor)


def centro(d, W, y, txt, f, cor, esp=0):
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    x = W / 2 - tot / 2
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp
    return tot


def post(W, H, nome, esc):
    img = fundo(W, H); d = ImageDraw.Draw(img)
    s = esc
    # medir o bloco para centralizar na altura
    f39 = archivo(int(620 * s)); b39 = d.textbbox((0, 0), "39", font=f39); h39 = b39[3] - b39[1]; w39 = b39[2] - b39[0]
    fmil = archivo(int(250 * s)); bm = d.textbbox((0, 0), "MIL", font=fmil); hm = bm[3] - bm[1]; wm = bm[2] - bm[0]
    if w39 + int(24 * s) + wm > W - 140:                   # nunca encostar nas bordas (harmonia)
        k = (W - 140) / (w39 + int(24 * s) + wm)
        f39 = archivo(int(620 * s * k)); b39 = d.textbbox((0, 0), "39", font=f39); h39 = b39[3] - b39[1]; w39 = b39[2] - b39[0]
        fmil = archivo(int(250 * s * k)); bm = d.textbbox((0, 0), "MIL", font=fmil); hm = bm[3] - bm[1]; wm = bm[2] - bm[0]
    ftopo = outfit(int(26 * s), 700)
    h_topo, g1 = int(26 * s), int(44 * s)
    h_btn, g2 = int(84 * s), int(46 * s)
    h_bar, g3 = int(70 * s), int(40 * s)
    fob = fr(int(110 * s), 600); h_ob = int(110 * s * 1.05)
    total = h_topo + g1 + h39 + g2 + h_btn + g3 + h_bar + g3 + h_ob
    y = int((H - 150) / 2 - total / 2) + 10
    # rótulo
    centro(d, W, y, "NOSSO CANAL NO YOUTUBE", ftopo, BRANCO, esp=6); y += h_topo + g1
    # 39 + MIL (MIL ao lado, alinhado pela base)
    gap = int(24 * s); larg = w39 + gap + wm
    x0 = W / 2 - larg / 2
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    ds.text((x0 - b39[0] + 10, y - b39[1] + 16), "39", font=f39, fill=(5, 15, 40, 120))
    ds.text((x0 + w39 + gap - bm[0] + 8, y + h39 - hm - bm[1] + 12), "MIL", font=fmil, fill=(5, 15, 40, 120))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(img)
    d.text((x0 - b39[0], y - b39[1]), "39", font=f39, fill=OFF)
    d.text((x0 + w39 + gap - bm[0], y + h39 - hm - bm[1]), "MIL", font=fmil, fill=VERM)
    y_num_top, y_num_bot = y, y + h39
    y += h39 + g2
    # botão "INSCRITOS ✓"
    fb = outfit(int(36 * s), 800); txt = "INSCRITOS"
    wt = d.textlength(txt, font=fb); wb = wt + int(150 * s)
    bx0 = W / 2 - wb / 2
    d.rounded_rectangle([bx0, y, bx0 + wb, y + h_btn], h_btn // 2, fill=BRANCO)
    cxk, cyk, rk = bx0 + int(56 * s), y + h_btn / 2, int(20 * s)
    d.ellipse([cxk - rk, cyk - rk, cxk + rk, cyk + rk], fill=VERM)
    d.line([(cxk - rk * 0.45, cyk + rk * 0.02), (cxk - rk * 0.1, cyk + rk * 0.38), (cxk + rk * 0.5, cyk - rk * 0.35)], fill=BRANCO, width=max(3, int(5 * s)), joint="curve")
    d.text((bx0 + int(96 * s), y + h_btn / 2), txt, font=fb, fill=AZUL_ESC, anchor="lm")
    y += h_btn + g3
    # barra de progresso completa
    bw = int(W * 0.66); bx = W / 2 - bw / 2; by = y + int(14 * s)
    d.rounded_rectangle([bx, by, bx + bw, by + int(12 * s)], int(6 * s), fill=(255, 255, 255, 90))
    d.rounded_rectangle([bx, by, bx + bw, by + int(12 * s)], int(6 * s), fill=VERM)
    rr = int(16 * s); d.ellipse([bx + bw - rr, by + int(6 * s) - rr, bx + bw + rr, by + int(6 * s) + rr], fill=BRANCO)
    fl = outfit(int(22 * s), 600)
    d.text((bx, by + int(30 * s)), "0", font=fl, fill=AZUL_CLARO)
    d.text((bx + bw, by + int(30 * s)), "39 MIL", font=fl, fill=BRANCO, anchor="ra")
    y += h_bar + g3
    # Obrigado!
    bo = d.textbbox((0, 0), "Obrigado!", font=fob)
    d.text((W / 2 - (bo[2] - bo[0]) / 2 - bo[0], y - bo[1]), "Obrigado!", font=fob, fill=BRANCO)
    y_fim = y + (bo[3] - bo[1])
    # rodapé
    lg = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA").resize((72, 72), Image.LANCZOS)
    yb = H - 160
    img.alpha_composite(lg, (W // 2 - 36, yb))
    d = ImageDraw.Draw(img)
    centro(d, W, yb + 88, URL, outfit(22, 500), AZUL_CLARO)
    # confetes só nas margens livres (acima do bloco, laterais do número, entre o "Obrigado" e o rodapé)
    zonas = [(40, 30, W - 40, max(40, y_num_top - h_topo - g1 - 30)),
             (30, y_num_top, max(40, x0 - 40), y_num_bot), (min(W - 40, x0 + larg + 40), y_num_top, W - 30, y_num_bot),
             (40, y_fim + 40, W - 40, max(y_fim + 50, yb - 30))]
    confetes(img, zonas, 70, 3)
    img.convert("RGB").save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


post(1080, 1350, "39mil_feed_1080x1350.jpg", 1.0)
post(1080, 1920, "39mil_stories_1080x1920.jpg", 1.18)
