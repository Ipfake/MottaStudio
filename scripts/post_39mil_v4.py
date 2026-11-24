# Propósito: post "39 MIL INSCRITOS NO YOUTUBE" v4 (versão escolhida pelo Matheus, 13/11/2026):
# FOTO da v3 (fundo da igreja, congregação de costas, Pr. Saulo pregando) + DISPOSIÇÃO DE TEXTO da v1
# (play + "NOSSO CANAL NO YOUTUBE" no alto; "39" grande; "MIL INSCRITOS"; "no YouTube" itálico vermelho;
# selo "OBRIGADO!"; logo + canal), mais um texto curto de agradecimento e um versículo (1 Samuel 7.12).
# Tudo centralizado (regra de harmonia). Saídas: feed 1080x1350 e stories 1080x1920.
# Uso (da raiz): py -3.12 scripts/post_39mil_v4.py . <pasta_saida>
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
OFF, AZUL_ESC, AZUL, AZUL_CLARO, VERM, BRANCO = (246, 243, 237), (9, 26, 56), (30, 77, 140), (185, 208, 245), (255, 64, 64), (255, 255, 255)
URL = "youtube.com/c/ministeriolivresemcristo"
AGRADECIMENTO = "Obrigado a cada um que assiste, compartilha e caminha com a gente. Toda a glória seja dada a Deus!"
VERSICULO, REF = "“Até aqui nos ajudou o Senhor.”", "1 SAMUEL 7.12"
PASTOR_X = 1007 / 2048


def archivo(t, w=900, wd=62):
    f = ImageFont.truetype(os.path.join(F, "Archivo-VF.ttf"), t); f.set_variation_by_axes([w, wd]); return f


def outfit(t, w=700):
    f = ImageFont.truetype(os.path.join(F, "Outfit-VF.ttf"), t); f.set_variation_by_axes([w]); return f


def fr(t, w=600):
    f = ImageFont.truetype(os.path.join(F, "Fraunces-Italic-VF.ttf"), t); f.set_variation_by_axes([min(144, t), w, 50, 1]); return f


def sem_tecladista(im):
    """Apaga o tecladista (com teclado e notebook) ao lado do pastor, a pedido do Matheus: a área vira o fundo
    escuro do palco (cor tirada da borda esquerda, linha a linha), com borda esfumada e grão. Púlpito, guitarra
    e a cabeça da plateia ficam."""
    a = np.asarray(im).astype(np.float32)
    H0, W0 = a.shape[:2]
    m = Image.new("L", (W0, H0), 0)
    ImageDraw.Draw(m).polygon([(712, 365), (905, 365), (905, 458), (898, 458), (898, 652), (790, 652), (790, 692), (712, 692)], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(6)), np.float32)[..., None] / 255
    borda = a[:, 690:706].mean(axis=1, keepdims=True)                  # cor do fundo à esquerda, por linha
    topo = a[350:362, 712:905].mean(axis=0, keepdims=True)             # cor do fundo acima, por coluna
    yy = np.arange(H0, dtype=np.float32)[:, None, None]
    pt = np.clip((yy - 365) / 120, 0, 1)                               # perto do topo usa a cor de cima
    campo = np.broadcast_to(borda, a.shape).copy()
    campo[:, 712:905] = topo * (1 - pt) + borda * pt
    campo = np.asarray(Image.fromarray(np.clip(campo, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32)
    campo += np.random.default_rng(1).normal(0, 3.5, a.shape[:2] + (1,))
    a = a * (1 - m) + campo * m
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def base(W, H, ini_deg, alt_foto=None, dy=0):
    """alt_foto: altura da foto no quadro; dy: deslocamento vertical (negativo corta o teto, positivo desce a foto
    e o topo vira azul-marinho), para o pregador ficar entre o rótulo e o bloco de texto."""
    im = sem_tecladista(Image.open(FOTO).convert("RGB"))
    hf = alt_foto or H
    s = hf / im.height
    im = im.resize((math.ceil(im.width * s), hf), Image.LANCZOS)
    x = int(min(max(im.width * PASTOR_X - W / 2, 0), im.width - W))
    im = im.crop((x, 0, x + W, hf))
    tela = Image.new("RGB", (W, H), AZUL_ESC); tela.paste(im, (0, dy)); im = tela
    a = np.asarray(im).astype(np.float32) / 255
    a = 0.03 + a * 0.97; a[..., 0] *= 1.03
    a = a * 0.82 + np.array(AZUL, np.float32) / 255 * 0.18
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    t = np.clip((yy - ini_deg) / (H - ini_deg) * 1.2, 0, 1) ** 0.8
    a = a * (1 - t * 0.93) + np.array(AZUL_ESC, np.float32) / 255 * t * 0.93
    topo = np.clip(1 - yy / (H * 0.14), 0, 1) * 0.5
    if dy > 0:                                           # emenda da foto com a faixa azul some num degradê
        topo = np.maximum(topo, np.clip(1 - (yy - dy) / 260, 0, 1) ** 1.3)
    if dy + hf < H:                                      # base da foto também some no azul
        topo = np.maximum(topo, np.clip((yy - (dy + hf - 220)) / 220, 0, 1))
    a = a * (1 - topo) + np.array(AZUL_ESC, np.float32) / 255 * topo
    a += np.random.default_rng(8).normal(0, 0.012, a.shape[:2] + (1,))
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


def larg_esp(d, txt, f, esp):
    return sum(d.textlength(ch, font=f) for ch in txt) + esp * (len(txt) - 1)


def centro(d, W, y, txt, f, cor, esp=0):
    x = W / 2 - larg_esp(d, txt, f, esp) / 2
    for ch in txt:
        d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + esp


def quebra(d, txt, f, larg):
    linhas, cur = [], ""
    for p in txt.split():
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= larg: cur = t
        else: linhas.append(cur); cur = p
    return linhas + [cur]


def post(W, H, nome, s, ini_deg, y_topo, base_bloco, alt_foto=None, dy=0):
    img = base(W, H, ini_deg, alt_foto, dy); d = ImageDraw.Draw(img)
    # topo: play + rótulo (como na v1)
    r = int(30 * s); cy = y_topo + r
    d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], fill=VERM)
    d.polygon([(W / 2 - r * 0.32, cy - r * 0.45), (W / 2 - r * 0.32, cy + r * 0.45), (W / 2 + r * 0.5, cy)], fill=BRANCO)
    centro(d, W, cy + r + int(18 * s), "NOSSO CANAL NO YOUTUBE", outfit(int(23 * s), 700), BRANCO, esp=6)
    # bloco de baixo (de cima para baixo), medido para terminar em base_bloco
    # "39 MIL" juntos e maiores (pedido em áudio, 13/11): MIL vermelho ao lado do 39, alinhado pela base
    f39, fmilg = archivo(int(440 * s)), archivo(int(185 * s))
    b39 = d.textbbox((0, 0), "39", font=f39); bmg = d.textbbox((0, 0), "MIL", font=fmilg)
    gap_m = int(22 * s)
    larg_num = (b39[2] - b39[0]) + gap_m + (bmg[2] - bmg[0])
    if larg_num > W - 140:
        k = (W - 140) / larg_num; f39, fmilg = archivo(int(440 * s * k)), archivo(int(185 * s * k))
        b39 = d.textbbox((0, 0), "39", font=f39); bmg = d.textbbox((0, 0), "MIL", font=fmilg)
        larg_num = (b39[2] - b39[0]) + gap_m + (bmg[2] - bmg[0])
    h39 = b39[3] - b39[1]
    # "INSCRITOS no YouTube" numa linha só
    fins, fyt = outfit(int(62 * s), 900), fr(int(66 * s), 600)
    esp_ins = int(3 * s)
    def larg_linha():
        return larg_esp(d, "INSCRITOS", fins, esp_ins) + d.textlength(" ", font=fins) + d.textlength("no YouTube", font=fyt)
    if larg_linha() > W - 140:
        k = (W - 140) / larg_linha(); fins, fyt = outfit(int(62 * s * k), 900), fr(int(66 * s * k), 600)
    hmil = int(max(fins.size, fyt.size) * 1.0); hyt = 0
    h_pill = int(62 * s)
    fag = outfit(int(25 * s), 400); lag = quebra(d, AGRADECIMENTO, fag, int(W * 0.72)); h_lin = int(fag.size * 1.38)
    fv = fr(int(32 * s), 500); fref = outfit(int(17 * s), 700)
    lg_t = 0; h_url = int(20 * s)                    # logo já aparece no telão da foto: rodapé só com o canal
    g = int(18 * s)
    total = h39 + g + hmil + g * 1.6 + h_pill + g * 1.6 + h_lin * len(lag) + g * 1.3 + int(fv.size * 1.25) + int(fref.size * 1.6) + g * 1.6 + lg_t + 10 + h_url
    y = base_bloco - total
    # 39 MIL
    x0 = W / 2 - larg_num / 2
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    ds.text((x0 - b39[0] + 8, y - b39[1] + 12), "39", font=f39, fill=(0, 8, 25, 160))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(img)
    d.text((x0 - b39[0], y - b39[1]), "39", font=f39, fill=OFF)
    hmg = bmg[3] - bmg[1]
    d.text((x0 + (b39[2] - b39[0]) + gap_m - bmg[0], y + h39 - hmg - bmg[1]), "MIL", font=fmilg, fill=VERM)
    y += h39 + g
    # INSCRITOS no YouTube (mesma linha, alinhadas pela base)
    wl = larg_linha(); x = W / 2 - wl / 2
    bi = d.textbbox((0, 0), "INSCRITOS", font=fins); by_ = d.textbbox((0, 0), "no YouTube", font=fyt)
    base_y = y + (bi[3] - bi[1])
    for ch in "INSCRITOS":
        d.text((x, base_y), ch, font=fins, fill=OFF, anchor="ls"); x += d.textlength(ch, font=fins) + esp_ins
    x += d.textlength(" ", font=fins) - esp_ins
    d.text((x, base_y), "no YouTube", font=fyt, fill=VERM, anchor="ls")
    y = base_y + int(fyt.size * 0.22) + g * 1.6
    # selo OBRIGADO!
    fo = outfit(int(30 * s), 800); wo = d.textlength("OBRIGADO!", font=fo) + int(76 * s)
    d.rounded_rectangle([W / 2 - wo / 2, y, W / 2 + wo / 2, y + h_pill], h_pill // 2, fill=BRANCO)
    d.text((W / 2, y + h_pill / 2), "OBRIGADO!", font=fo, fill=AZUL_ESC, anchor="mm"); y += h_pill + g * 1.6
    # agradecimento
    for ln in lag:
        w = d.textlength(ln, font=fag); d.text((W / 2 - w / 2, y), ln, font=fag, fill=BRANCO); y += h_lin
    y += g * 1.3
    # versículo
    bv = d.textbbox((0, 0), VERSICULO, font=fv)
    d.text((W / 2 - (bv[2] - bv[0]) / 2 - bv[0], y), VERSICULO, font=fv, fill=AZUL_CLARO); y += int(fv.size * 1.25)
    centro(d, W, y, REF, fref, AZUL_CLARO, esp=4); y += int(fref.size * 1.6) + g * 1.6
    # logo + canal
    centro(d, W, y + lg_t + 10, URL, outfit(h_url, 500), AZUL_CLARO)
    img.convert("RGB").save(os.path.join(SAIDA, nome), quality=95)
    print(nome, "bloco começa em", int(base_bloco - total))


post(1080, 1350, "39mil_final_feed_1080x1350.jpg", 0.9, 640, 30, 1310, dy=-55)
post(1080, 1920, "39mil_final_stories_1080x1920.jpg", 1.04, 1080, 240, 1660, alt_foto=1500, dy=170)
