# Propósito: editar Reels a partir de vídeos JÁ CORTADOS e enquadrados na vertical (ex.: IMG_4513.MOV),
# no estilo novo aprovado (referência IMG_4443): abertura com tipografia animada, flash P&B, zoom alternado
# nas pausas, legenda marca-texto, trilha própria por baixo da voz e cartão final.
# O texto vem da transcrição da pregação (tempos convertidos pelo início do vídeo na pregação, medido por
# correlação de áudio). O tempo de cada palavra é distribuído pela voz medida (sem Whisper).
# Gera <saida>/<id>/midia/base_v2.mp4 + tempos_v2.json no formato de comp_cortes_4443.py.
# Uso (da raiz): py -3.12 scripts/cortes_prontos.py <roteiro.json> <pasta_saida> [ids]
import json
import os
import re
import subprocess
import sys

import cv2
import numpy as np

ROT, SAIDA = sys.argv[1], sys.argv[2]
SO = set(sys.argv[3:])
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..")
FPS, W, H = 30, 1080, 1920
ZOOM = (1.0, 1.12)
EXTRA = 2.8
MUS_VOL, DUCK_THR, DUCK_RATIO = 0.30, 0.05, 2.5        # trilha ~13 dB abaixo da voz JÁ NORMALIZADA (aprovado em 15/11 após "abaixa mais um pouco")
GRADE = ("eq=contrast=1.04:saturation=1.05:gamma=1.02,"
         "colorbalance=rs=0.02:bs=-0.025:rm=0.015:bm=-0.015,noise=alls=4:allf=t,format=yuv420p")


def silencios(arq):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", arq, "-vn", "-af",
                        "highpass=f=120,lowpass=f=4000,silencedetect=noise=-30dB:d=0.12", "-f", "null", "-"],
                       capture_output=True, text=True)
    s, out = None, []
    for m in re.finditer(r"silence_(start|end): ([\d.]+)", r.stderr):
        v = float(m.group(2))
        if m.group(1) == "start":
            s = v
        elif s is not None:
            out.append((s, v)); s = None
    if s is not None:
        out.append((s, 1e9))
    return out


def duracao(arq):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq],
                                capture_output=True, text=True).stdout)


def tempos_palavras(linhas, sil, fala):
    fins = [b for a, b in sil]
    inis = []
    for k, (t, _) in enumerate(linhas):
        if k == 0:
            inis.append(max(0.0, t)); continue
        cand = [f for f in fins if t - 0.2 <= f <= t + 1.2]
        inis.append(min(cand, key=lambda f: abs(f - (t + 0.4))) if cand else t + 0.5)
    inis.append(fala)
    pal = []
    for k, (_, texto) in enumerate(linhas):
        a, b = inis[k], inis[k + 1]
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
        soma, acum = sum(pesos), 0.0
        for w, p in zip(ws, pesos):
            alvo, t = acum / soma * total, voz[-1][0]
            resto = alvo
            for x, y in voz:
                if resto <= y - x:
                    t = x + resto; break
                resto -= y - x
            pal.append([w, round(t, 3)])
            acum += p
    return pal


def norm(w):
    return re.sub(r"[^\wÀ-ÿ]", "", w.lower())


def zoom(q, s):
    if s <= 1.001:
        return q
    w, h = int(W / s), int(H / s)
    x0, y0 = (W - w) // 2, int((H - h) * 0.22)
    return cv2.resize(q[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_CUBIC)


def pb_creme(q, k):
    g = cv2.cvtColor(q, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g = np.clip((g - 0.06) * 1.12, 0, 1) ** 0.95
    esc, cla = np.array([18, 20, 26], np.float32), np.array([214, 233, 247], np.float32)
    out = esc + g[..., None] * (cla - esc)
    return np.clip(out * (1 - k) + 255 * k, 0, 255).astype(np.uint8)


def ler(arq):
    p = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", arq, "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-vf", f"scale={W}:{H}", "-r", str(FPS), "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


for c in json.load(open(ROT, encoding="utf-8")):
    cid = c["id"]
    if SO and cid not in SO:
        continue
    arq = os.path.join(RAIZ, c["arquivo"])
    dclip = duracao(arq)
    sil = silencios(arq)
    # fim da fala: início do último silêncio se o vídeo termina calado
    fala = dclip
    if sil and sil[-1][1] >= dclip - 0.05 and dclip - sil[-1][0] > 0.05:
        fala = sil[-1][0] + 0.12
    dur = fala + EXTRA
    linhas = [[t - c["orig_ini"], txt] for t, txt in c["linhas"]]
    pal = tempos_palavras(linhas, sil, fala)

    # ---- abertura: as primeiras palavras, na ordem, distribuídas nos grupos/linhas do roteiro
    grupos, k = [], 0
    for g in c["abertura"]:
        lns = []
        for ln in g:
            itens = []
            for w in ln.split():
                assert norm(w) == norm(pal[k][0]), f"{cid}: abertura '{w}' != transcrição '{pal[k][0]}'"
                itens.append([("*" if w.startswith("*") else "") + pal[k][0], pal[k][1]]); k += 1
            lns.append(itens)
        grupos.append(lns)
    t_ult = pal[k - 1][1]
    # flash no primeiro silêncio depois da última palavra da abertura
    p_fl = next((a for a, b in sil if a > t_ult + 0.15), t_ult + 0.6)
    fl0, fl1 = p_fl, p_fl + 0.5
    ab = []
    for gi, lns in enumerate(grupos):
        de = 0.0 if gi == 0 else lns[0][0][1] - 0.08
        ate = grupos[gi + 1][0][0][1] - 0.1 if gi + 1 < len(grupos) else fl0 + 0.25
        sub = None
        if c.get("sublinha") and c["sublinha"][0] == gi:
            li = c["sublinha"][1]; sub = [li, lns[li][-1][1] + 0.15]
        it = [ln[0][1] for ln in lns if ln[0][0].startswith("*")]
        ab.append({"de": round(de, 3), "ate": round(ate, 3), "pulsos": [], "sublinha": sub, "linhas": lns})
    legenda = pal[k:]

    # ---- zoom: troca em cada grupo da abertura, no fim do flash e nas pausas (>= 4 s entre trocas)
    trocas = [g["de"] for g in ab[1:]] + [fl1]
    ult = fl1
    for a, b in sil:
        m = (a + b) / 2
        if b - a >= 0.3 and m - ult >= 4.0 and fala - m > 2.0 and m > fl1:
            trocas.append(m); ult = m
    trocas = sorted(trocas)

    # ---- áudio: voz tratada + trilha própria abaixando sob a voz
    pasta = os.path.join(SAIDA, cid, "midia"); os.makedirs(pasta, exist_ok=True)
    trilha = os.path.join(pasta, "trilha.wav")
    subprocess.run([sys.executable, os.path.join(AQUI, "trilha_pad.py"), trilha, f"{dur + 0.5:.2f}", str(c.get("semente", 7))], check=True)
    voz = ("highpass=f=80,afftdn=nr=6:nf=-40,acompressor=threshold=0.12:ratio=2.5:attack=10:release=200,"
           "loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,"   # normaliza a voz ANTES de misturar (vídeos prontos vêm ~-24 LUFS)
           f"afade=t=out:st={fala - 0.1:.3f}:d=0.1,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}")
    fc = (f"[0:a]aresample=48000,{voz},asplit=2[v1][sc];"
          f"[1:a]atrim=0:{dur:.3f},volume={MUS_VOL}[m];"
          f"[m][sc]sidechaincompress=threshold={DUCK_THR}:ratio={DUCK_RATIO}:attack=20:release=500:makeup=1[md];"
          "[v1][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[aud]")
    audio = os.path.join(pasta, "audio_v2.wav")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", arq, "-i", trilha,
                        "-filter_complex", fc, "-map", "[aud]", audio], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])

    # ---- vídeo
    n_total = int(round(dur * FPS))
    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", audio, "-vf", GRADE,
                            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                            "-shortest", os.path.join(pasta, "base_v2.mp4")], stdin=subprocess.PIPE)
    ultimo, i = None, 0

    def escreve(q, i):
        tn = i / FPS
        nz = sum(1 for x in trocas if x <= tn + 1e-6)
        seg = max([0.0] + [x for x in trocas if x <= tn + 1e-6])
        q = zoom(q, ZOOM[nz % 2] * (1 + 0.005 * (tn - seg)))
        if fl0 <= tn < fl1:
            q = pb_creme(q, max(0.0, 1 - (tn - fl0) / 0.12) * 0.85)
        elif fl1 <= tn < fl1 + 0.07:
            q = cv2.addWeighted(q, 0.55, np.full_like(q, 255), 0.45, 0)
        enc.stdin.write(q.tobytes())

    for q in ler(arq):
        if i >= n_total:
            break
        escreve(q, i); ultimo = q; i += 1
    while i < n_total:                       # depois do fim do vídeo: congela o último quadro (fica sob o cartão)
        escreve(ultimo, i); i += 1
    enc.stdin.close(); enc.wait()

    json.dump({"palavras": legenda, "abertura": ab, "fala": round(fala, 3), "dur": round(dur, 3),
               "flash": [round(fl0, 3), round(fl1, 3)], "trocas": [round(x, 2) for x in trocas],
               "destaque": c["destaque"]},
              open(os.path.join(SAIDA, cid, "tempos_v2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(cid, f"{dur:.1f}s (fala {fala:.1f}s)", len(legenda), "palavras na legenda,", len(trocas), "trocas de zoom")
