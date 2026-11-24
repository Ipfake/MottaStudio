# Propósito: recortar a pessoa de uma foto com OpenCV GrabCut (sem modelo de IA para baixar)
# e salvar a máscara em PNG (branco = pessoa). Uso: python recorte.py <foto> <saida_mascara.png> x0 y0 x1 y1
# x0..y1 = retângulo aproximado da pessoa, em frações (0 a 1) da largura/altura da foto.
import sys

import cv2
import numpy as np

foto, saida = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(float, sys.argv[3:7])
img = cv2.imdecode(np.fromfile(foto, dtype=np.uint8), cv2.IMREAD_COLOR)
h, w = img.shape[:2]
esc = 900 / max(h, w)                       # trabalha reduzido (mais rápido), depois amplia a máscara
peq = cv2.resize(img, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
ph, pw = peq.shape[:2]
ret = (int(x0 * pw), int(y0 * ph), int((x1 - x0) * pw), int((y1 - y0) * ph))
mask = np.zeros((ph, pw), np.uint8)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(peq, mask, ret, bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
m = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
# limpa ruído e mantém só o maior componente (a pessoa)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
if n > 1:
    maior = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    m = np.where(lab == maior, 255, 0).astype(np.uint8)
m = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)
m = cv2.GaussianBlur(m, (0, 0), 1.5)        # borda suave
cv2.imencode(".png", m)[1].tofile(saida)
print(saida, "ok", f"{(m > 127).mean():.0%} da foto")
