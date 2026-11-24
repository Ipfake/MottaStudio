# Python (OpenCV GrabCut): recorte do Presb. Daniel na foto de 19/11 (polo vinho, de perfil, atrás do púlpito de acrílico).
# Marca frente certa por dentro do corpo (rosto, barba, cabelo, camisa, braço do microfone), fundo certo nas laterais
# (músico de vermelho à direita, homem ao fundo à esquerda, luzes) e deixa o GrabCut decidir a borda.
# Abaixo da borda do acrílico (diagonal) o corpo vai se apagando: a arte esconde essa parte.
# Saída: scripts/mascaras/m_daniel3.png + conferência (contorno vermelho sobre a foto clareada 2x).
# Uso (da raiz): py -3.12 scripts/recorte_daniel3.py . <pasta_conferencia>
import os
import sys

import cv2
import numpy as np

RAIZ, CONF = sys.argv[1], sys.argv[2]
FOTO = os.path.join(RAIZ, "membros da livres", "presbítero", "WhatsApp Image 2026-11-19 at 18.14.31.jpeg")
img = cv2.imdecode(np.fromfile(FOTO, np.uint8), cv2.IMREAD_COLOR)
H, W = img.shape[:2]

m = np.full((H, W), cv2.GC_BGD, np.uint8)
# área provável da pessoa
cv2.fillPoly(m, [np.array([[440, 40], [800, 40], [960, 330], [960, 1012], [300, 1012], [300, 640], [420, 520]])], cv2.GC_PR_FGD)
# frente certa (por dentro do contorno)
frente = [
    [[520, 120], [700, 95], [740, 200], [700, 330], [640, 420], [560, 420], [510, 330], [500, 220]],     # rosto, barba, cabelo
    [[600, 430], [760, 380], [880, 420], [920, 600], [900, 760], [620, 800], [560, 600]],                   # camisa
    [[470, 560], [530, 560], [540, 680], [430, 680], [420, 600]],                                            # mão do microfone
    [[455, 420], [500, 420], [500, 560], [455, 560]],                                                        # microfone
    [[380, 700], [560, 690], [700, 760], [620, 800], [380, 760]],                                            # antebraço sobre o púlpito
]
for p in frente:
    cv2.fillPoly(m, [np.array(p)], cv2.GC_FGD)
# fundo certo: músico de vermelho (direita), luzes perto da cabeça, homem ao fundo (esquerda)
for p in [
    [[965, 300], [1080, 300], [1080, 1012], [965, 1012]],
    [[0, 0], [430, 0], [430, 300], [0, 300]],
    [[0, 600], [300, 600], [300, 1012], [0, 1012]],
    [[800, 0], [1080, 0], [1080, 300], [830, 300], [790, 200]],
    [[300, 805], [400, 800], [470, 815], [490, 900], [300, 900]],          # quina do púlpito de acrílico, abaixo da mão
    [[908, 855], [1080, 855], [1080, 1012], [895, 1012]],                  # músico e teclado atrás do braço direito
]:
    cv2.fillPoly(m, [np.array(p)], cv2.GC_BGD)

bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(img, m, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
alfa = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
# só o maior pedaço (tira ilhas do fundo)
n, lab, st, _ = cv2.connectedComponentsWithStats(alfa)
if n > 1:
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); alfa = np.where(lab == k, 255, 0).astype(np.uint8)
alfa = cv2.morphologyEx(alfa, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
# borda macia (filtro guiado se houver; senão desfoque leve)
try:
    alfa = cv2.ximgproc.guidedFilter(img, alfa, 6, 1e-3)
except Exception:
    alfa = cv2.GaussianBlur(alfa, (5, 5), 0)
# abaixo da borda do acrílico (linha de (0,735) a (810,950)) o corpo se apaga em ~140 px
yy, xx = np.mgrid[0:H, 0:W]
borda = 735 + (950 - 735) * xx / 810.0
fade = np.clip(1 - (yy - borda) / 140.0, 0, 1)
alfa = (alfa.astype(np.float32) * np.where(yy > borda, fade, 1)).astype(np.uint8)

os.makedirs(os.path.join(RAIZ, "scripts", "mascaras"), exist_ok=True)
cv2.imencode(".png", alfa)[1].tofile(os.path.join(RAIZ, "scripts", "mascaras", "m_daniel3.png"))
os.makedirs(CONF, exist_ok=True)
clara = np.clip(img.astype(np.float32) * 2.0, 0, 255).astype(np.uint8)
cont, _ = cv2.findContours((alfa > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cv2.drawContours(clara, cont, -1, (0, 0, 255), 2)
cv2.imencode(".jpg", clara)[1].tofile(os.path.join(CONF, "conf_recorte_daniel3.jpg"))
print("ok", alfa.shape, int((alfa > 127).sum()))
