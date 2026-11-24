# Propósito: montar a base do vídeo de feed "Ceia do Senhor" (Presb. Daniel) no mesmo padrão aprovado do v2:
# abertura P&B com flashes, cortes rápidos, voz por cima de b-roll da Ceia e do louvor, cor cinematográfica.
# Música: "A morte vencestes" (cantada na própria Ceia), em dois trechos sem fala, abaixando sob a voz.
# Pão e cálice (B e C) usam o áudio ao vivo, que já tem a música por baixo, então a cama sai nesses trechos.
# Gera midia/base.mp4 e edl.json (planos com recorte 16:9 e quadrado vertical por plano).
# Uso: python edl_ceia.py <video_culto> <pasta_projeto>
import json
import os
import subprocess
import sys

FONTE, PROJ = sys.argv[1], sys.argv[2]
MID = os.path.join(PROJ, "midia")
os.makedirs(MID, exist_ok=True)
W, H, FPS = 1280, 720, 30
TOTAL = 66.5

# falas: (origem no culto, duração, início no vídeo final). Pontos medidos nas pausas da voz.
A = (4233.70, 12.30, 5.00)     # 1:10:33 "é um lembrete constante ... para nos dar redenção"
B = (5090.95, 14.75, 19.80)    # 1:24:51 pão (ao vivo, com música)
C = (5173.25, 13.40, 34.55)    # 1:26:13 cálice (ao vivo, com música)
D1 = (4419.85, 2.70, 49.00)    # 1:13:39 "Ele foi aquele que me substituiu"
D2 = (4424.92, 7.08, 51.75)    # 1:13:44 "Jesus me substituiu ... pra glória dele" (sem o "Fala assim")
CAMA1 = (5036.0, 0.0, 20.3)    # 1:23:56 "A morte vencestes" (cantado, sem fala) -> 0 a 20,3 s
CAMA2 = (5138.6, 47.6, TOTAL)  # 1:25:38 "O céu te adora ... Tu és inigualável" -> 47,6 s até o fim
# v2 do final: o som ao vivo do cálice ganha 0,8 s de cauda (só música) e cruza com a cama em 1,2 s;
# depois de "pra glória dele" entra a vibração da igreja (1:13:52) em vez de cortar seco a voz.
C_AUDIO = (C[0], C[1] + 0.8, C[2])
APLAUSO = (4432.0, 2.6, D2[2] + D2[1])

# recortes do pregador nos planos 1:10–1:14 (tira a irmã de branco sentada na frente)
CORTE_DANIEL = "crop=352:198:95:4,"
QV_DANIEL = [210, 135, 0]           # quadrado (lado, x, y) em pixels da origem 640x360 para o vertical

P = []   # (início, duração, origem, tipo, recorte_16x9, quadrado_vertical ou cx)
t = 0.0
for s in [4936.5, 4954.6, 5096.0, 5112.8, 4958.6, 5052.6, 5178.0, 5064.8]:   # abertura: flashes P&B
    P.append((t, 0.4, s, "pb", "", 0.5)); t += 0.4
P.append((t, A[2] - t, 4938.2, "cor", "", 0.6)); t = A[2]


def bloco(fala, partes, corte="", qv=0.47):
    """partes: (duração, 'sinc' ou origem do b-roll, cx do vertical para b-roll)."""
    origem, _, t0 = fala
    global t
    for dur, src, cx in partes:
        if src == "sinc":
            P.append((t, dur, origem + (t - t0), "sinc", corte, qv))
        else:
            P.append((t, dur, src, "cor", "", cx))
        t += dur


bloco(A, [(2.0, "sinc", 0), (1.8, 4954.3, 0.55), (1.6, 5052.3, 0.40), (2.2, "sinc", 0),
          (1.8, 3218.4, 0.62), (1.6, 5112.5, 0.45), (1.3, "sinc", 0)], CORTE_DANIEL, QV_DANIEL)
for s, d, cx in [(5058.2, 1.3, 0.45), (4958.3, 1.2, 0.50)]:                  # respiro musical
    P.append((t, d, s, "cor", "", cx)); t += d
bloco(B, [(2.4, "sinc", 0), (1.6, 4962.3, 0.45), (3.1, "sinc", 0), (1.7, 3246.3, 0.45),
          (2.3, "sinc", 0), (1.6, 5296.3, 0.40), (2.05, "sinc", 0)])
bloco(C, [(2.15, "sinc", 0), (1.5, 4936.2, 0.60), (2.2, "sinc", 0), (1.5, 5304.3, 0.45),
          (2.1, "sinc", 0), (1.7, 3354.3, 0.55), (2.25, "sinc", 0)])
P.append((t, D1[2] - t, 5288.3, "cor", "", 0.40)); t = D1[2]
bloco(D1, [(2.75, "sinc", 0)], CORTE_DANIEL, QV_DANIEL)
bloco(D2, [(1.65, 3186.4, 0.62), (2.2, "sinc", 0), (1.9, 3374.4, 0.35), (1.33, "sinc", 0)],
      CORTE_DANIEL, QV_DANIEL)
for s, d, cx in [(3490.3, 2.0, 0.55), (3270.3, 1.77, 0.50), (3318.5, TOTAL - t - 3.77, 0.62)]:   # encerramento
    P.append((t, d, s, "cor", "", cx)); t += d
assert abs(t - TOTAL) < 0.05, t

GRADE = ("eq=contrast=1.10:saturation=0.95:gamma=0.97,"
         "colorbalance=rs=-0.04:bs=0.05:rh=0.04:bh=-0.03,vignette=angle=PI/5")
PB = "hue=s=0,eq=contrast=1.22:brightness=-0.02,vignette=angle=PI/4"


def ff(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])


lista = []
for i, (ts, dur, src, tipo, corte, _) in enumerate(P):
    nome = os.path.join(MID, f"p{i:02d}.mp4")
    cor = PB if tipo == "pb" else GRADE
    vf = f"{corte}scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4,{cor},fps={FPS},format=yuv420p"
    ff(["-ss", f"{src:.3f}", "-i", FONTE, "-t", f"{dur:.3f}", "-an", "-vf", vf,
        "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-r", str(FPS), nome])
    lista.append(f"file '{nome}'")
with open(os.path.join(MID, "lista.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lista))
ff(["-f", "concat", "-safe", "0", "-i", os.path.join(MID, "lista.txt"), "-c", "copy",
    os.path.join(MID, "video_mudo.mp4")])

# áudio
voz = ("highpass=f=90,afftdn=nr=8:nf=-40,equalizer=f=3000:t=q:w=1:g=2,"
       "acompressor=threshold=0.1:ratio=3:attack=10:release=200,loudnorm=I=-16:TP=-2:LRA=7")
aovivo = "highpass=f=70,acompressor=threshold=0.15:ratio=2:attack=15:release=250,loudnorm=I=-15.5:TP=-2:LRA=8"


def ms(x):
    return int(round(x * 1000))


def trecho(idx, fala, cadeia, fade, rot, fade_out=None):
    _, dur, t0 = fala
    fo = fade_out or fade
    return (f"[{idx}:a]atrim=0:{dur},asetpts=PTS-STARTPTS,{cadeia},afade=t=in:d={fade}:curve=qsin,"
            f"afade=t=out:st={dur - fo}:d={fo}:curve=qsin,adelay={ms(t0)}|{ms(t0)}[{rot}];")


fc = (trecho(1, A, voz, 0.05, "va") + trecho(4, D1, voz, 0.04, "vd1") + trecho(5, D2, voz, 0.04, "vd2")
      + trecho(2, B, aovivo, 0.30, "lb") + trecho(3, C_AUDIO, aovivo, 0.30, "lc", 1.2)
      + trecho(8, APLAUSO, "highpass=f=70,loudnorm=I=-20:TP=-4", 0.05, "ap", 1.8)
      + f"[va][vd1][vd2]amix=inputs=3:normalize=0,apad=whole_dur={TOTAL}[vozes];"
      + "[vozes]asplit=2[vz][chave];"
      + f"[lb][lc][ap]amix=inputs=3:normalize=0,apad=whole_dur={TOTAL}[vivo];"
      + f"[6:a]atrim=0:{CAMA1[2] - CAMA1[1]},asetpts=PTS-STARTPTS,loudnorm=I=-17:TP=-2,volume=0.9,"
      + f"afade=t=in:d=0.4,afade=t=out:st={CAMA1[2] - CAMA1[1] - 0.7}:d=0.7[m1];"
      + f"[7:a]atrim=0:{CAMA2[2] - CAMA2[1]},asetpts=PTS-STARTPTS,loudnorm=I=-17:TP=-2,volume=0.9,"
      + f"afade=t=in:d=1.2:curve=qsin,afade=t=out:st={CAMA2[2] - CAMA2[1] - 2.5}:d=2.5,"
      + f"adelay={ms(CAMA2[1])}|{ms(CAMA2[1])}[m2];"
      + f"[m1][m2]amix=inputs=2:normalize=0,apad=whole_dur={TOTAL}[mus];"
      + "[mus][chave]sidechaincompress=threshold=0.015:ratio=12:attack=40:release=700:makeup=1[cama];"
      + "[vz][cama][vivo]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]")
entradas = ["-i", os.path.join(MID, "video_mudo.mp4")]
for fala in (A, B, C_AUDIO, D1, D2):
    entradas += ["-ss", str(fala[0]), "-t", str(fala[1] + 0.5), "-i", FONTE]
for cama in (CAMA1, CAMA2):
    entradas += ["-ss", str(cama[0]), "-t", str(cama[2] - cama[1] + 1), "-i", FONTE]
entradas += ["-ss", str(APLAUSO[0]), "-t", str(APLAUSO[1] + 0.5), "-i", FONTE]
ff(entradas + ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", str(TOTAL),
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", os.path.join(MID, "base.mp4")])
json.dump({"planos": P, "total": TOTAL, "falas": {"A": A, "B": B, "C": C, "D1": D1, "D2": D2}},
          open(os.path.join(PROJ, "edl.json"), "w"), indent=1)
print(len(P), "planos; base pronta")
