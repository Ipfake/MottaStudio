# Python (Pillow + numpy): artes "O AMOR LEAL DE DEUS" v2 (Presb. Daniel Alves, 19/11/2026).
# Referência escolhida pelo Matheus no Pinterest: pin "culto de Jovens" (só a linguagem, sem copiar):
#   pregador recortado na frente de um grande arco quente, palavra gigante creme atrás (só o topo da cabeça
#   passa por cima), "o amor" / "de Deus" em serifada itálica, moldura fina arredondada com miúdos nos cantos,
#   tag com o nome, fundo escuro quente com textura e grão.
# Recorte: scripts/mascaras/m_daniel3.png (scripts/recorte_daniel3.py). Foto: WhatsApp 19/11 (1080x1012).
# Qualidade: ampliação Lanczos ≤1,3x + nitidez leve; sem filtro forte de "melhoria" (reprovado em 10/11).
# Saídas: stories 1080x1920 e telão 1920x1080.
# Uso (da raiz): py -3.12 scripts/arte_amor_leal2.py . "post inst/amor_leal_daniel"
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
# foto: "1211" (padrão desde a v5, escolha do Matheus) = WhatsApp de 12/11, vertical 1365x2048, fundo limpo,
#       recorte m_daniel2 já refinado à mão (scripts/recorte_daniel2.py) -> recorte duro, "LEAL" atrás da cabeça;
#       "1911" = WhatsApp de 19/11 (1080x1012, palco cheio) -> borda macia (v4)
FOTO_ID = sys.argv[3] if len(sys.argv) > 3 else "1211"
if FOTO_ID == "1211":
    FOTO = os.path.join(RAIZ, "WhatsApp Image 2026-11-12 at 19.02.37.jpeg")
    MASC = os.path.join(RAIZ, "scripts", "mascaras", "m_daniel2.png")
    MACIA, FADE_INI, FADE_LEN = False, 1560, 320
else:
    FOTO = os.path.join(RAIZ, "membros da livres", "presbítero", "WhatsApp Image 2026-11-19 at 18.14.31.jpeg")
    MASC = os.path.join(RAIZ, "scripts", "mascaras", "m_daniel3.png")
    MACIA, FADE_INI, FADE_LEN = True, 740, 160
FONTES = os.path.join(RAIZ, "fontes")
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")
CREME = (241, 230, 214)
CORAL = (232, 97, 60)

TOPO_E, TOPO_D = "QUINTA · 19H30", "CULTO IMERSÃO"
BAIXO_E, BAIXO_D = "JEREMIAS 31.3 · NVI", "IGREJA LIVRES"
TAG = "Presb. Daniel Alves"
INTEIRA = FOTO_ID == "1211"   # v7: foto inteira, sem recorte
ROSTO_X, TOPO_CABECA = (780, 546) if FOTO_ID == "1211" else (600, 65)    # na foto original


def outfit(tam, peso):
    f = ImageFont.truetype(os.path.join(FONTES, "Outfit-VF.ttf"), tam); f.set_variation_by_axes([peso]); return f


def fraunces(tam, peso=600):
    f = ImageFont.truetype(os.path.join(FONTES, "Fraunces-Italic-VF.ttf"), tam)
    f.set_variation_by_axes([min(144, tam), peso, 50, 1]); return f


def fundo(W, H, seed):
    """escuro quente com textura (manchas suaves) e vinheta"""
    rng = np.random.default_rng(seed)
    yy = np.linspace(0, 1, H)[:, None]
    base = np.array([30, 21, 18], np.float32) * (1 - yy[..., None]) + np.array([14, 10, 9], np.float32) * yy[..., None]
    base = base * np.ones((1, W, 1), np.float32)
    manchas = rng.normal(0, 1, (H // 24 + 1, W // 24 + 1)).astype(np.float32)
    manchas = np.asarray(Image.fromarray(((manchas - manchas.min()) / np.ptp(manchas) * 255).astype(np.uint8))
                         .resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30)), np.float32) / 255
    base *= (0.85 + 0.3 * manchas)[..., None]
    return base


def arco(arr, cx, cy, r):
    """círculo quente com degradê (centro coral claro, borda vermelho escuro) e brilho em volta"""
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    dentro = np.clip((1 - d) * r / 2.5, 0, 1)                                   # borda com ~2 px de suavização
    c1, c2 = np.array([240, 120, 72], np.float32), np.array([168, 46, 28], np.float32)
    t = np.clip((yy - (cy - r)) / (2 * r), 0, 1)[..., None]                     # claro em cima, escuro embaixo
    cor = c1 * (1 - t) + c2 * t
    brilho = np.exp(-np.clip(d - 1, 0, None) * 6)[..., None] * 0.35
    arr = arr + (np.array([200, 70, 40], np.float32) - arr) * brilho * (d > 1)[..., None]
    return arr * (1 - dentro[..., None]) + cor * dentro[..., None]


def luz(arr, cx, cy, r):
    """luz quente difusa atrás do pregador (sem forma desenhada): o círculo chapado foi reprovado em 19/11"""
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    d2 = ((xx - cx) ** 2 + ((yy - cy) * 1.15) ** 2) / (r * r)
    k = np.exp(-d2 * 1.6)[..., None]
    nucleo = np.exp(-d2 * 5.0)[..., None]
    arr = arr + (np.array([214, 88, 48], np.float32) - arr) * k * 0.78
    return arr + (np.array([246, 150, 96], np.float32) - arr) * nucleo * 0.35


def anel(img, cx, cy, r, larg, alfa):
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=CREME + (alfa,), width=larg)


def pessoa(escala):
    foto = Image.open(FOTO).convert("RGB")
    m = Image.open(MASC).convert("L")
    # cor: quente e natural, contraste moderado
    a = np.asarray(foto, np.float32) / 255
    a = np.clip((a - 0.5) * 1.1 + 0.5, 0, 1); a[..., 0] *= 1.04; a[..., 2] *= 0.94
    foto = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    # limpeza do cabelo (coordenadas da foto original): esporão no topo à esquerda e borda serrilhada
    # à direita, onde havia uma luz de palco atrás da cabeça
    mo = np.asarray(m, np.float32).copy()
    mo[:110, :535] = 0
    mo[190:310, 752:] = 0
    # v4 (19/11, "o recorte ficou horrível"): sem contorno duro. A máscara vira uma área macia e larga
    # (dilata ~18 px e desfoca ~22 px) e o fundo do palco dentro dessa área é escurecido e esquentado,
    # então a pessoa "sai do escuro" sem mostrar a borda do recorte.
    if MACIA:
        duro = mo / 255
        macia = Image.fromarray(mo.astype(np.uint8)).filter(ImageFilter.MaxFilter(37)).filter(ImageFilter.GaussianBlur(22))
        a = np.asarray(foto, np.float32)
        fundo_palco = a * 0.28 + np.array([40, 20, 14], np.float32) * 0.45
        a = a * duro[..., None] + fundo_palco * (1 - duro[..., None])
        foto = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        m = macia
    else:
        # recorte bom (refinado à mão): só uma borda de ~1 px para não serrilhar
        import cv2
        mm = np.asarray(Image.open(MASC).convert("L").resize(foto.size, Image.LANCZOS))
        duro = (mm > 127).astype(np.uint8)
        # tira o pedaço do telão do palco que entrou à direita, acima da linha do ombro
        hh, ww = duro.shape
        yy, xx = np.mgrid[0:hh, 0:ww]
        duro[(xx > 1027) & (yy > 985) & (yy < 1030 + (xx - 1027) * 0.80)] = 0     # linha do ombro medida: (1027,1041)-(1285,1245)
        # tapa furos internos (ex.: no pescoço, ao lado da barba): fundo que não encosta na borda vira pessoa
        inv = (1 - duro).astype(np.uint8) * 255
        ff = inv.copy(); cv2.floodFill(ff, np.zeros((hh + 2, ww + 2), np.uint8), (0, 0), 0)
        duro[ff > 0] = 1
        mm = np.where(duro > 0, np.maximum(mm, 255 * duro), 0).astype(np.uint8)
        alfa = np.asarray(Image.fromarray(mm).filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255
        # v6 (19/11, "o corte ficou horrível"): o lado direito do cabelo saía cortado em linha reta (cabelo escuro
        # em fundo azul-escuro). Só na cabeça, a borda vira franja macia: mantém os fios da foto, e o azul do fundo
        # entre eles é puxado para o tom quente da arte.
        cabeca = (yy < 1100) & (xx > 520)
        dil = cv2.dilate(duro, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
        franja = cv2.GaussianBlur(dil.astype(np.float32), (0, 0), 11) * cabeca
        lum = np.asarray(foto.convert("L"), np.float32)
        fios = np.clip((lum - 30) / 60, 0.35, 1)                  # fio claro aparece mais que o fundo escuro
        alfa = np.maximum(alfa, franja * fios * 0.95)
        a = np.asarray(foto, np.float32)
        fora = (1 - duro)[..., None] * cabeca[..., None]
        quente = a * 0.7 + np.array([48, 26, 18], np.float32) * 0.3
        a = a * (1 - fora) + quente * fora
        foto = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        m = Image.fromarray((alfa * 255).astype(np.uint8))
    w, h = round(foto.width * escala), round(foto.height * escala)
    foto = foto.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.3, percent=50, threshold=3))
    m = np.asarray(m.resize((w, h), Image.LANCZOS), np.float32)
    # some a parte do púlpito: degradê de 740 a 900 px (na foto original)
    ys = np.arange(h)[:, None] / escala
    m *= np.clip(1 - (ys - FADE_INI) / FADE_LEN, 0, 1)
    m[m < 4] = 0                                      # tira pontinhos soltos do recorte (filtro guiado)
    p = foto.convert("RGBA"); p.putalpha(Image.fromarray(m.astype(np.uint8)))
    return p


def foto_inteira(escala):
    """v7 (19/11, "na Reforma A você cortou na moral"): sem recorte. A foto inteira, quente e escura, se dissolve
    no fundo pelas bordas (esquerda larga, topo, direita curta e base), como na reforma_1920x1080_A."""
    foto = Image.open(FOTO).convert("RGB")
    a = np.asarray(foto, np.float32) / 255
    a = np.clip((a - 0.5) * 1.1 + 0.5, 0, 1); a[..., 0] *= 1.05; a[..., 2] *= 0.88
    lum = a.mean(axis=2, keepdims=True)
    a = a * (0.55 + 0.45 * np.clip(lum * 2.2, 0, 1))          # fundo escuro do palco fica mais escuro
    foto = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    w, h = round(foto.width * escala), round(foto.height * escala)
    foto = foto.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.3, percent=50, threshold=3))
    s = lambda n, a0, a1: (lambda u: u * u * (3 - 2 * u))(np.linspace(a0, a1, n))
    m = np.ones((h, w), np.float32)
    e, tp, d = int(w * 0.34), int(h * 0.20), int(w * 0.06)
    m[:, :e] *= s(e, 0, 1)[None, :]; m[:tp] *= s(tp, 0, 1)[:, None]; m[:, -d:] *= s(d, 1, 0)[None, :]
    ys = np.arange(h)[:, None] / escala
    m *= np.clip(1 - (ys - FADE_INI) / FADE_LEN, 0, 1)
    r = foto.convert("RGBA"); r.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
    return r


def sombra_de(p, desfoque, forca):
    a = p.getchannel("A").filter(ImageFilter.GaussianBlur(desfoque))
    s = Image.new("RGBA", p.size, (10, 4, 2, 0)); s.putalpha(Image.eval(a, lambda v: int(v * forca)))
    return s


def texto_largo(tam_ini, alvo, txt, f_fn):
    tam = tam_ini
    while f_fn(tam).getlength(txt) > alvo: tam -= 4
    return f_fn(tam)


def espacado(d, xy, txt, f, cor, esp, ancora="l"):
    x, y = xy
    tot = sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)
    x -= tot if ancora == "r" else (tot / 2 if ancora == "c" else 0)
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp


def gigante(img, txt, x, y_topo, alvo):
    f = texto_largo(520, alvo, txt, lambda t: outfit(t, 900))
    b = f.getbbox(txt)
    ImageDraw.Draw(img).text((x - b[0], y_topo - b[1]), txt, font=f, fill=CREME)
    return b[2] - b[0], b[3] - b[1]


def italico(img, txt, xy, tam, cor, ancora="l", sombra=True):
    f = fraunces(tam)
    x, y = xy; w = f.getlength(txt)
    x -= w if ancora == "r" else 0
    if sombra:
        s = Image.new("RGBA", img.size); ImageDraw.Draw(s).text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0, 170))
        img.alpha_composite(s.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(img).text((x, y), txt, font=f, fill=cor)


def tag(img, xy, tam):
    d = ImageDraw.Draw(img, "RGBA"); f = outfit(tam, 600); w = d.textlength(TAG, font=f)
    x, y = xy; h = round(tam * 1.9)
    d.rounded_rectangle((x, y, x + w + tam * 1.4 + h * 0.55, y + h), radius=h // 2, fill=(16, 10, 8, 200), outline=CREME + (110,), width=2)
    d.ellipse((x + tam * 0.6, y + h / 2 - tam * 0.22, x + tam * 0.6 + tam * 0.44, y + h / 2 + tam * 0.22), fill=CORAL)
    d.text((x + tam * 1.4, y + h / 2), TAG, font=f, fill=CREME, anchor="lm")


def moldura(img, box, raio, cantos, tam):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle(box, radius=raio, outline=CREME + (95,), width=2)
    f = outfit(tam, 700); x0, y0, x1, y1 = box; m = raio * 0.7
    (te, td), (be, bd) = cantos
    espacado(d, (x0 + m, y0 + tam * 0.9), te, f, CREME, tam * 0.18)
    espacado(d, (x1 - m, y0 + tam * 0.9), td, f, CREME, tam * 0.18, "r")
    espacado(d, (x0 + m, y1 - tam * 2.0), be, f, CREME, tam * 0.18)
    espacado(d, (x1 - m, y1 - tam * 2.0), bd, f, CREME, tam * 0.18, "r")


def logo(img, cx, y, tam):
    lg = Image.open(LOGO).convert("RGBA").resize((tam, tam), Image.LANCZOS)
    img.alpha_composite(lg, (round(cx - tam / 2), round(y)))


def finaliza(img, nome, seed):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - 0.35 * np.clip(dd - 0.7, 0, 1) ** 1.5)[..., None]
    a += np.random.default_rng(seed).normal(0, 3.2, (H, W))[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(SAIDA, nome), quality=95)
    print(nome)


def montar(W, H, esc, rosto_cx, topo_cab, arco_c, arco_r, leal_box, amor_xy, deus_xy, tag_xy, box, raio, tam_canto,
           logo_xy, nome, seed, tam_amor, tam_deus, tam_tag, deus_ancora="l"):
    arr = fundo(W, H, seed)
    arr = luz(arr, arco_c[0], arco_c[1] - round(arco_r * 0.25), arco_r)   # v3: luz difusa no lugar do círculo
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    # palavra gigante atrás da pessoa
    gx, gy, galvo = leal_box
    if not INTEIRA:
        gigante(img, "LEAL", gx, gy, galvo)
        italico(img, "o amor", amor_xy, tam_amor, CORAL, sombra=False)
    p = foto_inteira(esc) if INTEIRA else pessoa(esc)
    x = round(rosto_cx - ROSTO_X * esc); y = round(topo_cab - TOPO_CABECA * esc)
    camada = Image.new("RGBA", (W, H)); camada.paste(p, (x, y), p)
    if not INTEIRA:
        img.alpha_composite(sombra_de(camada, 30, 0.35), (10, 14))
    img.alpha_composite(camada)
    if INTEIRA:                                   # título por cima da foto (sem recorte, nada atrás da cabeça)
        gigante(img, "LEAL", gx, gy, galvo)
        italico(img, "o amor", amor_xy, tam_amor, CORAL, sombra=False)
    moldura(img, box, raio, ((TOPO_E, TOPO_D), (BAIXO_E, BAIXO_D)), tam_canto)
    italico(img, "de Deus", deus_xy, tam_deus, CREME, ancora=deus_ancora)
    tag(img, tag_xy, tam_tag)
    logo(img, *logo_xy)
    finaliza(img, nome, seed)


V = "v7" if FOTO_ID == "1211" else "v4"
P = dict(esc_s=0.93, topo_s=640, esc_t=0.80, cx_t=1480, topo_t=110) if FOTO_ID == "1211" else \
    dict(esc_s=1.30, topo_s=640, esc_t=1.12, cx_t=1400, topo_t=150)

# stories 1080x1920: conteúdo entre ~230 e ~1700 (interface do Instagram em cima e embaixo)
montar(1080, 1920, esc=P["esc_s"], rosto_cx=600 if FOTO_ID != "1211" else 560, topo_cab=P["topo_s"], arco_c=(560, 1040), arco_r=430,
       leal_box=(64, 330, 952), amor_xy=(96, 268), deus_xy=(92, 1340), tag_xy=(100, 1515),
       box=(54, 230, 1026, 1700), raio=44, tam_canto=24, logo_xy=(540, 1600, 62),
       nome=f"amor_leal_{V}_stories_1080x1920.jpg", seed=3, tam_amor=92, tam_deus=168, tam_tag=34)

# telão 1920x1080
montar(1920, 1080, esc=P["esc_t"], rosto_cx=P["cx_t"], topo_cab=P["topo_t"], arco_c=(1330, 640), arco_r=420,
       leal_box=(110, 300, 1060), amor_xy=(124, 228), deus_xy=(1060, 600), tag_xy=(130, 790),
       box=(40, 40, 1880, 1040), raio=40, tam_canto=22, logo_xy=(130 + 28, 880, 56),
       nome=f"amor_leal_{V}_telao_1920x1080.jpg", seed=5, tam_amor=84, tam_deus=140, tam_tag=30, deus_ancora="r")
