# Propósito: montar a base do vídeo de feed v2 no padrão das referências do Instagram (base/videos inst):
# cortes rápidos (1,5–2,5 s), abertura em P&B com flashes, voz do pregador por cima de imagens do louvor
# (b-roll) com a música da igreja por baixo (abaixando quando ele fala), tela cheia 16:9 e cor cinematográfica.
# Gera midia/base.mp4 (vídeo + áudio mixado) e edl.json (lista de planos, usada depois no HyperFrames).
# Uso: python edl_feed2.py <video_culto> <pasta_projeto>
import json
import os
import subprocess
import sys

FONTE, PROJ = sys.argv[1], sys.argv[2]
MID = os.path.join(PROJ, "midia")
os.makedirs(MID, exist_ok=True)
W, H, FPS = 1280, 720, 30

VOZ_A, VOZ_A_DUR = 6191.7, 22.3     # 1:43:12 "o maior problema da humanidade ... é espiritual"
VOZ_B, VOZ_B_DUR = 7045.7, 23.3     # 1:57:26 "a cruz estava no centro ... propósito de salvação"
T_A, T_B = 5.0, 32.0                 # onde cada fala entra no vídeo final
MUSICA = 3300.0                      # 0:55:00 louvor (cama musical contínua)
TOTAL = 63.0

# planos: (início_saida, duração, origem, tipo) — tipo: "pb" (preto e branco), "cor", "sincA"/"sincB"
# (pregador sincronizado com a própria fala: origem = tempo da fala correspondente)
P = []
t = 0.0
for s in [3186, 1104, 3374, 3270, 1026, 3286, 3218, 3354]:          # abertura: flashes P&B
    P.append((t, 0.4, s + 1.0, "pb")); t += 0.4
P.append((t, T_A - t, 3318.5, "cor"))                               # cantora, mão levantada

def bloco_voz(t0, origem_voz, partes):
    out = []
    t = t0
    for dur, tipo, src in partes:
        if tipo == "sinc":
            out.append((t, dur, origem_voz + (t - t0), "sinc"))
        else:
            out.append((t, dur, src, "cor"))
        t += dur
    return out, t

pa, fim_a = bloco_voz(T_A, VOZ_A, [
    (2.6, "sinc", None), (2.0, "b", 1046.5), (1.8, "b", 3354.3), (2.6, "sinc", None),
    (1.8, "b", 1104.2), (1.8, "b", 3218.4), (2.8, "sinc", None), (1.6, "b", 3374.4),
    (1.6, "b", 1026.4), (3.7, "sinc", None)])
P += pa
t = fim_a                                                            # respiro musical
for s, d in [(3498.2, 1.6), (3270.3, 1.5), (3186.4, 1.6)]:
    P.append((t, d, s, "cor")); t += d
pb, fim_b = bloco_voz(T_B, VOZ_B, [
    (2.6, "sinc", None), (1.8, "b", 1138.3), (1.8, "b", 3246.3), (2.8, "sinc", None),
    (1.8, "b", 3574.3), (1.8, "b", 930.4), (2.6, "sinc", None), (1.8, "b", 1066.4),
    (1.8, "b", 3326.3), (4.5, "sinc", None)])
P += pb
t = fim_b                                                            # encerramento com o louvor
for s, d in [(3490.3, 2.0), (1080.4, 1.8), (210.4, 1.8), (660.3, TOTAL - t - 5.6)]:
    P.append((t, d, s, "cor")); t += d
assert abs(t - TOTAL) < 0.05, t

GRADE = ("eq=contrast=1.10:saturation=0.95:gamma=0.97,"
         "colorbalance=rs=-0.04:bs=0.05:rh=0.04:bh=-0.03,vignette=angle=PI/5")
PB = "hue=s=0,eq=contrast=1.22:brightness=-0.02,vignette=angle=PI/4"


def ff(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])


lista = []
for i, (ts, dur, src, tipo) in enumerate(P):
    nome = os.path.join(MID, f"p{i:02d}.mp4")
    cor = PB if tipo == "pb" else GRADE
    vf = f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4,{cor},fps={FPS},format=yuv420p"
    ff(["-ss", f"{src:.3f}", "-i", FONTE, "-t", f"{dur:.3f}", "-an", "-vf", vf,
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS), nome])
    lista.append(f"file '{nome}'")
with open(os.path.join(MID, "lista.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lista))
ff(["-f", "concat", "-safe", "0", "-i", os.path.join(MID, "lista.txt"), "-c", "copy",
    os.path.join(MID, "video_mudo.mp4")])

# áudio: voz (tratada) por cima; louvor como cama que abaixa sozinho quando há voz (sidechain)
voz = ("highpass=f=90,afftdn=nr=8:nf=-40,equalizer=f=3000:t=q:w=1:g=2,"
       "acompressor=threshold=0.1:ratio=3:attack=10:release=200,loudnorm=I=-16:TP=-2:LRA=7")
fc = (
    f"[1:a]atrim=0:{VOZ_A_DUR},asetpts=PTS-STARTPTS,{voz},adelay={int(T_A*1000)}|{int(T_A*1000)}[va];"
    f"[2:a]atrim=0:{VOZ_B_DUR},asetpts=PTS-STARTPTS,{voz},adelay={int(T_B*1000)}|{int(T_B*1000)}[vb];"
    f"[va][vb]amix=inputs=2:normalize=0,apad=whole_dur={TOTAL}[vozes];"
    f"[vozes]asplit=2[vz][chave];"
    f"[3:a]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-17:TP=-2,volume=0.9,"
    f"afade=t=in:st=0:d=0.4,afade=t=out:st={TOTAL - 2.5}:d=2.5[mus];"
    f"[mus][chave]sidechaincompress=threshold=0.015:ratio=12:attack=40:release=700:makeup=1[cama];"
    f"[vz][cama]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]"
)
ff(["-i", os.path.join(MID, "video_mudo.mp4"),
    "-ss", str(VOZ_A), "-t", str(VOZ_A_DUR + 0.5), "-i", FONTE,
    "-ss", str(VOZ_B), "-t", str(VOZ_B_DUR + 0.5), "-i", FONTE,
    "-ss", str(MUSICA), "-t", str(TOTAL + 1), "-i", FONTE,
    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", str(TOTAL),
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", os.path.join(MID, "base.mp4")])
json.dump({"planos": P, "T_A": T_A, "T_B": T_B, "total": TOTAL}, open(os.path.join(PROJ, "edl.json"), "w"), indent=1)
print(len(P), "planos; base pronta")
