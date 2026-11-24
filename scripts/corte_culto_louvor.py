# Propósito: corte de pregação com o LOUVOR DE FUNDO (pedido de 17/11 para o culto do convidado Otho):
#  - a fala do pregador é contínua (trecho escolhido), recortada em 9:16 por plano (centro conferido à mão);
#  - entram cenas da banda (insertos) tiradas do momento de louvor, SINCRONIZADAS com a música de fundo
#    (a música e o inserto vêm do mesmo instante do culto, então a boca de quem canta bate com o som);
#  - a música de fundo fica ~13 dB abaixo da voz (voz normalizada antes), sobe +3 dB nos insertos;
#  - zoom alternado 1,0/1,12 a cada troca de plano/inserto e "punch" na última declaração (guia de câmera da skill);
#  - gera tempos_v2.json no formato do comp_cortes_4443.py (+ "titulos" da declaração "você é ...").
# Uso (da raiz): py -3.12 scripts/corte_culto_louvor.py <json do corte> <pasta_saida>
import json
import os
import re
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CFG = json.load(open(sys.argv[1], encoding="utf-8"))
SAIDA = os.path.join(sys.argv[2], CFG["id"])
MID = os.path.join(SAIDA, "midia"); os.makedirs(MID, exist_ok=True)
FPS, SW, SH = 30, 1280, 720
OW, OH = 1080, 1920
CW = int(SH * 9 / 16)                         # 405 px
ZOOM = (1.0, 1.12)
V = os.path.join(RAIZ, CFG["video"])


def ff(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(r.stderr[-1200:])


def lufs(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + args + ["-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return float([l.split()[1] for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1])


fala = CFG["fim"] - CFG["ini"]
dur = fala + CFG["extra"]
# ---- recortes de trabalho (rápidos de ler): fala e louvor, mesmo tamanho
fala_mp4, louvor_mp4 = os.path.join(MID, "fala_src.mp4"), os.path.join(MID, "louvor_src.mp4")
if not os.path.exists(fala_mp4):
    ff(["-ss", f"{CFG['ini']:.3f}", "-t", f"{dur + 0.3:.3f}", "-i", V, "-c:v", "libx264", "-crf", "14", "-preset", "fast",
        "-c:a", "pcm_s16le", "-ar", "48000", fala_mp4.replace(".mp4", ".mov")])
    os.replace(fala_mp4.replace(".mp4", ".mov"), fala_mp4)
MUS = CFG.get("musica")          # música externa (ex.: faixa de estúdio): {"arquivo", "ini", "dif_db"}
BROLL = CFG.get("broll", [])      # cenas do culto SEM sincronia de som: [ini, fim, tempo_no_video, cx]
INS = CFG["louvor"]["insertos"] if "louvor" in CFG else []
for k, (a, b, src, _) in enumerate(BROLL):
    arq = os.path.join(MID, f"broll_{k:02d}.mp4")
    if not os.path.exists(arq):
        ff(["-ss", f"{src:.3f}", "-t", f"{b - a + 0.3:.3f}", "-i", V, "-an", "-c:v", "libx264", "-crf", "14", "-preset", "fast", arq])
if "louvor" in CFG and not os.path.exists(louvor_mp4):
    ff(["-ss", f"{CFG['louvor']['ini']:.3f}", "-t", f"{dur + 0.3:.3f}", "-i", V, "-c:v", "libx264", "-crf", "14", "-preset", "fast",
        "-c:a", "pcm_s16le", "-ar", "48000", louvor_mp4.replace(".mp4", ".mov")])
    os.replace(louvor_mp4.replace(".mp4", ".mov"), louvor_mp4)

# ---- tempo de cada palavra (sem pausas confiáveis: banda tocando por baixo) — distribuição por letras na linha
# (copiadas de cortes_prontos.py — importar aquele script rodaria a rotina dele)
def silencios(arq):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", arq, "-vn", "-af",
                        "highpass=f=120,lowpass=f=4000,silencedetect=noise=-30dB:d=0.12", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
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
                                capture_output=True, text=True, encoding="utf-8", errors="replace").stdout)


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


sil = silencios(fala_mp4)
linhas = [[t - CFG["ini"], txt] for t, txt in CFG["linhas"]]
pal = tempos_palavras(linhas, sil, fala)


def norm(w):
    return re.sub(r"[^\wÀ-ÿ]", "", w.lower())


# abertura (primeiras palavras, na ordem)
grupos, k = [], 0
for g in CFG.get("abertura", []):
    lns = []
    for ln in g:
        it = []
        for w in ln.split():
            assert norm(w) == norm(pal[k][0]), (w, pal[k][0])
            it.append([("*" if w.startswith("*") else "") + pal[k][0], pal[k][1]]); k += 1
        lns.append(it)
    grupos.append(lns)
t_ab_fim = pal[k][1] - 0.1
# vários grupos: cada um fica na tela da primeira palavra dele até a primeira palavra do seguinte
abertura = []
for gi, g in enumerate(grupos):
    de = 0.0 if gi == 0 else g[0][0][1] - 0.05
    ate = grupos[gi + 1][0][0][1] - 0.15 if gi + 1 < len(grupos) else t_ab_fim
    abertura.append({"de": round(de, 3), "ate": round(ate, 3), "pulsos": [], "sublinha": None, "linhas": g})
# títulos da declaração: acha "você é <título>" na sequência de palavras
tit = []
seq = [norm(w) for w, _ in pal]
pos = k
for tt in CFG.get("titulos", []):
    alvo = ["você", "é"] + [norm(x) for x in tt.split()]
    for i in range(pos, len(seq) - len(alvo) + 1):
        if seq[i:i + len(alvo)] == alvo:
            tit.append({"t": round(pal[i][1], 3), "txt": tt, "rot": "VOCÊ É"}); pos = i + len(alvo); break
    else:
        raise SystemExit(f"título não achado: {tt}")
for j, t in enumerate(tit):
    fim_t = tit[j + 1]["t"] - 0.08 if j + 1 < len(tit) else fala
    t["fim"] = round(min(fim_t, t["t"] + 3.2), 3)
jan_ini = tit[0]["t"] - 2.2 if tit else fala           # durante a declaração não há legenda (os títulos falam)
legenda = [[w, t] for w, t in pal[k:] if t < jan_ini]

# ---- câmera: trocas de plano e insertos alternam o zoom; punch no último título
trocas = sorted(set([p[0] for p in CFG.get("planos", [[0, 0.5]])[1:]] + [x for a, b, *_ in INS + BROLL for x in (a, b)]))
punch = tit[-1]["t"] if tit else None


def zoom(q, s, ancora_y=0.22):
    if s <= 1.001:
        return q
    w, h = int(q.shape[1] / s), int(q.shape[0] / s)
    x0, y0 = (q.shape[1] - w) // 2, int((q.shape[0] - h) * ancora_y)
    return cv2.resize(q[y0:y0 + h, x0:x0 + w], (q.shape[1], q.shape[0]), interpolation=cv2.INTER_CUBIC)


def ler(arq):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", arq, "-f", "rawvideo", "-pix_fmt", "bgr24", "-r", str(FPS), "-"], stdout=subprocess.PIPE)
    n = SW * SH * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(SH, SW, 3)


ESTILO = CFG.get("estilo", "4443")
DOC = ESTILO == "documentario"
JH = 1350 if DOC else OH                  # documentário: janela 4:5 entre faixas pretas (mais folga lateral e menos ampliação)
JY = (OH - JH) // 2
if DOC:
    CW = int(SH * OW / JH)                # 576 px de largura do original


def seguir_cabeca(arq):
    """Centro do recorte (fração da largura) em cada quadro, seguindo a cabeça pela cor de pele (de cortes_plano.py)."""
    cortes, amostras, ant, prev, i = [0], {}, None, None, -1
    for i, q in enumerate(ler(arq)):
        peq = cv2.cvtColor(cv2.resize(q, (64, 36)), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if ant is not None and np.abs(peq - ant).mean() > 22:
            cortes.append(i); prev = None
        ant = peq
        if i % 2:
            continue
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
                v = area * (1.1 - by / SH) * (0.25 + red) ** 2
                if prev is not None:
                    v /= 1 + abs(bx - prev) / 120
                return v
            cx = max(blobs, key=nota)[1]
            amostras[i] = cx; prev = cx
    n = i + 1
    cortes.append(n)
    if CFG.get("cx_mao"):                 # centro marcado à mão (cabeça a cada ~2 s): mais confiável com luz azul de palco
        amostras = {min(n - 1, int(round(t * FPS))): c * SW for t, c in CFG["cx_mao"]}
    cx = np.full(n, SW / 2, np.float32); ult = SW / 2
    for a, b in zip(cortes[:-1], cortes[1:]):
        ks = [k for k in amostras if a <= k < b]
        if ks:
            xs = np.interp(np.arange(a, b), ks, [amostras[k] for k in ks])
            sig = 12 if DOC else 9                    # documentário: operador mais calmo
            if b - a > 3:
                ker = np.exp(-0.5 * (np.arange(-3 * sig, 3 * sig + 1) / sig) ** 2); ker /= ker.sum()
                xs = np.convolve(np.pad(xs, 3 * sig, mode="edge"), ker, mode="valid")
            cx[a:b] = xs; ult = xs[-1]
        else:
            cx[a:b] = ult
    return np.clip(cx, CW / 2, SW - CW / 2) / SW


CXS = seguir_cabeca(fala_mp4) if CFG.get("seguir") else None


def recorte(q, cx):
    x0 = int(round(cx * SW - CW / 2)); x0 = max(0, min(SW - CW, x0))
    return cv2.resize(q[:, x0:x0 + CW], (OW, JH), interpolation=cv2.INTER_LANCZOS4)


# ---- áudio: voz normalizada; louvor calibrado para ficar dif_db abaixo; +3 dB nos insertos
voz = (f"highpass=f=80,afftdn=nr=5:nf=-40,acompressor=threshold=0.12:ratio=2.5:attack=10:release=200,"
       f"loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,volume='if(gt(t,{fala:.3f}),0.45,1)':eval=frame,"
       f"afade=t=out:st={dur - 1.4:.3f}:d=1.4,atrim=0:{dur:.3f}")
ins_expr = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b, _ in INS) or "0"
if MUS:
    dif = MUS["dif_db"]
    ent = ["-i", fala_mp4, "-ss", f"{MUS['ini']:.3f}", "-t", f"{dur + 0.5:.3f}", "-i", os.path.join(RAIZ, MUS["arquivo"])]
elif "louvor" in CFG:
    dif = CFG["louvor"]["dif_db"]
    ent = ["-i", fala_mp4, "-i", louvor_mp4]


def base(vol):
    return (f"[0:a]{voz},asplit=2[v1][sc];"
            f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={vol:.4f},volume='if({ins_expr},1.41,1)':eval=frame,"
            f"afade=t=in:d=0.8,afade=t=out:st={dur - 1.6:.3f}:d=1.6[m];"
            f"[m][sc]sidechaincompress=threshold=0.05:ratio=2.5:attack=20:release=500:makeup=1[md];")


audio = os.path.join(MID, "audio_v2.wav")
SO_VIVO = not MUS and "louvor" not in CFG     # trecho de louvor: a voz e a música já vêm juntas do culto, sem trilha por baixo
vol = 0.3
for _ in range(0 if SO_VIVO else 4):
    lv = lufs(ent + ["-filter_complex", base(vol) + "[md]anullsink;[v1]ebur128[o]", "-map", "[o]"])
    lm = lufs(ent + ["-filter_complex", base(vol) + "[v1]anullsink;[md]ebur128[o]", "-map", "[o]"])
    if abs((lv - lm) - dif) < 0.6:
        break
    vol *= 10 ** (((lv - lm) - dif) / 20)
if SO_VIVO:
    ff(["-i", fala_mp4, "-af", f"atrim=0:{dur:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st={dur - 2.5:.3f}:d=2.5", audio])
else:
    ff(ent + ["-filter_complex", base(vol) + "[v1][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[aud]",
              "-map", "[aud]", audio])

# ---- vídeo
n_tot = int(round(dur * FPS))
enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                        "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-i", audio, "-vf", CFG.get("grade", "") + "noise=alls=3:allf=t,format=yuv420p",
                        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        os.path.join(MID, "base_v2.mp4")], stdin=subprocess.PIPE)
gf = ler(fala_mp4)
gl = ler(louvor_mp4) if INS else iter(())
gb, ultb = {}, {}
ultf = ultl = None
for i in range(n_tot):
    t = i / FPS
    qf = next(gf, None); ql = next(gl, None)
    ultf = qf if qf is not None else ultf; ultl = ql if ql is not None else ultl
    ins = next((x for x in INS if x[0] <= t < x[1]), None)
    br = next((k for k, x in enumerate(BROLL) if x[0] <= t < x[1]), None)
    if br is not None:
        if br not in gb:
            gb[br] = ler(os.path.join(MID, f"broll_{br:02d}.mp4"))
        q = next(gb[br], None)
        ultb[br] = q if q is not None else ultb[br]
        f = recorte(ultb[br], BROLL[br][3])
    elif ins:
        f = recorte(ultl, ins[2])
    else:
        cx = CXS[min(i, len(CXS) - 1)] if CXS is not None else [c for a, c in CFG["planos"] if a <= t + 1e-6][-1]
        f = recorte(ultf, cx)
    nz = sum(1 for x in trocas if x <= t + 1e-6)
    seg = max([0.0] + [x for x in trocas if x <= t + 1e-6])
    s = (1.02 + 0.07 * t / dur) if DOC else ZOOM[nz % 2] * (1 + 0.004 * (t - seg))   # documentário: aproximação lenta e contínua
    if punch is not None and t >= punch and not DOC:            # punch seco: entra 7% acima e assenta em 3% em 0,3 s (power2.out)
        u = min(1.0, (t - punch) / 0.3)
        s *= 1.07 - 0.04 * (1 - (1 - u) ** 2)
    f = zoom(f, s)
    if DOC:
        tela = np.zeros((OH, OW, 3), np.uint8); tela[JY:JY + JH] = f; f = tela
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()

json.dump({"palavras": legenda, "abertura": abertura, "titulos": tit, "fala": round(fala, 3), "dur": round(dur, 3),
           "destaque": CFG["destaque"], "trocas": trocas, "refs": CFG.get("refs", []), "estilo": ESTILO, "sobre": CFG.get("sobre", "")},
          open(os.path.join(SAIDA, "tempos_v2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(CFG["id"], f"{dur:.1f}s", "| títulos:", [(x['txt'], x['t']) for x in tit], "| louvor vol", round(vol, 3))
