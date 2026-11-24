# Propósito: recorte do Presb. Daniel Alves na foto "WhatsApp Image 2026-11-12 at 19.02.37.jpeg" (1365x2048),
# para o título passar ATRÁS da cabeça. Só a cabeça encosta nas letras, então o cuidado é no cabelo:
# contorno medido na foto clareada (polígono por dentro do cabelo = frente certa) + GrabCut numa faixa em volta
# + filtro guiado na borda. O corpo entra com uma máscara larga (ele fica sobre a própria foto, sem letras).
# Uso (da raiz): py -3.12 scripts/recorte_daniel2.py <foto> <saida_mascara.png> <previa.png>
import sys

import cv2
import numpy as np

FOTO, SAIDA, PREV = sys.argv[1], sys.argv[2], sys.argv[3]
im = cv2.imread(FOTO)
H, W = im.shape[:2]

m = np.full((H, W), cv2.GC_BGD, np.uint8)
cabelo = np.array([(590, 640), (620, 600), (660, 580), (720, 572), (780, 570), (840, 575), (890, 592), (940, 620),
                   (980, 650), (1005, 690), (1025, 740), (1040, 800), (1052, 870), (1062, 940), (1062, 1010),
                   (1000, 1060), (700, 1060), (610, 960), (595, 850), (590, 760)], np.int32)
# faixa de dúvida em volta do cabelo (onde o GrabCut decide fio a fio)
duvida = np.zeros((H, W), np.uint8)
cv2.fillPoly(duvida, [cabelo], 255)
duvida = cv2.dilate(duvida, np.ones((91, 91), np.uint8))
m[duvida > 0] = cv2.GC_PR_BGD
# corpo: tudo abaixo do queixo dentro da silhueta larga (fica sobre a própria foto)
corpo = np.array([(560, 1000), (1100, 1000), (1365, 1150), (1365, 2048), (480, 2048), (330, 1700), (0, 1600),
                  (0, 1560), (330, 1480), (360, 1250), (480, 1060)], np.int32)
cv2.fillPoly(m, [corpo], int(cv2.GC_PR_FGD))
cv2.fillPoly(m, [np.array([(620, 1100), (1250, 1150), (1300, 1900), (600, 1900)], np.int32)], int(cv2.GC_FGD))
cv2.fillPoly(m, [cabelo], int(cv2.GC_FGD))                    # por último: cabelo, rosto e barba sempre frente

esc = 0.5
peq = cv2.resize(im, (int(W * esc), int(H * esc)), interpolation=cv2.INTER_AREA)
mp = cv2.resize(m, (peq.shape[1], peq.shape[0]), interpolation=cv2.INTER_NEAREST)
bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(peq, mp, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
alfa = np.where((mp == cv2.GC_FGD) | (mp == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
alfa = cv2.resize(alfa, (W, H), interpolation=cv2.INTER_LINEAR)
n, lab, st, _ = cv2.connectedComponentsWithStats((alfa > 127).astype(np.uint8))
k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); alfa = np.where(lab == k, 255, 0).astype(np.uint8)
guia = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
fino = cv2.ximgproc.guidedFilter(guia, alfa, 5, 1e-3)
miolo = cv2.erode(alfa, np.ones((15, 15), np.uint8))
fino = np.maximum(fino, miolo)
cv2.imwrite(SAIDA, fino)
# prévia: recorte sobre creme (cor das letras) para conferir o cabelo
creme = np.zeros_like(im); creme[:] = (218, 231, 239)
a = fino[..., None] / 255.0
cv2.imwrite(PREV, cv2.resize((im * a + creme * (1 - a)).astype(np.uint8), (W // 2, H // 2)))
print("ok")
