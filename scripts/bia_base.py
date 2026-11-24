# Propósito: base dos vídeos da Dra. Bia (perfil bia) a partir do JSON do corte.
#  1. fala_src.mp4: emenda os "trechos" com FUSÃO (xfade + acrossfade, mesmo enquadramento) e pausa congelada (pad_fim)
#     — aprovado pelo Matheus em 19/11 (emenda suave, sem respiração);
#  2. planos de zoom: alterna 1,0 / zoom2 nos fins de pausa reais, a cada 4,5–9 s, nunca perto de uma fusão;
#  3. base_v2.mp4: recorte 9:16 no rosto (estilo.recorte) com o zoom variável por tempo + cor do perfil;
#  4. audio_v2.wav: voz -16 LUFS + trilha própria (trilha_pad.py) dif_db abaixo, abaixamento leve, final -14 LUFS;
#     sem trilha quando "musica" não é um objeto (ex.: "nenhuma", bia02 23/11): só a voz em -14 LUFS.
# Uso (da raiz): py -3.12 scripts/bia_base.py <json do corte> <pasta do projeto em motion> [--so-audio]
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CFG_P = sys.argv[1]
CFG = json.load(open(CFG_P, encoding="utf-8"))
MID = os.path.join(sys.argv[2], CFG["id"], "midia")
os.makedirs(MID, exist_ok=True)
V = os.path.join(RAIZ, CFG["video"])
TR = CFG["trechos"]
EM = CFG.get("emenda", {})
X = EM.get("dur", 0.25)
PAD = EM.get("pad_fim", [0.0] * (len(TR) - 1))
EST = CFG["estilo"]
RC = EST["recorte"]
Z2 = RC.get("zoom_alternado", [1.0, 1.12])[1]
SO_AUDIO = "--so-audio" in sys.argv


def rodar(cmd, nome):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(f"[{nome}] " + r.stderr[-2000:])
    return r.stderr


# ---------- 1. fala_src com fusões ----------
src = os.path.join(MID, "fala_src.mp4")
ini_trecho, t = [], 0.0
for k, (a, b) in enumerate(TR):
    ini_trecho.append(round(t, 3))
    t += (b - a) + (PAD[k] if k < len(TR) - 1 else 0) - (X if k < len(TR) - 1 else 0)
DUR = round(t, 3)
fusoes = [round(ini_trecho[k], 3) for k in range(1, len(TR))]  # início de cada fusão (fim = +X)
if not SO_AUDIO:
    ent, fv, fa = [], [], []
    for k, (a, b) in enumerate(TR):
        ent += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", V]
        p = PAD[k] if k < len(TR) - 1 else 0
        fv.append(f"[{k}:v]fps=30,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={p},format=yuv420p,settb=1/30[v{k}]")
        fa.append(f"[{k}:a]aresample=48000,asetpts=PTS-STARTPTS,apad=pad_dur={p}[a{k}]")
    cad, uv, ua, acum = [], "v0", "a0", 0.0
    for k in range(1, len(TR)):
        acum = ini_trecho[k]
        cad.append(f"[{uv}][v{k}]xfade=transition=fade:duration={X}:offset={acum:.3f}[xv{k}]")
        cad.append(f"[{ua}][a{k}]acrossfade=d={X}:c1=qsin:c2=nofade[xa{k}]")
        uv, ua = f"xv{k}", f"xa{k}"
    fc = os.path.join(MID, "fc_fala.txt")
    open(fc, "w", encoding="utf-8").write(";\n".join(fv + fa + cad))
    rodar(["ffmpeg", "-hide_banner", "-y"] + ent + ["-/filter_complex", fc, "-map", f"[{uv}]", "-map", f"[{ua}]",
           "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", src.replace(".mp4", ".mov")], "fala")
    os.replace(src.replace(".mp4", ".mov"), src)
print(json.dumps({"fala_src": src, "duracao": DUR, "fusoes": fusoes}), flush=True)

# ---------- 2. planos de zoom nos fins de pausa ----------
err = rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af",
             f"highpass=f=120,lowpass=f=4000,silencedetect=n={EST.get('pausas_db', -35)}dB:d=0.15", "-f", "null", "-"], "pausas")
fins = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
longe = lambda tt: all(abs(tt - f) > 0.8 and abs(tt - (f + X)) > 0.8 for f in fusoes)
# zoom_inicio_min: nenhum zoom antes disso (a saída do gancho já é um movimento; zoom logo depois = "corte seco", 19/11)
Z_MIN = EST.get("zoom_inicio_min", 0.0)
planos, ult, z = [[0.0, 0]], 0.0, 0
for f in fins:
    if f - ult >= 4.5 and f >= Z_MIN and f < DUR - 2 and longe(f):
        z = 1 - z
        planos.append([round(f - 0.05, 2), z])
        ult = f
CFG.setdefault("estilo", {})["planos_zoom"] = planos

# ---------- 3. base de imagem ----------
W, H, X0, Y0 = RC["w"], RC["h"], RC["x"], RC["y"]
fx, fy = X0 + W / 2, Y0 + H * 0.33          # centro do zoom: rosto (1/3 de cima do recorte)
X2, Y2 = round(fx * Z2 - (fx - X0)), round(fy * Z2 - (fy - Y0))
zon = "+".join(f"between(t,{planos[i][0]},{planos[i + 1][0] if i + 1 < len(planos) else 9999})"
               for i in range(len(planos)) if planos[i][1] == 1) or "0"
base = os.path.join(MID, "base_v2.mp4")
if not SO_AUDIO:
    vf = (f"scale=w='trunc(iw*if({zon},{Z2},1)/2)*2':h='trunc(ih*if({zon},{Z2},1)/2)*2':eval=frame,"
          f"crop={W}:{H}:x='if(gt(iw,1100),{X2},{X0})':y='if(gt(iw,1100),{Y2},{Y0})',"
          f"scale=1080:1920:flags=lanczos,{EST['cor']},format=yuv420p")
    fcb = os.path.join(MID, "fc_base.txt")
    open(fcb, "w", encoding="utf-8").write(f"[0:v]{vf}[v]")
    rodar(["ffmpeg", "-hide_banner", "-y", "-i", src, "-/filter_complex", fcb, "-map", "[v]", "-an",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", base.replace(".mp4", "_sem_som.mp4")], "base")

# ---------- 4. áudio: voz -16 LUFS + trilha própria ----------
MU = CFG.get("musica", {})
SEM_TRILHA = not isinstance(MU, dict)
voz = os.path.join(MID, "voz.wav")
rodar(["ffmpeg", "-hide_banner", "-y", "-i", src, "-vn", "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", voz], "voz")
trilha = os.path.join(MID, "trilha.wav")
aud = os.path.join(MID, "audio_v2.wav")
i_tr = ganho = None
if SEM_TRILHA:
    rodar(["ffmpeg", "-hide_banner", "-y", "-i", voz, "-af",
           f"loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st={DUR - 0.6:.2f}:d=0.6,atrim=0:{DUR}", "-ar", "48000", aud], "voz_final")
else:
  rodar(["py", "-3.12", os.path.join(RAIZ, "scripts", "trilha_pad.py"), trilha, str(DUR + 1), str(MU.get("semente", 7))], "trilha")
  med = rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", trilha, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], "medir")
  i_tr = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", med)[-1])
  alvo = -16 - MU.get("dif_db", 13)
  ganho = round(alvo - i_tr, 2)
  aud = os.path.join(MID, "audio_v2.wav")
  fca = os.path.join(MID, "fc_audio.txt")
  open(fca, "w", encoding="utf-8").write(
      f"[1:a]volume={ganho}dB,afade=t=in:d=1.5,afade=t=out:st={DUR - 2.5:.2f}:d=2.5,atrim=0:{DUR}[m];"
      f"[0:a]asplit=2[v1][v2];[m][v2]sidechaincompress=threshold=0.05:ratio=2.5:attack=40:release=400[md];"
      f"[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
  rodar(["ffmpeg", "-hide_banner", "-y", "-i", voz, "-i", trilha, "-/filter_complex", fca, "-map", "[a]", "-ar", "48000", aud], "mix")
if not SO_AUDIO or os.path.exists(base.replace(".mp4", "_sem_som.mp4")):
    rodar(["ffmpeg", "-hide_banner", "-y", "-i", base.replace(".mp4", "_sem_som.mp4"), "-i", aud, "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", base], "mux")

# ---------- tempos e JSON ----------
tempos = {"duracao": DUR, "fusoes": fusoes, "inicio_de_cada_trecho": ini_trecho, "planos_zoom": planos,
          "fins_de_pausa": [round(f, 2) for f in fins], "trilha_I": i_tr, "trilha_ganho_db": ganho}
json.dump(tempos, open(os.path.join(MID, "..", "tempos_v2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
CFG["base"] = {"pasta": MID, "base": base, "audio": aud, "duracao": DUR}
json.dump(CFG, open(CFG_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"base": base, "duracao": DUR, "planos_zoom": len(planos), "trilha_ganho_db": ganho}))
