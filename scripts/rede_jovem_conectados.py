# Propósito: refazer a marca/foto de perfil da Rede Jovem "Conectados" (IBMLC) em 3 direções, nas cores da
# identidade da Livres (azul-marinho, azul vivo, vermelho, off-white), legível no tamanho de perfil (~110 px).
# Mantém o nome "Conectados" e a ideia do "T" como cruz (da arte antiga), com execução limpa.
# A: símbolo (anel "C" aberto + cruz) + palavra; B: palavra empilhada CONEC/TADOS com o T-cruz;
# C: selo com texto circular + monograma. Saídas 1080x1080 + prévia circular e em tamanho de perfil.
# Uso (da raiz): py -3.12 scripts/rede_jovem_conectados.py
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = os.path.join(RAIZ, "fontes")
OUT = os.path.join(RAIZ, "rede_jovem_conectados")
os.makedirs(OUT, exist_ok=True)
S = 2                                   # superamostragem (bordas suaves)
N = 1080 * S
MAR, AZUL, VERM, OFF = (11, 31, 58), (40, 96, 200), (230, 38, 46), (246, 243, 237)


def archivo(t, w=900, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), int(t)); f.set_variation_by_axes([w, wd]); return f


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), int(t)); f.set_variation_by_axes([w]); return f


def fundo(c1, c2, luz=(0.5, 0.38)):
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    r = np.sqrt((xx - luz[0]) ** 2 + (yy - luz[1]) ** 2)
    t = np.clip(r / 0.75, 0, 1)[..., None]
    a = np.array(c1, np.float32) * (1 - t) + np.array(c2, np.float32) * t
    a += np.random.default_rng(5).normal(0, 3.5, (N, N, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def texto_c(d, cx, y, txt, f, cor, esp=0):
    tot = sum(d.textlength(c, font=f) for c in txt) + esp * (len(txt) - 1)
    b = d.textbbox((0, 0), txt, font=f)
    x = cx - tot / 2
    for c in txt:
        d.text((x, y - b[1]), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp
    return tot, b[3] - b[1]


def cruz(d, cx, top, h, larg, cor, braco=0.62, altura_braco=0.30):
    d.rectangle([cx - larg / 2, top, cx + larg / 2, top + h], fill=cor)
    by = top + h * altura_braco
    bw = h * braco
    d.rectangle([cx - bw / 2, by - larg / 2, cx + bw / 2, by + larg / 2], fill=cor)


def salva(img, nome):
    final = img.convert("RGB").resize((1080, 1080), Image.LANCZOS)
    final.save(os.path.join(OUT, f"{nome}.png"))
    return final


# ---------------- A: símbolo (anel C + cruz) + palavra
def opcao_a():
    img = fundo((24, 56, 112), MAR); d = ImageDraw.Draw(img)
    cx, cy, r, esp = N / 2, N * 0.40, N * 0.205, N * 0.058
    d.arc([cx - r, cy - r, cx + r, cy + r], 40, 320, fill=OFF, width=int(esp))
    # pontas arredondadas do anel
    for ang in (40, 320):
        a = math.radians(ang); px, py = cx + (r - esp / 2) * math.cos(a), cy + (r - esp / 2) * math.sin(a)
        d.ellipse([px - esp / 2, py - esp / 2, px + esp / 2, py + esp / 2], fill=OFF)
    # ponto de "conexão" na abertura do C
    pr = esp * 0.62
    d.ellipse([cx + r - esp / 2 - pr, cy - pr, cx + r - esp / 2 + pr, cy + pr], fill=VERM)
    cruz(d, cx, cy - r * 0.62, r * 1.24, esp * 0.82, VERM, braco=0.64)
    _, h = texto_c(d, cx, N * 0.665, "CONECTADOS", archivo(N * 0.135, 900, 62), OFF, esp=N * 0.004)
    texto_c(d, cx, N * 0.665 + h + N * 0.035, "REDE JOVEM · LIVRES", outfit(N * 0.036, 700), (170, 200, 245), esp=N * 0.009)
    return salva(img, "opcao_A_simbolo")


# ---------------- B: palavra empilhada com o T-cruz
def opcao_b():
    img = fundo((230, 52, 58), (150, 18, 30), luz=(0.45, 0.3)); d = ImageDraw.Draw(img)
    cx = N / 2
    f = archivo(N * 0.275, 900, 62)
    gap = N * 0.012
    # medir linhas
    b1 = d.textbbox((0, 0), "CONEC", font=f)
    h_lin = b1[3] - b1[1]
    ftop = outfit(N * 0.042, 800)
    h_top = N * 0.042
    total = h_top + N * 0.045 + h_lin * 2 + gap
    y = N / 2 - total / 2
    texto_c(d, cx, y, "REDE JOVEM", ftop, OFF, esp=N * 0.012)
    y += h_top + N * 0.045
    texto_c(d, cx, y, "CONEC", f, OFF, esp=N * 0.004)
    y2 = y + h_lin + gap
    # TADOS: o T vira cruz com a mesma espessura e altura das letras
    resto = "ADOS"
    e = N * 0.004
    w_resto = sum(d.textlength(c, font=f) for c in resto) + e * 3
    larg_t = d.textlength("T", font=f)
    bi = d.textbbox((0, 0), "I", font=f); haste = (bi[2] - bi[0]) * 0.86          # espessura da haste da fonte
    tot = larg_t + e + w_resto
    x0 = cx - tot / 2
    ct = x0 + larg_t / 2
    d.rectangle([ct - haste / 2, y2, ct + haste / 2, y2 + h_lin], fill=MAR)
    yb = y2 + h_lin * 0.22
    d.rectangle([ct - larg_t * 0.56, yb, ct + larg_t * 0.56, yb + haste * 0.62], fill=MAR)
    x = x0 + larg_t + e
    bb = d.textbbox((0, 0), resto, font=f)
    for c in resto:
        d.text((x, y2 - bb[1]), c, font=f, fill=OFF); x += d.textlength(c, font=f) + e
    return salva(img, "opcao_B_palavra")


# ---------------- C: selo com texto circular + monograma
def opcao_c():
    img = fundo((246, 243, 237), (226, 220, 210), luz=(0.5, 0.45)); d = ImageDraw.Draw(img)
    cx = cy = N / 2
    d.ellipse([cx - N * 0.455, cy - N * 0.455, cx + N * 0.455, cy + N * 0.455], fill=MAR)
    d.ellipse([cx - N * 0.33, cy - N * 0.33, cx + N * 0.33, cy + N * 0.33], outline=OFF, width=int(N * 0.004))
    # texto circular
    txt = "REDE JOVEM  •  IGREJA LIVRES EM CRISTO  •  "
    f = outfit(N * 0.040, 700)
    rr = N * 0.39
    circ = 2 * math.pi * rr
    larg_tot = sum(d.textlength(c, font=f) for c in txt)
    esp = (circ - larg_tot) / len(txt)
    w_rj = sum(d.textlength(c, font=f) for c in "REDE JOVEM") + esp * 9
    ang = -math.pi / 2 - (w_rj / 2) / rr          # "REDE JOVEM" centralizado no topo
    for c in txt:
        w = d.textlength(c, font=f)
        meio = ang + (w / 2) / rr
        tile = Image.new("RGBA", (int(N * 0.08), int(N * 0.08)), (0, 0, 0, 0))
        dt = ImageDraw.Draw(tile)
        dt.text((tile.width / 2, tile.height / 2), c, font=f, fill=OFF, anchor="mm")
        tile = tile.rotate(-math.degrees(meio) - 90, resample=Image.BICUBIC)
        px, py = cx + rr * math.cos(meio), cy + rr * math.sin(meio)
        img.alpha_composite(tile, (int(px - tile.width / 2), int(py - tile.height / 2)))
        ang += (w + esp) / rr
    d = ImageDraw.Draw(img)
    # centro: cruz vermelha + CONECTADOS
    cruz(d, cx, cy - N * 0.24, N * 0.22, N * 0.045, VERM, braco=0.62)
    fw = archivo(N * 0.105, 900, 62)
    texto_c(d, cx, cy + N * 0.035, "CONECTADOS", fw, OFF, esp=N * 0.003)
    texto_c(d, cx, cy + N * 0.165, "JOÃO 8.36", outfit(N * 0.032, 600), (170, 200, 245), esp=N * 0.012)
    return salva(img, "opcao_C_selo")


opcoes = [opcao_a(), opcao_b(), opcao_c()]

# prévias: recorte circular grande + tamanho real de perfil (110 px) lado a lado
prev = Image.new("RGB", (3 * 420 + 4 * 40, 420 + 40 + 150), (238, 236, 232))
dp = ImageDraw.Draw(prev)
for i, im in enumerate(opcoes):
    m = Image.new("L", (420, 420), 0); ImageDraw.Draw(m).ellipse([0, 0, 419, 419], fill=255)
    prev.paste(im.resize((420, 420), Image.LANCZOS), (40 + i * 460, 20), m)
    m2 = Image.new("L", (110, 110), 0); ImageDraw.Draw(m2).ellipse([0, 0, 109, 109], fill=255)
    prev.paste(im.resize((110, 110), Image.LANCZOS), (40 + i * 460 + 155, 470), m2)
    dp.text((40 + i * 460 + 210, 590), "ABC"[i], fill=(60, 60, 60), anchor="mm", font=outfit(26, 700))
prev.save(os.path.join(OUT, "comparacao_opcoes.png"))
print("ok")
