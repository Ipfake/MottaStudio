# Propósito: logo da Rede Jovem "Conectados" derivada da logo da Livres (base/IMG_9651–9653):
# mesmo anel fino, os MESMOS cravos rústicos da logo (recortados do arquivo original, versão vermelha),
# agora cruzados em forma de cruz (dois cravos que se cruzam = conexão pela cruz), e texto na mesma sans
# condensada: "REDE JOVEM" pequeno (no lugar de "JOÃO 8:36") e "CONEC / TADOS" grande (no lugar de "IVRES").
# Saídas: PNG transparente branco, preto com cravos vermelhos, e foto de perfil (azul-marinho).
# Uso (da raiz): py -3.12 scripts/rede_jovem_logo_igreja.py
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F = os.path.join(RAIZ, "fontes")
OUT = os.path.join(RAIZ, "rede_jovem_conectados", "logo_familia_livres")
os.makedirs(OUT, exist_ok=True)
VERM, PRETO, BRANCO, MAR = (219, 0, 0), (0, 0, 0), (255, 255, 255), (11, 31, 58)
N = 1000


def arch(t, w, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), int(t)); f.set_variation_by_axes([w, wd]); return f


# ---------- recorte dos cravos e do anel da logo original
a = np.asarray(Image.open(os.path.join(RAIZ, "base", "IMG_9653.PNG")).convert("RGBA")).astype(int)
r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
verm = (al > 40) & (r > 120) & (g < 90) & (b < 90)
alfa_v = np.where(verm, al, 0).astype(np.uint8)
yy, xx = np.mgrid[0:N, 0:N]
# cravo vertical: coluna da haste (cabeça no alto); na faixa do cravo horizontal, só a haste
vert = alfa_v.copy()
vert[:, :330] = 0; vert[:, 505:] = 0; vert[:215] = 0
faixa = (yy >= 628) & (yy <= 708) & ((xx < 371) | (xx > 421))
vert[faixa] = 0
# cravo horizontal: faixa de baixo (cabeça à direita); some a ponta do cravo vertical abaixo da faixa
hor = alfa_v.copy()
hor[:600] = 0; hor[745:] = 0; hor[:, :170] = 0; hor[:, 770:] = 0
hor[(yy > 708) & (xx > 360) & (xx < 430)] = 0
hor[(yy < 628) & (xx > 360) & (xx < 430)] = 0


def recorta(alfa):
    im = Image.fromarray(alfa, "L"); bb = im.getbbox(); return im.crop(bb)


cravo_v, cravo_h = recorta(vert), recorta(hor)
# anel: pixels pretos longe do centro
preto = (al > 40) & (r < 90) & (g < 90) & (b < 90)
dist = np.sqrt((xx - 500) ** 2 + (yy - 500) ** 2)
anel = Image.fromarray(np.where(preto & (dist > 360), al, 0).astype(np.uint8), "L")


def logo(cor_anel, cor_cravo, cor_txt, cor_sub):
    """Logo 1000x1000 transparente."""
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    img.paste(Image.new("RGBA", (N, N), cor_anel + (255,)), (0, 0), anel)
    # cruz de cravos: haste vertical com a cabeça no alto; travessa cruzando a 30% da altura
    hv = 540
    kv = hv / cravo_v.height
    cv = cravo_v.resize((int(cravo_v.width * kv), hv), Image.LANCZOS)
    kh = 0.62 * hv / cravo_h.width
    ch = cravo_h.resize((int(cravo_h.width * kh), int(cravo_h.height * kh)), Image.LANCZOS)
    # posição da haste: centro da haste dentro do recorte (a cabeça é mais larga)
    cols = np.asarray(cv)[int(hv * 0.6):].sum(0)
    off_haste = float((cols * np.arange(len(cols))).sum() / cols.sum())
    # medir o texto para centralizar o conjunto (cruz + texto) no anel
    d = ImageDraw.Draw(img)
    f_sub, f_big = arch(58, 500), arch(205, 800)
    esp_sub = 6
    w_sub = sum(d.textlength(c, font=f_sub) for c in "REDE JOVEM") + esp_sub * 9
    b1, b2 = d.textbbox((0, 0), "CONEC", font=f_big), d.textbbox((0, 0), "TADOS", font=f_big)
    w_big = max(b1[2] - b1[0], b2[2] - b2[0])
    h_big = b1[3] - b1[1]
    bs = d.textbbox((0, 0), "REDE JOVEM", font=f_sub); h_sub = bs[3] - bs[1]
    w_txt = max(w_big, w_sub)
    meia_trav = ch.width / 2
    gap = 34
    larg_total = meia_trav * 2 + gap + w_txt                  # travessa inteira + espaço + texto
    x_haste = N / 2 - larg_total / 2 + meia_trav
    y_top = N / 2 - hv / 2 + 10
    img.paste(Image.new("RGBA", cv.size, cor_cravo + (255,)), (int(x_haste - off_haste), int(y_top)), cv)
    y_trav = y_top + hv * 0.30 - ch.height / 2
    img.paste(Image.new("RGBA", ch.size, cor_cravo + (255,)), (int(x_haste - ch.width / 2), int(y_trav)), ch)
    # texto alinhado à esquerda, à direita da travessa, centralizado na altura da cruz
    x_txt = x_haste + meia_trav + gap
    g1, g2 = 26, 22
    h_bloco = h_sub + g1 + h_big * 2 + g2
    y = N / 2 - h_bloco / 2 + 10
    x = x_txt
    for c in "REDE JOVEM":
        d.text((x, y - bs[1]), c, font=f_sub, fill=cor_sub); x += d.textlength(c, font=f_sub) + esp_sub
    y += h_sub + g1
    d.text((x_txt - b1[0], y - b1[1]), "CONEC", font=f_big, fill=cor_txt)
    y += h_big + g2
    d.text((x_txt - b2[0], y - b2[1]), "TADOS", font=f_big, fill=cor_txt)
    return img


branca = logo(BRANCO, BRANCO, BRANCO, BRANCO); branca.save(os.path.join(OUT, "logo_conectados_branca.png"))
preta_verm = logo(PRETO, VERM, PRETO, PRETO); preta_verm.save(os.path.join(OUT, "logo_conectados_preta_vermelha.png"))
preta = logo(PRETO, PRETO, PRETO, PRETO); preta.save(os.path.join(OUT, "logo_conectados_preta.png"))

# foto de perfil: azul-marinho com grão, logo branca com cravos vermelhos
fundo = np.full((1080, 1080, 3), MAR, np.float32) + np.random.default_rng(2).normal(0, 3.5, (1080, 1080, 1))
perfil = Image.fromarray(np.clip(fundo, 0, 255).astype(np.uint8)).convert("RGBA")
lg = logo(BRANCO, VERM, BRANCO, (170, 196, 236)).resize((1000, 1000), Image.LANCZOS)
perfil.alpha_composite(lg, (40, 40))
perfil.convert("RGB").save(os.path.join(OUT, "foto_perfil_conectados.png"))

# comparação: logo da igreja x logo da Rede Jovem, lado a lado (fundo claro e escuro) + perfil pequeno
cmp = Image.new("RGB", (1760, 1000), (242, 239, 234))
igreja = Image.open(os.path.join(RAIZ, "base", "IMG_9653.PNG")).convert("RGBA").resize((400, 400), Image.LANCZOS)
cmp.paste(igreja, (40, 60), igreja)
pv = preta_verm.resize((400, 400), Image.LANCZOS); cmp.paste(pv, (480, 60), pv)
escuro = Image.new("RGB", (840, 480), MAR); cmp.paste(escuro, (920, 20))
ig_b = Image.open(os.path.join(RAIZ, "base", "IMG_9651.PNG")).convert("RGBA").resize((400, 400), Image.LANCZOS)
cmp.paste(ig_b, (940, 60), ig_b)
lb = logo(BRANCO, VERM, BRANCO, (170, 196, 236)).resize((400, 400), Image.LANCZOS); cmp.paste(lb, (1340, 60), lb)
m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse([0, 0, 299, 299], fill=255)
cmp.paste(perfil.convert("RGB").resize((300, 300), Image.LANCZOS), (500, 600), m)
m2 = Image.new("L", (110, 110), 0); ImageDraw.Draw(m2).ellipse([0, 0, 109, 109], fill=255)
cmp.paste(perfil.convert("RGB").resize((110, 110), Image.LANCZOS), (900, 695), m2)
dc = ImageDraw.Draw(cmp); fl = arch(26, 600, 100)
dc.text((240, 500), "logo da igreja", font=fl, fill=(90, 90, 90), anchor="mm")
dc.text((680, 500), "Rede Jovem", font=fl, fill=(90, 90, 90), anchor="mm")
dc.text((650, 940), "foto de perfil (grande e no tamanho real)", font=fl, fill=(90, 90, 90), anchor="mm")
cmp.save(os.path.join(OUT, "comparacao_igreja_rede_jovem.png"))
print("ok", cravo_v.size, cravo_h.size)
