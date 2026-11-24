# Propósito: recortar a pessoa de cada foto com OpenCV GrabCut guiado por regiões marcadas à mão
# (certamente fundo / certamente pessoa), sem modelo de IA. Salva máscaras PNG (branco = pessoa).
# Uso: python recorte2.py <pasta_fotos> <pasta_saida>
import os
import sys

import cv2
import numpy as np

FOTOS, SAIDA = sys.argv[1], sys.argv[2]
# frações (x0, y0, x1, y1) da largura/altura
ESPEC = {
    "m_ronaldo": ("WhatsApp Image 2026-11-09 at 16.55.08 (3).jpeg", {
        "ret": (0.30, 0.02, 0.88, 1.0),
        "fundo": [(0.0, 0.0, 0.30, 1.0), (0.30, 0.0, 0.41, 0.45), (0.62, 0.0, 1.0, 0.44),
                  (0.88, 0.0, 1.0, 1.0)],
        "pessoa": [(0.47, 0.15, 0.58, 0.40), (0.42, 0.55, 0.78, 1.0)],
    }),
    "m_daniel": ("WhatsApp Image 2026-11-09 at 16.51.36.jpeg", {
        "ret": (0.08, 0.0, 1.0, 1.0),
        "fundo": [(0.0, 0.0, 0.38, 0.50), (0.0, 0.0, 0.08, 1.0), (0.87, 0.0, 1.0, 0.42),
                  (0.0, 0.50, 0.10, 1.0), (0.90, 0.42, 1.0, 0.66), (0.10, 0.70, 0.16, 0.92)],
        "pessoa": [(0.50, 0.22, 0.72, 0.60), (0.58, 0.68, 0.95, 1.0), (0.17, 0.78, 0.30, 0.95)],
    }),
    "m_orando": ("WhatsApp Image 2026-11-09 at 16.55.08 (2).jpeg", {
        "ret": (0.12, 0.02, 0.97, 1.0),
        "fundo": [(0.0, 0.0, 0.43, 0.42), (0.74, 0.0, 1.0, 0.45), (0.0, 0.0, 0.12, 1.0),
                  (0.0, 0.0, 1.0, 0.05),
                  (0.97, 0.0, 1.0, 1.0)],
        "pessoa": [(0.50, 0.12, 0.66, 0.40), (0.28, 0.62, 0.88, 1.0)],
    }),
}

for nome, (arq, e) in ESPEC.items():
    img = cv2.imdecode(np.fromfile(os.path.join(FOTOS, arq), dtype=np.uint8), cv2.IMREAD_COLOR)
    h, w = img.shape[:2]
    esc = 1000 / max(h, w)
    peq = cv2.resize(img, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
    ph, pw = peq.shape[:2]

    def px(r):
        return int(r[0] * pw), int(r[1] * ph), int(r[2] * pw), int(r[3] * ph)

    mask = np.full((ph, pw), cv2.GC_BGD, np.uint8)
    x0, y0, x1, y1 = px(e["ret"])
    mask[y0:y1, x0:x1] = cv2.GC_PR_FGD
    for r in e["fundo"]:
        a, b, c, d = px(r)
        mask[b:d, a:c] = cv2.GC_BGD
    for r in e["pessoa"]:
        a, b, c, d = px(r)
        mask[b:d, a:c] = cv2.GC_FGD
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(peq, mask, None, bgd, fgd, 10, cv2.GC_INIT_WITH_MASK)
    m = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    # arredonda o contorno (evita cabeça "quadrada") e recua 1px para não pegar halo do fundo
    m = cv2.GaussianBlur(m, (0, 0), 4)
    m = np.where(m > 140, 255, 0).astype(np.uint8)
    m = cv2.erode(m, np.ones((3, 3), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        maior = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        m = np.where(lab == maior, 255, 0).astype(np.uint8)
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    cv2.imencode(".png", m)[1].tofile(os.path.join(SAIDA, nome + ".png"))
    print(nome, f"{(m > 127).mean():.0%}")
