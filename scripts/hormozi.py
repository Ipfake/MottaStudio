# Propósito: gerar legendas ASS estilo "Hormozi" (até 4 palavras por bloco, maiúsculas,
# palavra-chave amarela, resto branco) e o filtergraph ffmpeg com zoom progressivo em frases fortes.
# Uso: python hormozi.py <transcricao_limpa.txt> <pasta> <numero_do_corte>
import os
import re
import sys

limpa, pasta, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
FONTE = "Arial Black"   # Montserrat ExtraBold não está instalada; Arial Black é o substituto mais próximo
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
# Janelas de zoom (segundos relativos ao início do corte): entra em 0,8s, sai em 0,5s.
ZOOMS = {
    1: [(34.5, 39.3), (47.85, 53.3)],
}
ZOOM_MAX = 0.20  # 100% -> 120%

CORRECOES = [
    (r"\bseiando\b", "ceando"), (r"\bseando\b", "ceando"), (r"\bseamos\b", "ceamos"),
    (r"\bseiar\b", "ceiar"), (r"\bsear\b", "ceiar"), (r"\bseio\b", "ceio"),
    (r"\bseia\b", "ceia"), (r"\bGetseman\b", "Getsêmani"), (r"\bpróle\b", "prole"),
    (r"todo- poderoso", "todo-poderoso"), (r"\beh\b[,]?\s*", ""),
]
STOP = set("""que não nós você vocês para pela pelo isso esse essa esses essas aquele aquela
com uma uns umas mais mas como quando porque então ainda muito está foram será seja sobre
entre mesmo todo toda todos todas nosso nossa nossos nossas meu minha seu sua dele dela
tem tinha tenho temos ter foi ser são estão estar fazer faz fez era onde aqui lá""".split())

ini, fim, titulo = CORTES[n]
t0 = ini - PAD_INICIO

linhas = []
for l in open(limpa, encoding="utf-8"):
    m = re.match(r"\[(\d+):(\d\d):(\d\d)\] (.*)", l.rstrip("\n"))
    if m:
        linhas.append((hms(int(m[1]), int(m[2]), int(m[3])), m[4]))


def corrigir(tx):
    for pad, sub in CORRECOES:
        tx = re.sub(pad, sub, tx, flags=re.I)
    return re.sub(r"\s+", " ", tx).strip()


def blocos(palavras, maxp=4):
    """Blocos de até 4 palavras, preferindo quebrar após pontuação."""
    out, atual = [], []
    for p in palavras:
        atual.append(p)
        fim_frase = p[-1] in ".?!,;:"
        if len(atual) >= maxp or (fim_frase and len(atual) >= 2):
            out.append(atual)
            atual = []
    if atual:
        if out and len(atual) == 1:
            out[-1].extend(atual)   # evita bloco com palavra solta
        else:
            out.append(atual)
    return out


def palavra_chave(bloco):
    cand = [(len(re.sub(r"\W", "", w)), i) for i, w in enumerate(bloco)
            if re.sub(r"\W", "", w).lower() not in STOP and len(re.sub(r"\W", "", w)) >= 4]
    return max(cand)[1] if cand else None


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
Style: Legenda,{FONTE},86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,8,0,2,70,70,430,1
Style: Titulo,{FONTE},84,&H0000E5FF,&H0000E5FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,8,0,8,70,70,230,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""

ev = [f"Dialogue: 1,{ass_t(0)},{ass_t(3)},Titulo,,0,0,0,,{{\\fad(250,350)}}{titulo.upper()}"]
sel = [(t, tx) for t, tx in linhas if ini <= t < fim]
for i, (t, tx) in enumerate(sel):
    t_fim = sel[i + 1][0] if i + 1 < len(sel) else fim
    cur = 0.0 if i == 0 else t - t0
    span = (t_fim - t0) - cur
    bl = blocos(corrigir(tx).split())
    tot = sum(len(" ".join(b)) for b in bl) or 1
    for b in bl:
        d = span * len(" ".join(b)) / tot
        k = palavra_chave(b)
        partes = []
        for j, w in enumerate(b):
            w = w.upper()
            partes.append(f"{{\\c&H0000E5FF&}}{w}{{\\c&HFFFFFF&}}" if j == k else w)
        ev.append(f"Dialogue: 0,{ass_t(cur)},{ass_t(cur + d)},Legenda,,0,0,0,,"
                  f"{{\\fad(40,0)}}{' '.join(partes)}")
        cur += d

os.makedirs(os.path.join(pasta, "legendas"), exist_ok=True)
saida = os.path.join(pasta, "legendas", f"corte_{n:02d}_v2.ass")
with open(saida, "w", encoding="utf-8") as f:
    f.write(CAB + "\n".join(ev) + "\n")

# Filtergraph: fundo desfocado + vídeo central com zoom progressivo + legendas
dur = fim - t0
z = "0"
for a, b in ZOOMS.get(n, []):
    z += f"+clip((t-{a})/0.8,0,1)-clip((t-{b})/0.5,0,1)"
grafo = (
    "[0:v]split=2[a][b];"
    "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];"
    f"[b]scale=w='1080*(1+{ZOOM_MAX}*({z}))':h=-2:eval=frame:flags=lanczos[fg];"
    f"[bg][fg]overlay=x='(W-w)/2':y='(H-h)/2',ass=legendas/corte_{n:02d}_v2.ass[v]"
)
with open(os.path.join(pasta, "legendas", f"corte_{n:02d}_v2.filtro.txt"), "w", encoding="utf-8") as f:
    f.write(grafo)
print(f"ss={t0:.2f} dur={dur:.2f}")
