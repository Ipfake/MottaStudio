# Propósito: recortar o convidado Otho Rodegheri da arte enviada (convidado_otho/referencia_convidado.png, 1920x1080)
# para refazer a arte no estilo aprovado (título à esquerda, pregador à direita, foto quente).
# GrabCut com polígonos de certeza medidos na cópia clareada com régua (fluxo do aprendizados.md).
# Saídas: scripts/mascaras/m_otho.png (máscara 1920x1080) e prévia do contorno no scratchpad (argumento opcional).
# Uso (da raiz): py -3.12 scripts/recorte_otho.py [pasta_previa]
import os
import sys

import cv2
import numpy as np

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IMG = os.path.join(RAIZ, "convidado_otho", "referencia_convidado.png")
SAIDA = os.path.join(RAIZ, "scripts", "mascaras", "m_otho.png")
PREV = sys.argv[1] if len(sys.argv) > 1 else None

im = cv2.imread(IMG)
H, W = im.shape[:2]
m = np.full((H, W), cv2.GC_BGD, np.uint8)
# região provável (retângulo do convidado)
m[160:1046, 960:1885] = cv2.GC_PR_BGD
# provável primeiro plano: silhueta aproximada (cabeça, tronco, braço estendido, mão)
pr_fg = [
    np.array([(1180, 175), (1420, 175), (1440, 470), (1530, 560), (1560, 700), (1520, 1080), (985, 1080), (990, 780),
              (1010, 600), (1080, 500), (1190, 470)], np.int32),
    np.array([(1500, 600), (1730, 470), (1795, 560), (1700, 645), (1560, 725)], np.int32),
    np.array([(1720, 330), (1880, 400), (1860, 470), (1730, 520), (1700, 440)], np.int32),
]
cv2.fillPoly(m, pr_fg, cv2.GC_PR_FGD)
# certeza de primeiro plano (miolo)
fg = [
    np.array([(1225, 250), (1390, 250), (1395, 440), (1240, 450)], np.int32),        # rosto e barba
    np.array([(1090, 620), (1430, 580), (1460, 1060), (1080, 1060)], np.int32),     # tronco
    np.array([(1455, 600), (1505, 600), (1510, 900), (1465, 900)], np.int32),        # microfone
]
cv2.fillPoly(m, fg, cv2.GC_FGD)
cv2.line(m, (1545, 665), (1740, 560), int(cv2.GC_FGD), 44)                         # braço (eixo, largo)
cv2.line(m, (1540, 640), (1720, 500), int(cv2.GC_FGD), 34)
cv2.circle(m, (1785, 430), 26, int(cv2.GC_FGD), -1)                                  # mão
# certeza de fundo: logo e cantos de palco
cv2.rectangle(m, (1630, 50), (1860, 270), int(cv2.GC_BGD), -1)
cv2.fillPoly(m, [np.array([(1530, 1080), (1532, 790), (1560, 748), (1680, 708), (1765, 655), (1805, 600), (1885, 565), (1885, 1080)], np.int32)], int(cv2.GC_BGD))   # vão entre braço e corpo (abaixo da borda real do braço — 15/11 o braço tinha sido cortado)
cv2.fillPoly(m, [np.array([(1712, 607), (1774, 601), (1774, 552)], np.int32)], int(cv2.GC_BGD))   # fundo sob o pulso
m[1046:] = cv2.GC_BGD                                                                # moldura azul da arte original
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(im, m, None, bgd, fgd, 8, cv2.GC_INIT_WITH_MASK)
alfa = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
# só o maior componente (a pessoa)
n, lab, st, _ = cv2.connectedComponentsWithStats(alfa)
k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
alfa = np.where(lab == k, 255, 0).astype(np.uint8)
alfa = cv2.morphologyEx(alfa, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
# borda suave (filtro guiado se houver, senão desfoque leve)
try:
    alfa = cv2.ximgproc.guidedFilter(im, alfa, 4, 1e-2 * 255 * 255)
except Exception:
    alfa = cv2.GaussianBlur(alfa, (3, 3), 0)
os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
cv2.imwrite(SAIDA, alfa)
if PREV:
    vis = cv2.convertScaleAbs(im, alpha=2.4, beta=10)
    cont, _ = cv2.findContours((alfa > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(vis, cont, -1, (0, 0, 255), 2)
    cv2.imwrite(os.path.join(PREV, "otho_contorno.png"), cv2.resize(vis[120:1080, 900:1920], None, fx=0.7, fy=0.7))
print("ok")
