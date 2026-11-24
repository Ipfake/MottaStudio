# Propósito: recortar pessoas das fotos de membros/pastor (posts de novembro) com OpenCV GrabCut
# guiado por regiões marcadas à mão, sem modelo de IA. Uso: python recorte3.py <pasta_membros> <saida>
import os
import sys

import cv2
import numpy as np

BASE, SAIDA = sys.argv[1], sys.argv[2]
ESPEC = {
    "m_pastor16": (os.path.join("pastor", "WhatsApp Image 2026-11-09 at 16.55.09 (1).jpeg"), {
        "ret": (0.09, 0.10, 0.72, 1.0),
        "fundo": [(0.0, 0.0, 1.0, 0.10), (0.0, 0.0, 0.09, 1.0), (0.72, 0.0, 1.0, 1.0),
                  (0.09, 0.10, 0.42, 0.30), (0.60, 0.10, 0.72, 0.30), (0.09, 0.62, 0.36, 1.0),
                  (0.09, 0.46, 0.24, 0.62)],
        "pessoa": [(0.47, 0.15, 0.57, 0.33), (0.45, 0.45, 0.68, 0.95), (0.13, 0.34, 0.19, 0.39),
                   (0.36, 0.45, 0.42, 0.53)],
    }),
    "m_membro5": (os.path.join("membro", "WhatsApp Image 2026-11-09 at 16.51.39 (1).jpeg"), {
        "ret": (0.08, 0.0, 0.82, 1.0),
        "fundo": [(0.0, 0.0, 0.25, 0.40), (0.25, 0.0, 0.62, 0.26), (0.55, 0.0, 0.62, 0.38),
                  (0.80, 0.0, 1.0, 1.0), (0.0, 0.40, 0.10, 1.0)],
        "pessoa": [(0.33, 0.36, 0.48, 0.48), (0.66, 0.03, 0.76, 0.15), (0.66, 0.20, 0.74, 0.45),
                   (0.25, 0.60, 0.65, 0.95)],
    }),
}

for nome, (arq, e) in ESPEC.items():
    img = cv2.imdecode(np.fromfile(os.path.join(BASE, arq), dtype=np.uint8), cv2.IMREAD_COLOR)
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
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        maior = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        m = np.where(lab == maior, 255, 0).astype(np.uint8)
    m = cv2.GaussianBlur(m, (0, 0), 3)
    m = np.where(m > 140, 255, 0).astype(np.uint8)
    m = cv2.erode(m, np.ones((3, 3), np.uint8))
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    cv2.imencode(".png", m)[1].tofile(os.path.join(SAIDA, nome + ".png"))
    print(nome, f"{(m > 127).mean():.0%}")
