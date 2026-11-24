# Propósito: melhorar fotos comprimidas pelo WhatsApp só com filtros (OpenCV, sem IA):
# amplia 2x (Lanczos), remove blocos/ruído de compressão (Non-Local Means), recupera
# contraste local (CLAHE suave) e devolve nitidez (unsharp mask em duas escalas).
# Uso: python melhorar_fotos.py <pasta_origem> <pasta_destino>  (mantém as subpastas)
import os
import sys

import cv2
import numpy as np

ORIG, DEST = sys.argv[1], sys.argv[2]


def melhorar(img):
    h, w = img.shape[:2]
    # 1) remove artefatos de JPEG na resolução original (mais eficaz antes de ampliar)
    # (força baixa: mais que isso deixa cabelo e textura com aspecto de pintura)
    img = cv2.fastNlMeansDenoisingColored(img, None, h=3, hColor=3, templateWindowSize=7, searchWindowSize=21)
    # 2) amplia 2x
    img = cv2.resize(img, (w * 2, h * 2), interpolation=cv2.INTER_LANCZOS4)
    # 3) contraste local suave no canal de luminância
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(8, 8)).apply(l)
    img = cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)
    # 4) nitidez: detalhe fino + médio, protegendo áreas lisas (pele, fundo) do realce de ruído
    f = img.astype(np.float32)
    fino = f - cv2.GaussianBlur(f, (0, 0), 1.2)
    medio = f - cv2.GaussianBlur(f, (0, 0), 3.5)
    bordas = cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 40, 110)
    peso = cv2.GaussianBlur(cv2.dilate(bordas, np.ones((5, 5), np.uint8)).astype(np.float32) / 255, (0, 0), 3)
    peso = 0.35 + 0.65 * peso[..., None]
    f = f + (0.75 * fino + 0.3 * medio) * peso
    return np.clip(f, 0, 255).astype(np.uint8)


n = 0
for raiz, _, arqs in os.walk(ORIG):
    for a in arqs:
        if not a.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        src = os.path.join(raiz, a)
        dst = os.path.join(DEST, os.path.relpath(src, ORIG))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        img = cv2.imdecode(np.fromfile(src, dtype=np.uint8), cv2.IMREAD_COLOR)
        out = melhorar(img)
        cv2.imencode(".jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 96])[1].tofile(os.path.splitext(dst)[0] + ".jpg")
        n += 1
        print(os.path.relpath(src, ORIG), img.shape[1], "x", img.shape[0], "->", out.shape[1], "x", out.shape[0])
print(n, "fotos")
