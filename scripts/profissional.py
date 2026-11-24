# Propósito: gerar legendas editoriais (ASS) e o filtergraph ffmpeg do padrão "profissional":
# correção de cor leve, zoom cinematográfico suave por níveis, legendas em blocos de 3-5 palavras
# com destaque dourado só nas expressões de impacto. Uso: python profissional.py <transcricao_limpa> <pasta> <n>
import os
import re
import sys

limpa, pasta, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
FONTE = "Segoe UI"      # Montserrat/Inter não estão instaladas; Segoe UI Bold é a alternativa limpa disponível
DOURADO = "&H004EC1F2&"  # #F2C14E (ASS usa BGR)
PAD_INICIO = 0.3


def hms(h, m, s):
    return h * 3600 + m * 60 + s


CORTES = {
    1: (hms(1, 12, 55), hms(1, 13, 48), "Jesus me substituiu"),
    2: (hms(1, 16, 11), hms(1, 16, 57), "O tudo que o Pai nos deu"),
    3: (hms(1, 42, 37), hms(1, 43, 34), "O maior problema do mundo"),
    4: (hms(1, 52, 5), hms(1, 53, 1), "Esperança em vez de pânico"),
    5: (hms(1, 56, 52), hms(1, 57, 49), "Está consumado!"),
}
# Palavras de impacto (destaque dourado) por corte: curadoria manual, sem destacar tudo.
DESTAQUES = {
    1: {"encarnado", "lugar", "substituiu", "vivo"},
    2: {"tudo", "converter"},
    3: {"pecado", "regenerado", "espiritual"},
    4: {"discernimento", "esperança", "permanece", "imutável"},
    5: {"consumado", "redenção", "calvário", "salvação"},
}
# Degraus de zoom: (tempo, acréscimo, duração da transição) em segundos relativos ao corte.
# Plano normal -> aproximação leve (reflexão) -> close (frase de impacto).
ZOOM_DEGRAUS = {
    1: [(28.3, 0.05, 1.0), (44.3, 0.06, 1.0)],
    2: [(15.0, 0.05, 1.0), (34.0, 0.06, 1.0)],
    3: [(35.0, 0.05, 1.0), (51.0, 0.06, 1.0)],
    4: [(18.0, 0.05, 1.0), (44.5, 0.06, 1.0)],
    5: [(9.0, 0.05, 1.0), (34.0, 0.06, 1.0)],
}

CORRECOES = [
    (r"\bseiando\b", "ceando"), (r"\bseando\b", "ceando"), (r"\bseamos\b", "ceamos"),
    (r"\bseiar\b", "ceiar"), (r"\bsear\b", "ceiar"), (r"\bseio\b", "ceio"),
    (r"\bseia\b", "ceia"), (r"\bGetseman\b", "Getsêmani"), (r"\bpróle\b", "prole"),
    (r"todo- poderoso", "todo-poderoso"), (r"\beh\b[,]?\s*", ""),
    # pontuação do corte 2: o texto automático trouxe "não é Jesus" onde o sentido (e a frase
    # seguinte, "Jesus é o tudo...") indica "não. É Jesus." -- confirmar no áudio.
    (r"bonança, não é Jesus", "bonança, não, é Jesus"),
]

ini, fim, titulo = CORTES[n]
t0 = ini - PAD_INICIO
dur = fim - t0

linhas = []
for l in open(limpa, encoding="utf-8"):
    m = re.match(r"\[(\d+):(\d\d):(\d\d)\] (.*)", l.rstrip("\n"))
    if m:
        linhas.append((hms(int(m[1]), int(m[2]), int(m[3])), m[4]))


def corrigir(tx):
    for pad, sub in CORRECOES:
        tx = re.sub(pad, sub, tx, flags=re.I)
    return re.sub(r"\s+", " ", tx).strip()


def blocos(palavras):
    """Blocos de 3 a 5 palavras; quebra em pontuação quando já há 3 ou mais."""
    out, atual = [], []
    for p in palavras:
        atual.append(p)
        if len(atual) >= 5 or (p[-1] in ".?!,;:" and len(atual) >= 3):
            out.append(atual)
            atual = []
    if atual:
        if out and len(atual) <= 2 and len(out[-1]) + len(atual) <= 6:
            out[-1].extend(atual)
        else:
            out.append(atual)
    return out


def ass_t(t):
    h, resto = divmod(max(t, 0), 3600)
    m, s = divmod(resto, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


CAB = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Legenda,{FONTE},78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,5,3,2,80,80,430,1
Style: Titulo,{FONTE},70,{DOURADO},{DOURADO},&H00000000,&H80000000,-1,0,0,0,100,100,3,0,1,5,3,8,80,80,230,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""

ev = [f"Dialogue: 1,{ass_t(0.2)},{ass_t(3)},Titulo,,0,0,0,,{{\\fad(300,400)}}{titulo.upper()}"]
sel = [(t, tx) for t, tx in linhas if ini <= t < fim]
dest = DESTAQUES.get(n, set())
for i, (t, tx) in enumerate(sel):
    t_fim = sel[i + 1][0] if i + 1 < len(sel) else fim
    cur = 0.0 if i == 0 else t - t0
    span = (t_fim - t0) - cur
    bl = blocos(corrigir(tx).split())
    tot = sum(len(" ".join(b)) for b in bl) or 1
    for b in bl:
        d = span * len(" ".join(b)) / tot
        partes = []
        for w in b:
            limpo = re.sub(r"\W", "", w).lower()
            w = w.upper()
            partes.append(f"{{\\c{DOURADO}}}{w}{{\\c&HFFFFFF&}}" if limpo in dest else w)
        # entrada discreta: fade curto + leve "pop" de escala
        efeito = "{\\fad(70,0)\\fscx94\\fscy94\\t(0,110,\\fscx100\\fscy100)}"
        ev.append(f"Dialogue: 0,{ass_t(cur)},{ass_t(cur + d)},Legenda,,0,0,0,,{efeito}{' '.join(partes)}")
        cur += d

os.makedirs(os.path.join(pasta, "legendas"), exist_ok=True)
with open(os.path.join(pasta, "legendas", f"corte_{n:02d}_v3.ass"), "w", encoding="utf-8") as f:
    f.write(CAB + "\n".join(ev) + "\n")


def ease(x):
    c = f"clip({x},0,1)"
    return f"(pow({c},2)*(3-2*{c}))"   # smoothstep


z = "0" + "".join(f"+{inc}*{ease(f'(t-{a})/{d}')}" for a, inc, d in ZOOM_DEGRAUS.get(n, []))
grafo = (
    # correção de cor leve + nitidez suave (a fonte é 640x360 ampliada)
    "[0:v]eq=contrast=1.06:saturation=1.07:gamma=0.98,"
    "unsharp=luma_msize_x=5:luma_msize_y=5:luma_amount=0.45,split=2[a][b];"
    "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.08[bg];"
    f"[b]scale=w='1080*(1+{z})':h=-2:eval=frame:flags=lanczos[fg];"
    f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2',ass=legendas/corte_{n:02d}_v3.ass[v]"
)
with open(os.path.join(pasta, "legendas", f"corte_{n:02d}_v3.filtro.txt"), "w", encoding="utf-8") as f:
    f.write(grafo)
print(f"ss={t0:.2f} dur={dur:.2f}")
