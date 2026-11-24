# Propósito: versão vertical (1080x1920) do vídeo "Ceia do Senhor", com os mesmos planos e o mesmo áudio do 16:9.
# Cada plano vira um quadro quadrado 1080x1080 sobre o próprio vídeo desfocado. O enquadramento vem do edl.json:
# número = centro horizontal (fração da largura, quadrado da altura inteira); lista [lado, x, y] = quadrado fixo
# em pixels da origem 640x360 (usado no pregador para tirar a irmã de branco sentada na frente).
# Uso: python edl_vertical_ceia.py <video_culto> <projeto_16x9> <projeto_vertical>
import json
import os
import subprocess
import sys

FONTE, P169, PV = sys.argv[1], sys.argv[2], sys.argv[3]
MID = os.path.join(PV, "midia")
os.makedirs(MID, exist_ok=True)
edl = json.load(open(os.path.join(P169, "edl.json")))
W, H, Q, YQ = 1080, 1920, 1080, 420
GRADE = "eq=contrast=1.10:saturation=0.95:gamma=0.97,colorbalance=rs=-0.04:bs=0.05:rh=0.04:bh=-0.03"
PB = "hue=s=0,eq=contrast=1.22:brightness=-0.02"


def ff(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])


lista = []
for i, (ts, dur, src, tipo, _, qv) in enumerate(edl["planos"]):
    cor = PB if tipo == "pb" else GRADE
    if isinstance(qv, list):
        lado, x, y = qv
        quadro = f"crop={lado}:{lado}:{x}:{y}"
    else:
        quadro = f"crop=ih:ih:'max(0,min(iw-ih,iw*{qv}-ih/2))':0"
    vf = (f"{cor},split=2[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,"
          f"eq=brightness=-0.22:saturation=0.6[bg];"
          f"[b]{quadro},scale={Q}:{Q}:flags=lanczos,unsharp=5:5:0.5[fg];"
          f"[bg][fg]overlay=0:{YQ},vignette=angle=PI/5,fps=30,format=yuv420p")
    nome = os.path.join(MID, f"p{i:02d}.mp4")
    ff(["-ss", f"{src:.3f}", "-i", FONTE, "-t", f"{dur:.3f}", "-an", "-filter_complex", vf,
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "30", nome])
    lista.append(f"file '{nome}'")
open(os.path.join(MID, "lista.txt"), "w", encoding="utf-8").write("\n".join(lista))
ff(["-f", "concat", "-safe", "0", "-i", os.path.join(MID, "lista.txt"), "-c", "copy", os.path.join(MID, "video_mudo.mp4")])
ff(["-i", os.path.join(MID, "video_mudo.mp4"), "-i", os.path.join(P169, "midia", "base.mp4"),
    "-map", "0:v", "-map", "1:a", "-t", str(edl["total"]), "-c", "copy", os.path.join(MID, "base.mp4")])
print(len(edl["planos"]), "planos verticais; base pronta")
