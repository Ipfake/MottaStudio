# Propósito: montar a base dos 5 Reels da ministração "Deus tem um plano mesmo quando você não entende"
# no estilo das referências novas (base/videos inst/IMG_4441–4444): tela cheia 9:16, pastor bem fechado,
# cor clara e quente com granulação de filme. O enquadramento segue a cabeça do pastor (cor de pele por plano,
# suavizada como um operador de câmera). Também calcula o tempo de cada palavra da legenda.
# Sem Whisper (rede bloqueia o modelo): texto da transcrição + pausas medidas (silencedetect), com as
# palavras distribuídas pelo tempo de voz de cada linha.
# Uso: python cortes_plano.py <video> <pasta_saida> [ids...]
import json
import os
import re
import subprocess
import sys

import cv2
import numpy as np

FONTE, SAIDA = sys.argv[1], sys.argv[2]
SO = set(sys.argv[3:])
FPS, SW, SH = 30, 640, 360
CW = 202                       # largura do recorte 9:16 na origem (360 * 9 / 16)
OW, OH = 1080, 1920
EXTRA = 2.8                    # segundos depois da fala para o cartão final

# CORTES_JSON permite reusar o pipeline em outra ministração (ex.: cortes_reforma.json); padrão = cortes_plano.json
CORTES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("CORTES_JSON", "cortes_plano.json")), encoding="utf-8"))


def ff(args, **kw):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True, **kw)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])


def silencios(ini, dur):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(ini), "-t", str(dur), "-i", FONTE, "-vn", "-af",
                        "highpass=f=120,lowpass=f=4000,silencedetect=noise=-30dB:d=0.12", "-f", "null", "-"],
                       capture_output=True, text=True)
    s, out = None, []
    for m in re.finditer(r"silence_(start|end): ([\d.]+)", r.stderr):
        v = float(m.group(2)) + ini
        if m.group(1) == "start":
            s = v
        elif s is not None:
            out.append((s, v)); s = None
    if s is not None:
        out.append((s, ini + dur))
    return out


def tempos_palavras(c):
    """Tempo de início de cada palavra (relativo ao corte)."""
    ini, fim = c["ini"], c["fim"]
    sil = silencios(ini - 1, fim - ini + 2)
    fins = [b for a, b in sil]
    linhas = c["linhas"]
    # início real de cada linha: fim de pausa mais próximo logo depois do tempo da transcrição
    inis = []
    for k, (t, _) in enumerate(linhas):
        if k == 0:
            inis.append(ini); continue
        cand = [f for f in fins if t - 0.2 <= f <= t + 1.2]
        inis.append(min(cand, key=lambda f: abs(f - (t + 0.4))) if cand else t + 0.5)
    inis.append(fim)
    palavras = []
    for k, (_, texto) in enumerate(linhas):
        a, b = inis[k], inis[k + 1]
        # trechos com voz dentro da linha
        voz, cur = [], a
        for s0, s1 in sil:
            if s1 <= a or s0 >= b:
                continue
            if s0 > cur:
                voz.append((cur, s0))
            cur = max(cur, s1)
        if cur < b:
            voz.append((cur, b))
        if not voz:
            voz = [(a, b)]
        total = sum(y - x for x, y in voz)
        ws = texto.split()
        pesos = [len(w) + 1 + (2 if re.search(r"[,.?!:]$", w) else 0) for w in ws]
        soma = sum(pesos)
        acum = 0.0
        for w, p in zip(ws, pesos):
            alvo = acum / soma * total
            t, resto = voz[-1][0], alvo
            for x, y in voz:
                if resto <= y - x:
                    t = x + resto; break
                resto -= y - x
            palavras.append([w, round(t - ini, 3)])
            acum += p
    return palavras


def ler_quadros(ini, dur):
    p = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(ini), "-t", str(dur), "-i", FONTE,
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-r", str(FPS), "-"], stdout=subprocess.PIPE)
    n = SW * SH * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(SH, SW, 3)
    p.wait()


def enquadramento(ini, dur):
    """Centro horizontal do recorte em cada quadro, seguindo a cabeça (cor de pele), plano a plano."""
    cortes, amostras, ant, prev = [0], {}, None, None
    for i, q in enumerate(ler_quadros(ini, dur)):
        peq = cv2.cvtColor(cv2.resize(q, (64, 36)), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if ant is not None and np.abs(peq - ant).mean() > 22:
            cortes.append(i); prev = None
        ant = peq
        if i % 2:
            continue
        # pele (YCrCb): cabeça e braços do pastor; o fundo do palco (azul/roxo) e a logo branca ficam fora
        y = cv2.cvtColor(q, cv2.COLOR_BGR2YCrCb)
        m = cv2.inRange(y, (40, 138, 80), (235, 178, 128))
        m[: int(SH * 0.05)] = 0; m[int(SH * 0.65):] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        nb, _, st, cen = cv2.connectedComponentsWithStats(m)
        blobs = [(st[k, cv2.CC_STAT_AREA], cen[k][0], cen[k][1],
                  min(st[k, 2], st[k, 3]) / max(st[k, 2], st[k, 3])) for k in range(1, nb) if st[k, cv2.CC_STAT_AREA] >= 40]
        if blobs:
            def nota(bl):
                area, bx, by, red = bl
                # cabeça: grande, redonda e alta. Braço e mão levantados são compridos, então pesam menos
                v = area * (1.1 - by / SH) * (0.25 + red) ** 2
                if prev is not None:
                    v /= 1 + abs(bx - prev) / 120                # e o que está perto de onde ele estava
                return v
            cx = max(blobs, key=nota)[1]
            amostras[i] = cx; prev = cx
    n = i + 1
    cortes.append(n)
    cx = np.full(n, SW / 2, np.float32)
    ult = SW / 2
    for a, b in zip(cortes[:-1], cortes[1:]):
        ks = [k for k in amostras if a <= k < b]
        if ks:
            xs = np.interp(np.arange(a, b), ks, [amostras[k] for k in ks])
            sig = 9
            if b - a > 3:
                ker = np.exp(-0.5 * (np.arange(-3 * sig, 3 * sig + 1) / sig) ** 2); ker /= ker.sum()
                xs = np.convolve(np.pad(xs, 3 * sig, mode="edge"), ker, mode="valid")
            cx[a:b] = xs; ult = xs[-1]
        else:
            cx[a:b] = ult
    return np.clip(cx, CW / 2, SW - CW / 2), cortes


GRADE = ("eq=gamma=1.08:saturation=0.92:contrast=0.96,curves=all='0/0.07 0.5/0.56 1/0.97',"
         "colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.03:bm=-0.03,noise=alls=6:allf=t,format=yuv420p")

for c in CORTES:
    if SO and c["id"] not in SO:
        continue
    pasta = os.path.join(SAIDA, c["id"], "midia")
    os.makedirs(pasta, exist_ok=True)
    fala = c["fim"] - c["ini"]
    dur = fala + EXTRA
    palavras = tempos_palavras(c)
    cx, cortes = enquadramento(c["ini"], dur)
    # vídeo: recorte 9:16 no rosto, ampliado para 1080x1920, cor clara; áudio tratado e final abafado
    voz = "highpass=f=80,afftdn=nr=6:nf=-40,acompressor=threshold=0.12:ratio=2.5:attack=10:release=200,loudnorm=I=-14:TP=-1.5:LRA=8"
    fc = (f"[1:a]{voz},asplit=2[a][b];"
          f"[a]atrim=0:{fala:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={fala - 0.12:.3f}:d=0.12[fala];"
          f"[b]atrim={fala:.3f}:{dur:.3f},asetpts=PTS-STARTPTS,lowpass=f=700,volume=0.3,"
          f"afade=t=in:d=0.25,afade=t=out:st={EXTRA - 1.2:.3f}:d=1.2[cauda];"
          f"[fala][cauda]concat=n=2:v=0:a=1,aresample=48000[aud];[0:v]{GRADE}[v]")
    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                            "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-ss", str(c["ini"]), "-t", f"{dur:.3f}", "-i", FONTE,
                            "-filter_complex", fc, "-map", "[v]", "-map", "[aud]", "-c:v", "libx264", "-crf", "17",
                            "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
                            os.path.join(pasta, "base.mp4")], stdin=subprocess.PIPE)
    for i, q in enumerate(ler_quadros(c["ini"], dur)):
        x0 = int(round(cx[min(i, len(cx) - 1)] - CW / 2))
        rec = q[:, x0:x0 + CW]
        big = cv2.resize(rec, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
        big = cv2.addWeighted(big, 1.5, cv2.GaussianBlur(big, (0, 0), 3), -0.5, 0)   # nitidez leve
        enc.stdin.write(big.tobytes())
    enc.stdin.close(); enc.wait()
    json.dump({"palavras": palavras, "fala": fala, "dur": dur, "planos": cortes, "cx": [round(float(v), 1) for v in cx[::15]]},
              open(os.path.join(SAIDA, c["id"], "tempos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(c["id"], f"{fala:.1f}s", len(palavras), "palavras", len(cortes) - 2, "trocas de câmera")
