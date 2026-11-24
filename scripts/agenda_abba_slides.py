
# ==================================================================================================
# Agenda semanal no estilo Abba Pai (refeita): foto colorida quente em tela cheia, título com
# sans pesada + serifada itálica, textos pequenos nos cantos. Fotos diferentes da versão colagem.
F = {
    "capa": "pastor/FB_IMG_1794266069341.jpg.jpeg",      # pastor sorrindo com microfone (2048x1365)
    "domingo": "membro/FB_IMG_1794265999069.jpg.jpeg",   # casal ouvindo a palavra (2048x1365)
    "oracao": "membro/FB_IMG_1794265966125.jpg.jpeg",    # irmãos orando, mão no peito (2048x1540)
    "imersao": "membro/FB_IMG_1794265434550.jpg.jpeg",   # ministro com guitarra (1365x2048)
    "prato": "FB_IMG_1794266182005.jpg.jpeg",            # post original da feijoada (prato)
}


def cantos(img, esq, dir_, y=1222):
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(esq):
        escrever(d, (60, y + i * 38), ln, f_bold(30), CREME)
    for i, ln in enumerate(dir_):
        escrever(d, (W - 60, y + i * 38), ln, f_bold(30), CREME, ancora="r")


def titulo_duplo(d, x, y, sans, serif, tam_s=110, tam_f=124, ancora="l"):
    """'Culto de' (sans pesada) + 'Domingo' (serifada itálica), como 'Café com o pastor'."""
    escrever(d, (x, y), sans, f_black(tam_s), CREME, esp=-4, ancora=ancora)
    a = {"l": "la", "r": "ra", "c": "ma"}[ancora]
    d.text((x, y + int(tam_s * 0.98)), serif, font=f_serif(tam_f), fill=CREME, anchor=a)


# ---------------------------------------------------------------- 1. CAPA "AGENDA SEMANAL"
img = cobrir(foto("capa", quente=0.7), W, H, cx=0.40, cy=0.5).convert("RGBA")   # pastor mais à direita
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), np.linspace(70, 20, H)))
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 700, H, 0, 210)))
d = ImageDraw.Draw(img)
y = 300
for ln in ["AGEN", "DA"]:
    escrever(d, (48, y), ln, f_black(300), CREME, esp=-14)
    y += 262
d.text((56, y + 20), "semanal", font=f_serif(120), fill=CREME)
escrever(d, (60, y + 190), "// NA LIVRES", f_leve(50), CREME, esp=1)
escrever(d, (60, 1240), "ARRASTE PARA O LADO →", f_bold(30), CREME, esp=3)
logo(img)
salvar(img, "01_agenda_semanal.jpg")

# ---------------------------------------------------------------- 2. CULTO DE DOMINGO
img = cobrir(foto("domingo", quente=0.6), W, H, cx=0.30, cy=0.45).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 640, H, 0, 215)))
d = ImageDraw.Draw(img)
escrever(d, (W - 60, 790), "DOMINGO ÀS 18H", f_bold(34), CREME, esp=2, ancora="r")
titulo_duplo(d, W - 60, 838, "Culto de", "Domingo", tam_s=118, tam_f=150, ancora="r")
cantos(img, ["RUA DR. OSWALDO TERRA, Nº 55", "CENTRO • VALENÇA"], [])
logo(img, tam=84, x=W - 84 - 50, y=H - 84 - 50)
salvar(img, "02_culto_domingo.jpg")

# ---------------------------------------------------------------- 3. SALA DE ORAÇÃO
img = cobrir(foto("oracao", quente=0.7, gama=1.1), W, H, cx=0.62, cy=0.42).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), rampa(H, 0, 380, 150, 0)))
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 92, 44), rampa(H, 700, H, 0, 210)))
d = ImageDraw.Draw(img)
escrever(d, (60, 120), "TERÇA-FEIRA", f_bold(34), CREME, esp=6)
titulo_duplo(d, 56, 900, "Sala de", "Oração", tam_s=124, tam_f=168)
cantos(img, ["DAS 19:30", "ÀS 20:30"], ["IGREJA", "LIVRES"])
logo(img, tam=84, x=(W - 84) // 2, y=H - 84 - 50)
salvar(img, "03_sala_de_oracao.jpg")

# ---------------------------------------------------------------- 4. CULTO IMERSÃO
img = cobrir(foto("imersao", quente=0.4, sat=0.9), W, H, cx=0.5, cy=0.40).convert("RGBA")
img = Image.alpha_composite(img, camada_alfa(W, H, (18, 13, 11), rampa(H, 0, 420, 140, 0)))
img = Image.alpha_composite(img, camada_alfa(W, H, (175, 82, 48), rampa(H, 680, H, 0, 215)))
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 880), "QUINTA ÀS 19:30", f_bold(34), CREME, esp=4, ancora="c")
titulo_duplo(d, W / 2, 925, "CULTO", "Imersão", tam_s=130, tam_f=170, ancora="c")
cantos(img, ["QUINTA", "19:30"], ["IGREJA", "LIVRES"])
logo(img, tam=84, x=(W - 84) // 2, y=H - 84 - 50)
salvar(img, "04_culto_imersao.jpg")

# ---------------------------------------------------------------- 5. FEIJOADA
import cv2  # noqa: E402
img = degrade_vertical(W, H, MARROM_E, MARROM_C)
img = Image.alpha_composite(img, camada_alfa(W, H, (190, 95, 50), np.linspace(0, 120, H)))
orig = Image.open(os.path.join(MEMB, F["prato"])).convert("RGB")
x0c, y0c = 215, 630
prato = orig.crop((x0c, y0c, 870, 1075))
pa = np.asarray(prato).astype(np.int32)
fora = (pa[..., 0] - pa[..., 1] > 70) & (pa[..., 0] - pa[..., 2] > 70)
fora |= (pa[..., 0] < 120) & (pa[..., 1] < 50) & (pa[..., 2] < 45) & (np.arange(pa.shape[0])[:, None] < 120)
yy, xx = np.mgrid[0:pa.shape[0], 0:pa.shape[1]]
fora |= (xx - (855 - x0c)) ** 2 + (yy - (760 - y0c)) ** 2 < 104 ** 2       # selo antigo
fora |= (xx < 120) & (yy < 220) & (pa.mean(axis=2) < 100)
mpa = cv2.morphologyEx((~fora).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(mpa)
maior = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
mk = Image.fromarray(((lab == maior) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
s = 760 / prato.width
pr = prato.resize((int(prato.width * s), int(prato.height * s)), Image.LANCZOS).convert("RGBA")
mk = mk.resize(pr.size, Image.LANCZOS)
pr.putalpha(mk)
px, py = (W - pr.width) // 2, 560
sombra = Image.new("RGBA", (W, H))
sa = Image.new("L", (W, H), 0)
sa.paste(mk, (px + 14, py + 26))
sombra.putalpha(sa.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.55)))
img = Image.alpha_composite(img, sombra)
img.alpha_composite(pr, (px, py))
# selo da data em cima do ponto do prato onde ficava o selo do post antigo
sx, sy = int(px + (855 - x0c) * s), int(py + (760 - y0c) * s)
selo = Image.new("RGBA", (W, H))
ds = ImageDraw.Draw(selo)
ds.ellipse((sx - 128, sy - 128, sx + 128, sy + 128), fill=(196, 92, 52))
ds.ellipse((sx - 112, sy - 112, sx + 112, sy + 112), outline=CREME, width=3)
ds.text((sx, sy - 14), "14/11", font=f_black(84), fill=CREME, anchor="mm")
ds.text((sx, sy + 52), "SÁBADO", font=f_bold(28), fill=CREME, anchor="mm")
selo = selo.rotate(-8, center=(sx, sy), resample=Image.BICUBIC)
img = Image.alpha_composite(img, selo)
d = ImageDraw.Draw(img)
escrever(d, (W / 2, 150), "IGREJA LIVRES EM CRISTO", f_bold(34), CREME, esp=4, ancora="c")
d.text((W / 2, 196), "Feijoada", font=f_serif(190), fill=CREME, anchor="ma")
escrever(d, (W / 2, 420), "COMPLETA DA LIVRES", f_black(70), CREME, esp=0, ancora="c")
escrever(d, (W / 2, 1150), "FEIJOADA, ARROZ, FAROFA DE COUVE", f_bold(34), CREME, esp=1, ancora="c")
escrever(d, (W / 2, 1200), "FAÇA SEU PEDIDO", f_semi(30), LARANJA, esp=4, ancora="c")
logo(img, tam=80, x=(W - 80) // 2, y=H - 80 - 40)
salvar(img, "05_feijoada.jpg")
