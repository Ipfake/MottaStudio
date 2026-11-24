# Propósito: emendar vários trechos de um culto num único arquivo de trabalho (fala_src.mp4) para o corte_culto_louvor.py.
#  - imagem: corte seco; áudio: cruzamento curto (acrossfade qsin) para a música ao vivo não "pular" na emenda;
#  - cada trecho (menos o último) perde XF s de imagem no fim, para a imagem do trecho seguinte entrar junto com o áudio dele;
#  - imprime onde cada trecho começa na linha do tempo emendada (para converter os tempos da transcrição).
# Uso (da raiz): py -3.12 scripts/emendar_trechos.py <json do corte> <pasta_saida>
#   O JSON precisa de "video" e "trechos": [[ini, fim], ...] em segundos do vídeo original.
import json
import os
import subprocess
import sys

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CFG = json.load(open(sys.argv[1], encoding="utf-8"))
MID = os.path.join(sys.argv[2], CFG["id"], "midia"); os.makedirs(MID, exist_ok=True)
V = os.path.join(RAIZ, CFG["video"])
XF = CFG.get("cruzamento", 0.3)
tr = CFG["trechos"]

ent, fv, fa = [], [], []
for k, (a, b) in enumerate(tr):
    ent += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", V]
    dv = (b - a) - (XF if k < len(tr) - 1 else 0)
    fv.append(f"[{k}:v]trim=0:{dv:.3f},setpts=PTS-STARTPTS,fps=30[v{k}]")
    fa.append(f"[{k}:a]aresample=48000,asetpts=PTS-STARTPTS[a{k}]")
cad, ult = [], "a0"
for k in range(1, len(tr)):
    cad.append(f"[{ult}][a{k}]acrossfade=d={XF}:c1=qsin:c2=qsin[x{k}]"); ult = f"x{k}"
fc = ";".join(fv + fa + cad + ["".join(f"[v{k}]" for k in range(len(tr))) + f"concat=n={len(tr)}:v=1:a=0[v]"])
saida = os.path.join(MID, "fala_src.mov")
r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + ent +
                   ["-filter_complex", fc, "-map", "[v]", "-map", f"[{ult}]", "-c:v", "libx264", "-crf", "14", "-preset", "fast",
                    "-c:a", "pcm_s16le", saida], capture_output=True, text=True, encoding="utf-8", errors="replace")
if r.returncode:
    raise SystemExit(r.stderr[-1500:])
os.replace(saida, saida.replace(".mov", ".mp4"))
pos, t = [], 0.0
for k, (a, b) in enumerate(tr):
    pos.append(round(t, 3)); t += (b - a) - (XF if k < len(tr) - 1 else 0)
print(json.dumps({"inicio_de_cada_trecho": pos, "duracao": round(t, 3)}))
