# Propósito: versão 2 dos Reels no estilo da referência base/videos inst/IMG_4443.MP4, a partir da base já pronta
# (motion/<serie>/<id>/midia/base.mp4, que segue a cabeça e tem a cor clara):
#  - abertura com cortes secos: tira as pausas da abertura (quando a igreja repete) e alterna zoom a cada corte;
#  - no resto, zoom alternado (1.0 / 1.16) nas pausas de frase, no mínimo a cada 4 s;
#  - flash em preto e branco creme na transição da abertura para a fala;
#  - trilha instrumental própria (scripts/trilha_pad.py) por baixo da voz, abaixando sozinha quando ele fala;
#  - grava tempos_v2.json com os tempos já remapeados (abertura + palavras da legenda).
# Uso (da raiz): py -3.12 scripts/cortes_estilo4443.py <pasta_base> <pasta_saida> [ids]
import json
import os
import re
import subprocess
import sys

import cv2
import numpy as np

BASE, SAIDA = sys.argv[1], sys.argv[2]
SO = set(sys.argv[3:])
AQUI = os.path.dirname(os.path.abspath(__file__))
V1 = {c["id"]: c for c in json.load(open(os.path.join(AQUI, "cortes_reforma.json"), encoding="utf-8"))}
V2 = json.load(open(os.path.join(AQUI, "cortes_reforma_v2.json"), encoding="utf-8"))
FPS, W, H = 30, 1080, 1920
ZOOM = (1.0, 1.16)
# trilha: ~7 dB abaixo da voz (o Matheus achou que -15 dB "quase não tem música"); abaixa pouco quando ele fala
MUS_VOL, DUCK_THR, DUCK_RATIO = 0.62, 0.05, 2.5
FONTE = os.path.join(AQUI, "..", "presb_daniel_reforma", "videoplayback.mp4")


def pausas(ini, dur):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(ini), "-t", str(dur), "-i", FONTE, "-vn", "-af",
                        "highpass=f=120,lowpass=f=4000,silencedetect=noise=-30dB:d=0.3", "-f", "null", "-"],
                       capture_output=True, text=True)
    s, out = None, []
    for m in re.finditer(r"silence_(start|end): ([\d.]+)", r.stderr):
        v = float(m.group(2)) + ini
        if m.group(1) == "start":
            s = v
        elif s is not None:
            out.append((s + v) / 2); s = None
    return out


def ler(caminho):
    p = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", caminho, "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def zoom(q, s):
    if s <= 1.001:
        return q
    w, h = int(W / s), int(H / s)
    x0 = (W - w) // 2
    y0 = int((H - h) * 0.22)                 # mantém a cabeça no alto do quadro
    return cv2.resize(q[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_CUBIC)


def pb_creme(q, k):
    """Preto e branco com tom creme; k = 0..1 (início do flash mais estourado)."""
    g = cv2.cvtColor(q, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g = np.clip((g - 0.06) * 1.12, 0, 1) ** 0.95
    esc, cla = np.array([18, 20, 26], np.float32), np.array([214, 233, 247], np.float32)   # BGR (creme)
    out = esc + g[..., None] * (cla - esc)
    out = out * (1 - k) + 255 * k
    return np.clip(out, 0, 255).astype(np.uint8)


for c2 in V2:
    cid = c2["id"]
    if SO and cid not in SO:
        continue
    c1 = V1[cid]
    ini, fim = c1["ini"], c1["fim"]
    pb = os.path.join(BASE, cid)
    t1 = json.load(open(os.path.join(pb, "tempos.json"), encoding="utf-8"))
    dur_base = t1["dur"]
    # trechos mantidos (tempo relativo à base)
    man = [(max(0.0, a - ini), (b - ini) if b is not None else dur_base) for a, b in c2["manter"]]   # nunca antes da base
    novo_ini, acc = [], 0.0
    for a, b in man:
        novo_ini.append(acc); acc += b - a
    dur = acc

    def nt(orig):
        r = orig - ini
        for (a, b), n0 in zip(man, novo_ini):
            if a - 1e-6 <= r <= b + 1e-6:
                return n0 + (r - a)
        # dentro de um trecho cortado: vai para o início do próximo
        for (a, b), n0 in zip(man, novo_ini):
            if r < a:
                return n0
        return dur

    fala = nt(fim)
    # zoom: alterna a cada trecho da abertura; depois, nas pausas (>= 4 s entre trocas)
    trocas = [n0 for n0 in novo_ini[1:]]
    ult = novo_ini[-1]
    for p in pausas(c2["manter"][-1][0], fim - c2["manter"][-1][0]):
        tp = nt(p)
        if tp - ult >= 4.0 and fala - tp > 2.0:
            trocas.append(tp); ult = tp
    trocas = sorted(trocas)
    fl0, fl1 = (nt(c2["flash"][0]), nt(c2["flash"][1])) if c2.get("flash") else (None, None)

    # ---- áudio: voz da base em trechos (com micro-fades) + trilha abaixando sob a voz
    pasta = os.path.join(SAIDA, cid, "midia"); os.makedirs(pasta, exist_ok=True)
    trilha = os.path.join(pasta, "trilha.wav")
    subprocess.run([sys.executable, os.path.join(AQUI, "trilha_pad.py"), trilha, f"{dur + 0.5:.2f}", "7"], check=True)
    partes = []
    for k, (a, b) in enumerate(man):
        partes.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,"
                      f"afade=t=out:st={b - a - 0.015:.3f}:d=0.015[p{k}]")
    fc = ";".join(partes) + ";" + "".join(f"[p{k}]" for k in range(len(man))) + f"concat=n={len(man)}:v=0:a=1[voz];"
    fc += ("[voz]asplit=2[v1][sc];"
           f"[1:a]atrim=0:{dur:.3f},volume={MUS_VOL}[m];"
           f"[m][sc]sidechaincompress=threshold={DUCK_THR}:ratio={DUCK_RATIO}:attack=20:release=500:makeup=1[md];"
           "[v1][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[aud]")
    audio = os.path.join(pasta, "audio_v2.wav")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", os.path.join(pb, "midia", "base.mp4"),
                        "-i", trilha, "-filter_complex", fc, "-map", "[aud]", audio], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])

    # ---- vídeo
    quadros = set()
    mapa = []                                   # índice do quadro da base para cada quadro novo
    for (a, b) in man:
        mapa += list(range(int(round(a * FPS)), int(round(b * FPS))))
    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", audio,
                            "-vf", "eq=contrast=1.05:saturation=1.06,format=yuv420p", "-c:v", "libx264", "-crf", "17",
                            "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest",
                            os.path.join(pasta, "base_v2.mp4")], stdin=subprocess.PIPE)
    alvo = {}
    for j, fi in enumerate(mapa):
        alvo.setdefault(fi, []).append(j)
    buf = {}
    prox = 0
    for fi, q in enumerate(ler(os.path.join(pb, "midia", "base.mp4"))):
        for j in alvo.get(fi, []):
            buf[j] = q
        while prox in buf:
            q2 = buf.pop(prox)
            tn = prox / FPS
            nz = sum(1 for x in trocas if x <= tn + 1e-6)
            seg_ini = max([0.0] + [x for x in trocas if x <= tn + 1e-6])
            s = ZOOM[nz % 2] * (1 + 0.006 * (tn - seg_ini))          # leve aproximação contínua
            q2 = zoom(q2, s)
            if fl0 is not None and fl0 <= tn < fl1:
                k = max(0.0, 1 - (tn - fl0) / 0.12) * 0.85
                q2 = pb_creme(q2, k)
            elif fl1 is not None and fl1 <= tn < fl1 + 0.07:
                q2 = cv2.addWeighted(q2, 0.55, np.full_like(q2, 255), 0.45, 0)   # volta à cor com um clarão
            enc.stdin.write(q2.tobytes())
            prox += 1
        if prox >= len(mapa):
            break
    enc.stdin.close(); enc.wait()

    # ---- tempos remapeados
    corte_ab = c2["abertura_fim"]
    palavras = [[w, round(nt(ini + t), 3)] for w, t in t1["palavras"] if ini + t >= c2["manter"][-1][0] - 0.05]
    abertura = []
    for g in c2["abertura"]:
        abertura.append({"de": round(nt(g["de"]), 3), "ate": round(nt(g["ate"]), 3),
                         "pulsos": [round(nt(x), 3) for x in g.get("pulsos", [])],
                         "sublinha": [g["sublinha"][0], round(nt(g["sublinha"][1]), 3)] if g.get("sublinha") else None,
                         "linhas": [[[w, round(nt(t), 3)] for w, t in ln] for ln in g["linhas"]]})
    json.dump({"palavras": palavras, "abertura": abertura, "fala": round(fala, 3), "dur": round(dur, 3),
               "flash": [round(fl0, 3), round(fl1, 3)], "trocas": [round(x, 2) for x in trocas]},
              open(os.path.join(SAIDA, cid, "tempos_v2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(cid, f"{dur:.1f}s (fala {fala:.1f}s)", len(trocas), "trocas de zoom")
