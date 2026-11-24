# Propósito: a partir da transcrição limpa, gerar transcricao.txt/.srt na pasta de trabalho
# e um arquivo de legenda ASS (legenda inferior + título nos 3 primeiros segundos) para cada corte.
import json
import os
import re
import sys

limpa, pasta = sys.argv[1], sys.argv[2]

# (início, fim, título) em segundos; início = começo da linha, fim = começo da linha seguinte.
def hms(h, m, s):
    return h * 3600 + m * 60 + s

CORTES = [
    (hms(1, 12, 55), hms(1, 13, 48), "Jesus me substituiu"),
    (hms(1, 16, 11), hms(1, 16, 57), "O tudo que o Pai nos deu"),
    (hms(1, 42, 37), hms(1, 43, 34), "O maior problema do mundo"),
    (hms(1, 52, 5), hms(1, 53, 1), "Esperança em vez de pânico"),
    (hms(1, 56, 52), hms(1, 57, 49), "Está consumado!"),
]
PAD_INICIO = 0.3  # folga antes do início, para não comer a primeira sílaba

# Correções de grafia só nas legendas dos cortes (a transcrição fica fiel ao original).
CORRECOES = [
    (r"\bseiando\b", "ceando"), (r"\bseando\b", "ceando"), (r"\bseamos\b", "ceamos"),
    (r"\bseiar\b", "ceiar"), (r"\bsear\b", "ceiar"), (r"\bseio\b", "ceio"),
    (r"\bseia\b", "ceia"), (r"\bGetseman\b", "Getsêmani"), (r"\bpróle\b", "prole"),
    (r"todo- poderoso", "todo-poderoso"), (r"\beh\b[,]?\s*", ""),
    (r"\bdiscensões\b", "dissensões"), (r"\bcurso da nossa\b", "custo da nossa"),
]

linhas = []
for l in open(limpa, encoding="utf-8"):
    m = re.match(r"\[(\d+):(\d\d):(\d\d)\] (.*)", l.rstrip("\n"))
    if m:
        linhas.append((hms(int(m[1]), int(m[2]), int(m[3])), m[4]))


def ts(t, sep):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    mi, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{mi:02d}:{s:02d}{sep}{ms:03d}"


# transcricao.txt e transcricao.srt (limpos; o arquivo original colado não é tocado)
with open(os.path.join(pasta, "transcricao.txt"), "w", encoding="utf-8") as ft, \
     open(os.path.join(pasta, "transcricao.srt"), "w", encoding="utf-8") as fs:
    for i, (t, tx) in enumerate(linhas):
        fim = linhas[i + 1][0] if i + 1 < len(linhas) else t + 5
        ft.write(f"[{ts(t, '.')} --> {ts(fim, '.')}] {tx}\n")
        fs.write(f"{i+1}\n{ts(t, ',')} --> {ts(fim, ',')}\n{tx}\n\n")


def corrigir(tx):
    for pad, sub in CORRECOES:
        tx = re.sub(pad, sub, tx, flags=re.I)
    return re.sub(r"\s+", " ", tx).strip()


def blocos(tx, maxc=34):
    """Quebra o texto em blocos curtos, preferindo pontuação."""
    out, atual = [], ""
    for p in tx.split():
        if atual and len(atual) + 1 + len(p) > maxc:
            out.append(atual)
            atual = p
        else:
            atual = f"{atual} {p}".strip()
        if len(atual) >= 18 and atual[-1] in ".?!,;:":
            out.append(atual)
            atual = ""
    if atual:
        out.append(atual)
    return out


def ass_t(t):
    h, resto = divmod(max(t, 0), 3600)
    m, s = divmod(resto, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


CAB = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Legenda,Arial,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,7,0,2,90,90,420,1
Style: Titulo,Arial,92,&H0000E5FF,&H0000E5FF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,8,0,8,90,90,230,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""

os.makedirs(os.path.join(pasta, "legendas"), exist_ok=True)
info = []
for n, (ini, fim, titulo) in enumerate(CORTES, 1):
    t0 = ini - PAD_INICIO
    dur = fim - t0
    ev = [f"Dialogue: 1,{ass_t(0)},{ass_t(3)},Titulo,,0,0,0,,{{\\fad(250,350)}}{titulo}"]
    sel = [(t, tx) for t, tx in linhas if ini <= t < fim]
    for i, (t, tx) in enumerate(sel):
        t_fim = sel[i + 1][0] if i + 1 < len(sel) else fim
        bl = blocos(corrigir(tx))
        tot = sum(len(b) for b in bl) or 1
        cur = t - t0 if i > 0 else 0.0
        fim_rel = t_fim - t0
        span = fim_rel - cur
        for b in bl:
            d = span * len(b) / tot
            ev.append(f"Dialogue: 0,{ass_t(cur)},{ass_t(cur + d)},Legenda,,0,0,0,,{b}")
            cur += d
    with open(os.path.join(pasta, "legendas", f"corte_{n:02d}.ass"), "w", encoding="utf-8") as f:
        f.write(CAB + "\n".join(ev) + "\n")
    info.append({"n": n, "ss": round(t0, 2), "dur": round(dur, 2), "titulo": titulo})
print(json.dumps(info, ensure_ascii=False))
