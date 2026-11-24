# Propósito: versão vertical (1080x1920, 9:16) do vídeo de feed v2, com os mesmos planos e o mesmo áudio.
# Como a gravação é 640x360, cada plano vira um quadro quadrado 1080x1080 (ampliação 3x) enquadrado no
# assunto do plano, sobre o próprio vídeo desfocado e escurecido preenchendo em cima e embaixo.
# Uso: python edl_vertical.py <video_culto> <projeto_16x9> <projeto_vertical>
import json
import os
import subprocess
import sys

FONTE, P169, PV = sys.argv[1], sys.argv[2], sys.argv[3]
MID = os.path.join(PV, "midia")
os.makedirs(MID, exist_ok=True)
edl = json.load(open(os.path.join(P169, "edl.json")))
W, H, Q, YQ = 1080, 1920, 1080, 420          # quadro quadrado de 1080 começando em y=420

# centro horizontal do assunto em cada plano (fração da largura). Pregador ~0,58; padrão 0,5.
CX = {1046.5: 0.50, 3354.3: 0.55, 1104.2: 0.50, 3218.4: 0.62, 3374.4: 0.35, 1026.4: 0.62,
      3498.2: 0.45, 3270.3: 0.50, 3186.4: 0.62, 1138.3: 0.50, 3246.3: 0.45, 3574.3: 0.50,
      930.4: 0.45, 1066.4: 0.62, 3326.3: 0.55, 3490.3: 0.55, 1080.4: 0.45, 210.4: 0.42,
      660.3: 0.55, 3318.5: 0.62}
GRADE = ("eq=contrast=1.10:saturation=0.95:gamma=0.97,"
         "colorbalance=rs=-0.04:bs=0.05:rh=0.04:bh=-0.03")
PB = "hue=s=0,eq=contrast=1.22:brightness=-0.02"


def ff(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])


lista = []
for i, (ts, dur, src, tipo) in enumerate(edl["planos"]):
    cx = 0.52 if tipo == "sinc" else CX.get(round(src, 1), 0.5)   # pregador: centro do palco
    cor = PB if tipo == "pb" else GRADE
    x = f"'max(0,min(iw-ih,iw*{cx}-ih/2))'"        # quadrado centrado no assunto, sem sair da imagem
    vf = (f"{cor},split=2[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,"
          f"eq=brightness=-0.22:saturation=0.6[bg];"
          f"[b]crop=ih:ih:{x}:0,scale={Q}:{Q}:flags=lanczos,unsharp=5:5:0.5[fg];"
          f"[bg][fg]overlay=0:{YQ},vignette=angle=PI/5,fps=30,format=yuv420p")
    nome = os.path.join(MID, f"p{i:02d}.mp4")
    ff(["-ss", f"{src:.3f}", "-i", FONTE, "-t", f"{dur:.3f}", "-an", "-filter_complex", vf,
        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", "30", nome])
    lista.append(f"file '{nome}'")
open(os.path.join(MID, "lista.txt"), "w", encoding="utf-8").write("\n".join(lista))
ff(["-f", "concat", "-safe", "0", "-i", os.path.join(MID, "lista.txt"), "-c", "copy", os.path.join(MID, "video_mudo.mp4")])
# mesmo áudio (voz + louvor com sidechain, -14 LUFS) da versão 16:9
ff(["-i", os.path.join(MID, "video_mudo.mp4"), "-i", os.path.join(P169, "midia", "base.mp4"),
    "-map", "0:v", "-map", "1:a", "-t", str(edl["total"]), "-c", "copy", os.path.join(MID, "base.mp4")])
print(len(edl["planos"]), "planos verticais; base pronta")
