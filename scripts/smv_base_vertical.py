# Propósito: vídeo da academia SMV360° (Novembro Azul) — base vertical 1080x1920 para Reels a partir do vídeo
# já editado (SMV/lv_0_20261116131318.mp4, 1920x1440 4:3, 67,6 s, com música). Cada plano recebe um recorte 9:16
# fixo no ponto de interesse (saliência calculada + correções conferidas à mão), sem mexer na cor original.
# Acrescenta 3 s no fim (fundo escuro) para a logo animada. Áudio original + cauda em silêncio com fade.
# Saída: SMV/edicao/midia/base.mp4
# Uso (da raiz): py -3.12 scripts/smv_base_vertical.py
import json
import os
import subprocess

import cv2
import numpy as np

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V = os.path.join(RAIZ, "SMV", "lv_0_20261116131318.mp4")
ED = os.path.join(RAIZ, "SMV", "edicao")
SW, SH, FPS = 1920, 1440, 30
OW, OH = 1080, 1920
CW = int(SH * 9 / 16)                    # 810 px de largura no original
EXTRA = 3.0
# correções conferidas na prévia (centro x relativo 0..1)
AJUSTE = {4.9: 0.62, 10.0: 0.45, 14.067: 0.58, 16.267: 0.45, 22.933: 0.60, 28.7: 0.40, 38.933: 0.60, 64.3: 0.27}

planos = json.load(open(os.path.join(ED, "planos.json"), encoding="utf-8"))
for p in planos:
    for t, cx in AJUSTE.items():
        if abs(p["ini"] - t) < 0.05:
            p["cx"] = cx
json.dump(planos, open(os.path.join(ED, "planos.json"), "w", encoding="utf-8"), indent=1)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", V],
                           capture_output=True, text=True).stdout)
total = dur + EXTRA
os.makedirs(os.path.join(ED, "midia"), exist_ok=True)
saida = os.path.join(ED, "midia", "base.mp4")
enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                        "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-i", V,
                        "-filter_complex", f"[1:a]apad=whole_dur={total:.3f},afade=t=out:st={dur - 1.2:.3f}:d=1.6[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", saida], stdin=subprocess.PIPE)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", V, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
n = SW * SH * 3
i, ult = 0, None
while True:
    b = dec.stdout.read(n)
    if len(b) < n:
        break
    q = np.frombuffer(b, np.uint8).reshape(SH, SW, 3)
    t = i / FPS
    p = next((p for p in planos if p["ini"] <= t < p["fim"]), planos[-1])
    x0 = int(round(p["cx"] * SW - CW / 2)); x0 = max(0, min(SW - CW, x0))
    f = cv2.resize(q[:, x0:x0 + CW], (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    enc.stdin.write(f.tobytes()); ult = f; i += 1
preto = np.zeros((OH, OW, 3), np.uint8)
for _ in range(int(EXTRA * FPS)):
    enc.stdin.write(preto.tobytes())
enc.stdin.close(); enc.wait()
print("base", f"{total:.2f}s", i, "quadros")
