# Propósito: capa (banner) do canal do YouTube 2560x1440 a partir da arte do tema do ano
# "O ano da glória de Deus 2026" (capa_youtube_2026/referencia_tema_2026.webp), sem descaracterizar a arte:
# a arte é só ampliada (mesma proporção 16:9) e recebe dois cartões simétricos com a programação AO VIVO,
# dentro da área segura central de 1546x423 (visível em todos os aparelhos).
# Regra de harmonia: cartões com a mesma altura do título, mesma distância do título e das bordas da área segura.
# Uso (da raiz): py -3.12 scripts/capa_youtube_2026.py
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PASTA = os.path.join(RAIZ, "capa_youtube_2026")
F = os.path.join(RAIZ, "fontes")
W, H = 2560, 1440
SW, SH = 1546, 423
SX, SY = (W - SW) // 2, (H - SH) // 2
OURO, BRANCO, VERM = (243, 201, 128), (255, 255, 255), (229, 38, 47)
BOD_C = "C:/Windows/Fonts/BOD_CR.TTF"      # Bodoni MT Condensed (combina com o título de alto contraste)

PROG = [("DOMINGO", "18h"), ("QUINTA-FEIRA", "19h30")]


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def bod(t):
    return ImageFont.truetype(BOD_C, t)


def larg(d, txt, f, esp=0):
    return sum(d.textlength(c, font=f) for c in txt) + esp * (len(txt) - 1)


def texto_c(d, cx, y, txt, f, cor, esp=0):
    """Texto centralizado em cx, topo da caixa da tinta em y (usa bbox real)."""
    x = cx - larg(d, txt, f, esp) / 2
    b = d.textbbox((0, 0), txt, font=f)
    for c in txt:
        d.text((x, y - b[1]), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp
    return b[3] - b[1]


def main():
    arte = Image.open(os.path.join(PASTA, "referencia_tema_2026.webp")).convert("RGB")
    img = arte.resize((W, H), Image.LANCZOS)
    img = img.filter(ImageFilter.UnsharpMask(radius=2.2, percent=45, threshold=2))
    # granulação leve para unificar a ampliação
    a = np.asarray(img).astype(np.float32)
    a += np.random.default_rng(3).normal(0, 3.2, (H, W, 1))
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

    # medir o título (letras brancas sobre o céu escuro no centro)
    g = np.asarray(arte.resize((W, H)).convert("RGB")).astype(int)
    reg = g[470:960, 860:1700]
    msk = (reg.min(2) > 215) & (reg.max(2) - reg.min(2) < 40)
    ys, xs = np.where(msk)
    t_top, t_bot = int(np.percentile(ys, 0.3)) + 470, int(np.percentile(ys, 99.7)) + 470
    t_l, t_r = int(np.percentile(xs, 0.3)) + 860, int(np.percentile(xs, 99.7)) + 860
    print("título:", t_l, t_top, t_r, t_bot)

    # cartões: mesma altura do título (com folga), simétricos em relação ao centro da tela
    folga_v = 18
    c_top, c_bot = max(SY + 14, t_top - folga_v), min(SY + SH - 14, t_bot + folga_v)
    gap_t = 36                                      # distância cartão–título = distância cartão–borda (harmonia)
    meia = max(W / 2 - t_l, t_r - W / 2)            # meia largura do título (lado mais largo, para simetria)
    c_in = W / 2 - meia - gap_t                     # borda interna do cartão esquerdo
    c_out = SX + gap_t                              # borda externa (dentro da área segura)
    cw = c_in - c_out
    print("cartão largura", cw, "altura", c_bot - c_top)
    caixas = [(c_out, c_top, c_out + cw, c_bot), (W - c_out - cw, c_top, W - c_out, c_bot)]

    # vidro escuro: desfoca o que está atrás e escurece
    for x0, y0, x1, y1 in caixas:
        x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).rounded_rectangle([x0, y0, x1, y1], 34, fill=255)
        borr = img.filter(ImageFilter.GaussianBlur(26))
        escuro = Image.alpha_composite(borr, Image.new("RGBA", (W, H), (10, 14, 26, 150)))
        sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sombra).rounded_rectangle([x0, y0 + 14, x1, y1 + 14], 34, fill=(0, 0, 0, 110))
        img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(24)))
        img.paste(escuro, (0, 0), m)
        ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1, y1], 34, outline=OURO + (150,), width=3)

    d = ImageDraw.Draw(img)
    # tamanhos: o dia mais comprido define o tamanho dos dois (consistência)
    pad = 34
    util = cw - 2 * pad
    t_dia = 96
    while larg(d, "QUINTA-FEIRA", bod(t_dia), 3) > util:
        t_dia -= 2
    f_dia, f_hora = bod(t_dia), bod(int(t_dia * 2.0))
    f_pill, f_lab = outfit(34, 800), outfit(32, 600)
    # alturas reais para centralizar o conteúdo na altura do cartão
    h_pill = 62
    h_dia = d.textbbox((0, 0), "DOMINGO", font=f_dia)[3] - d.textbbox((0, 0), "DOMINGO", font=f_dia)[1]
    h_lab = d.textbbox((0, 0), "A PARTIR DAS", font=f_lab)[3] - d.textbbox((0, 0), "A PARTIR DAS", font=f_lab)[1]
    h_hora = d.textbbox((0, 0), "19h30", font=f_hora)[3] - d.textbbox((0, 0), "19h30", font=f_hora)[1]
    g1, g2, g3, g4 = 24, 18, 18, 18
    total = h_pill + g1 + h_dia + g2 + 3 + g3 + h_lab + g4 + h_hora
    for (x0, y0, x1, y1), (dia, hora) in zip(caixas, PROG):
        cx = (x0 + x1) / 2
        y = (y0 + y1) / 2 - total / 2
        # selo AO VIVO
        tp = "AO VIVO"; wt = larg(d, tp, f_pill, 3); pw = wt + 92
        d.rounded_rectangle([cx - pw / 2, y, cx + pw / 2, y + h_pill], h_pill // 2, fill=VERM)
        r = 9; px = cx - pw / 2 + 34; py = y + h_pill / 2
        d.ellipse([px - r, py - r, px + r, py + r], fill=BRANCO)
        bt = d.textbbox((0, 0), tp, font=f_pill)
        xx = cx - pw / 2 + 58
        for ch in tp:
            d.text((xx, py - (bt[1] + bt[3]) / 2), ch, font=f_pill, fill=BRANCO); xx += d.textlength(ch, font=f_pill) + 3
        y += h_pill + g1
        texto_c(d, cx, y, dia, f_dia, BRANCO, 3); y += h_dia + g2
        d.line([(cx - 46, y), (cx + 46, y)], fill=OURO, width=3); y += 3 + g3
        texto_c(d, cx, y, "A PARTIR DAS", f_lab, OURO, 4); y += h_lab + g4
        texto_c(d, cx, y, hora, f_hora, BRANCO, 2)

    out = img.convert("RGB")
    out.save(os.path.join(PASTA, "capa_youtube_2560x1440.jpg"), quality=93)
    print("ok", os.path.getsize(os.path.join(PASTA, "capa_youtube_2560x1440.jpg")) // 1024, "KB")

    # prévia de conferência: áreas por aparelho + recorte do celular
    pv = out.copy(); dp = ImageDraw.Draw(pv)
    dp.rectangle([SX, SY, SX + SW, SY + SH], outline=(0, 255, 0), width=4)
    dp.rectangle([(W - 1855) // 2, SY, (W + 1855) // 2, SY + SH], outline=(255, 255, 0), width=3)
    dp.rectangle([0, (H - 423) // 2 - 0, W, (H + 423) // 2], outline=(0, 200, 255), width=3)
    pv.resize((1280, 720)).save(os.path.join(PASTA, "conferencia_areas.png"))
    out.crop((SX, SY, SX + SW, SY + SH)).resize((780, 213), Image.LANCZOS).save(os.path.join(PASTA, "conferencia_celular.png"))


main()
