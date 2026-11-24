# Propósito: adesivo redondo da Rede Jovem "Conectados" v2, a partir do que o Matheus aprovou (versão redonda
# amarela) com 3 mudanças pedidas em 15/11:
#  1) cores da igreja (azul-marinho, azul, vermelho, branco/off-white) — sai o amarelo;
#  2) "ONE" dentro de CONECTADOS em cor diferente do resto da palavra;
#  3) "REDE JOVEM" na MESMA letra de CONECTADOS (Archivo 900 condensada), curvada acompanhando o círculo.
# Reaproveita as funções de scripts/rede_jovem_adesivo.py.
# Uso (da raiz): py -3.12 scripts/rede_jovem_adesivo_v2.py
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rede_jovem_adesivo import (arch, cruz, dilata, estrela, finaliza_adesivo, papel, pinta,  # noqa: E402
                                texto_em_circulo, cola)

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(RAIZ, "rede_jovem_conectados", "adesivo_v2")
os.makedirs(OUT, exist_ok=True)
MAR, AZUL, VERM, BRANCO, OFF = (11, 31, 58), (30, 77, 140), (219, 0, 0), (255, 255, 255), (246, 242, 234)
AMAR = (255, 205, 60)                 # amarelo da versão aprovada (15/11: "faz com a cor amarelo")


def bloco_camadas(linhas, f, destaque):
    """Duas máscaras com o mesmo enquadramento: todas as letras e só as letras de destaque.
    destaque = (linha, ini, fim) em índices de caractere. Letra a letra, com as mesmas posições."""
    tam = f.size
    W, H = int(tam * 8), int(tam * 1.3 * len(linhas) + tam)
    todas, dest = Image.new("L", (W, H), 0), Image.new("L", (W, H), 0)
    dt, dd = ImageDraw.Draw(todas), ImageDraw.Draw(dest)
    y = tam * 0.3
    for li, ln in enumerate(linhas):
        b = dt.textbbox((0, 0), ln, font=f)
        x0 = W / 2 - (b[0] + b[2]) / 2
        for ci, ch in enumerate(ln):
            x = x0 + dt.textlength(ln[:ci], font=f)
            dt.text((x, y - b[1]), ch, font=f, fill=255)
            if li == destaque[0] and destaque[1] <= ci < destaque[2]:
                dd.text((x, y - b[1]), ch, font=f, fill=255)
        y += (b[3] - b[1]) + tam * 0.04
    bb = todas.getbbox()
    return todas.crop(bb), dest.crop(bb)


def curva(alfa, flecha):
    """Curva o texto para baixo no meio (sorriso), como se acompanhasse a base do círculo."""
    a = np.asarray(alfa).astype(np.float32) / 255
    h, w = a.shape
    f = int(flecha)
    out = np.zeros((h + f, w), np.float32)
    u = np.linspace(-1, 1, w)
    desl = (f * (1 - u ** 2)).astype(int)            # meio desce, pontas sobem
    for x in range(w):
        out[desl[x]:desl[x] + h, x] = a[:, x]
    return Image.fromarray((out * 255).astype(np.uint8), "L")


def etiqueta_caixa_alta(txt, larg, cor, contorno):
    f = arch(260, 900, 70)
    tmp = Image.new("L", (int(260 * 8), 400), 0); d = ImageDraw.Draw(tmp)
    x = 20
    for ch in txt:                                   # leve espaçamento entre letras
        d.text((x, 40), ch, font=f, fill=255); x += d.textlength(ch, font=f) + 10
    a = tmp.crop(tmp.getbbox())
    k = larg / a.width
    a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
    a = curva(a, a.width * 0.07)
    pad = int(a.height * 0.35)
    big = Image.new("L", (a.width + pad * 2, a.height + pad * 2), 0); big.paste(a, (pad, pad))
    # contorno branco fechado (sem vão entre as palavras): dilata bastante e depois encolhe
    larga = dilata(big, a.height * 0.32)
    r_er = a.height * 0.19
    borda = larga.filter(ImageFilter.GaussianBlur(r_er * 0.5)).point(lambda v: 255 if v > 247 else 0)
    borda = Image.fromarray(np.maximum(np.asarray(borda), np.asarray(dilata(big, a.height * 0.13))))
    im = Image.new("RGBA", big.size, (0, 0, 0, 0))
    im.alpha_composite(pinta(borda, contorno)); im.alpha_composite(pinta(big, cor))
    return im.crop(im.getbbox())


def adesivo(fundo, letra, cor_one, linha, cor_cruz, cor_tag, borda_tag, brilho, lado=1000):
    arte = Image.new("RGBA", (lado + 300, lado + 300), (0, 0, 0, 0)); d = ImageDraw.Draw(arte)
    o = 150
    d.ellipse([o, o, o + lado, o + lado], fill=fundo + (255,))
    lw = 26
    d.ellipse([o + 30, o + 30, o + lado - 30, o + lado - 30], outline=linha + (255,), width=lw)
    alvo = int(lado * 0.80)
    todas, one = bloco_camadas(["CONEC", "TADOS"], arch(420, 900, 70), (0, 1, 4))
    t_all, t_one = texto_em_circulo(todas, alvo), texto_em_circulo(one, alvo)
    p = (o + (lado - alvo) // 2, o + (lado - alvo) // 2)
    arte.alpha_composite(pinta(t_all, letra), p)
    arte.alpha_composite(pinta(t_one, cor_one), p)
    cx, cy = o + lado / 2, o + 30 + lw / 2
    d.rectangle([cx - 62, cy - lw, cx + 62, cy + lw], fill=fundo + (255,))
    cruz(d, cx, cy, 100, cor_cruz + (255,), esp=28)
    estrela(d, o + 95, o + 120, 48, brilho + (255,))
    estrela(d, o + lado - 60, o + lado - 220, 34, brilho + (255,))
    e = etiqueta_caixa_alta("REDE JOVEM", lado * 0.62, cor_tag, borda_tag)
    arte.alpha_composite(e, (int(o + lado / 2 - e.width / 2), int(o + lado - e.height * 0.70)))
    return arte.crop(arte.getbbox())


# (fundo, letra, ONE, contorno, cruz, REDE JOVEM, borda da etiqueta, brilho)
VERSOES = {
    "A_branco": (OFF, MAR, VERM, MAR, VERM, VERM, BRANCO, VERM),
    "B_marinho": (MAR, BRANCO, VERM, BRANCO, VERM, VERM, BRANCO, VERM),
    "C_azul": (AZUL, BRANCO, MAR, BRANCO, VERM, MAR, BRANCO, VERM),
    "D_amarelo": (AMAR, MAR, VERM, MAR, VERM, VERM, BRANCO, VERM),
}
ades = {k: adesivo(*v) for k, v in VERSOES.items()}
for k, im in ades.items():
    finaliza_adesivo(im).save(os.path.join(OUT, f"adesivo_conectados_{k}.png"))

# foto de perfil: versão azul-marinho sobre fundo azul (sem borda de adesivo)
perfil = papel(1080, 1080, AZUL, seed=3)
cola(perfil, ades["B_marinho"], 540, 520, larg=860)
perfil.convert("RGB").save(os.path.join(OUT, "foto_perfil_conectados.png"))
perfil2 = papel(1080, 1080, MAR, seed=4)
cola(perfil2, ades["A_branco"], 540, 520, larg=860)
perfil2.convert("RGB").save(os.path.join(OUT, "foto_perfil_conectados_branco.png"))

perfil3 = papel(1080, 1080, MAR, seed=7)
cola(perfil3, ades["D_amarelo"], 540, 520, larg=860)
perfil3.convert("RGB").save(os.path.join(OUT, "foto_perfil_conectados_amarelo.png"))
perfil4 = papel(1080, 1080, VERM, seed=8)
cola(perfil4, ades["D_amarelo"], 540, 520, larg=860)
perfil4.convert("RGB").save(os.path.join(OUT, "foto_perfil_conectados_amarelo_fundo_vermelho.png"))
am = papel(1500, 1080, (236, 231, 222), seed=9)
cola(am, finaliza_adesivo(ades["D_amarelo"]), 750, 520, ang=-3, larg=760)
am.convert("RGB").save(os.path.join(OUT, "adesivo_amarelo_apresentacao.png"))

# cartela de apresentação
P = papel(1920, 1080, (236, 231, 222), seed=6)
for i, k in enumerate(VERSOES):
    cola(P, finaliza_adesivo(ades[k]), 260 + i * 467, 500, ang=(-4, 3, -2, 4)[i], larg=430)
P.convert("RGB").save(os.path.join(OUT, "cartela_conectados_cores_igreja.png"))

# conferência do perfil (grande e no tamanho real)
pv = Image.new("RGB", (1780, 300), (250, 250, 250))
for j, im in enumerate((perfil, perfil2, perfil3, perfil4)):
    for lado, x, y in ((240, 30 + j * 440, 30), (110, 300 + j * 440, 95)):
        mk = Image.new("L", (lado, lado), 0); ImageDraw.Draw(mk).ellipse([0, 0, lado - 1, lado - 1], fill=255)
        pv.paste(im.convert("RGB").resize((lado, lado), Image.LANCZOS), (x, y), mk)
pv.save(os.path.join(OUT, "conferencia_perfil.png"))
print("ok")
