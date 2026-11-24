# Propósito: gerar legendas ASS e filtergraph ffmpeg no padrão visual da Igreja Livres (João 8:36),
# inspirado nos vídeos de referência da pasta "base": fundo escuro, vídeo em painel de cantos
# arredondados, cor cinematográfica fria, tipografia branca condensada, vermelho da logo (#DB0000)
# como destaque, logo branca no topo e cartela final com a logo.
# Uso: python identidade.py <transcricao_limpa> <pasta_cortes> <n>   (imprime ss, dur e total)
import os
import re
import sys

limpa, pasta, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
FONTE = "Bahnschrift"        # DIN, próxima do "JOÃO 8:36" da logo; Oswald/Bebas não estão instaladas
VERMELHO = "&H000000DB&"     # #DB0000, vermelho do prego da logo (ASS usa BGR)
PAD_INICIO = 0.3
CARTELA = 1.6                # segundos da cartela final com a logo
PAINEL_W, PAINEL_H, PAINEL_Y = 1000, 562, 679


def hms(h, m, s):
    return h * 3600 + m * 60 + s


CORTES = {
    1: (hms(1, 12, 55), hms(1, 13, 48), "Jesus me substituiu"),
    2: (hms(1, 16, 11), hms(1, 16, 57), "O tudo que o Pai nos deu"),
    # "|" = quebra de linha manual do título (títulos longos quebravam sozinhos e a barra vermelha
    # ficava em cima da 2ª linha)
    3: (hms(1, 42, 37), hms(1, 43, 34), "O maior problema|do mundo"),
    4: (hms(1, 52, 5), hms(1, 53, 1), "Esperança|em vez de pânico"),
    5: (hms(1, 56, 52), hms(1, 57, 49), "Está consumado!"),
}
DESTAQUES = {
    1: {"encarnado", "lugar", "substituiu", "vivo"},
    2: {"tudo", "converter"},
    3: {"pecado", "regenerado", "espiritual"},
    4: {"discernimento", "esperança", "permanece", "imutável"},
    5: {"consumado", "redenção", "calvário", "salvação"},
}
# Reenquadramento fechado no ministro (plano aberto da câmera central), tirando do quadro a pessoa
# sentada em primeiro plano. Medido no vídeo 640x360: (largura, altura, x, y, trechos ou None = corte todo).
# Corte 2 tem um close de outra câmera entre 1,97s e 23,47s, que fica sem recorte.
RECORTE = {
    1: (352, 198, 95, 4, None),
    2: (352, 198, 95, 4, [(0, 1.97), (23.47, 999)]),
}
ZOOM_DEGRAUS = {
    1: [(28.3, 0.03, 1.0), (44.3, 0.04, 1.0)],   # menores: o recorte já amplia ~1,8x
    2: [(15.0, 0.03, 1.0), (34.0, 0.04, 1.0)],
    3: [(35.0, 0.05, 1.0), (51.0, 0.06, 1.0)],
    4: [(18.0, 0.05, 1.0), (44.5, 0.06, 1.0)],
    5: [(9.0, 0.05, 1.0), (34.0, 0.06, 1.0)],
}
CORRECOES = [
    (r"\bseiando\b", "ceando"), (r"\bseando\b", "ceando"), (r"\bseamos\b", "ceamos"),
    (r"\bseiar\b", "ceiar"), (r"\bsear\b", "ceiar"), (r"\bseio\b", "ceio"),
    (r"\bseia\b", "ceia"), (r"\bGetseman\b", "Getsêmani"), (r"\bpróle\b", "prole"),
    (r"todo- poderoso", "todo-poderoso"), (r"\beh\b[,]?\s*", ""),
    (r"bonança, não é Jesus", "bonança, não, é Jesus"),   # confirmar no áudio (corte 2)
]

ini, fim, titulo = CORTES[n]
t0 = ini - PAD_INICIO
dur = round(fim - t0, 2)
total = round(dur + CARTELA, 2)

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
Style: Legenda,{FONTE},80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,92,100,0,0,1,4,3,2,90,90,430,1
Style: Titulo,{FONTE},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,92,100,1,0,1,3,3,8,90,90,440,1
Style: Barra,{FONTE},10,{VERMELHO},{VERMELHO},&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""

linhas_titulo = [p.strip().upper() for p in titulo.split("|")]
barra_y = 548 + 80 * (len(linhas_titulo) - 1)   # cada linha extra do título desce a barra ~80px
ev = [
    f"Dialogue: 1,{ass_t(0.2)},{ass_t(3.4)},Titulo,,0,0,0,,{{\\fad(300,400)\\q2}}{'\\N'.join(linhas_titulo)}",
    # barra vermelha sob o título, que "cresce" do centro
    f"Dialogue: 1,{ass_t(0.35)},{ass_t(3.4)},Barra,,0,0,0,,{{\\an8\\pos(540,{barra_y})\\fad(200,400)"
    f"\\fscx0\\t(0,350,\\fscx100)\\p1}}m -80 0 l 80 0 80 9 -80 9{{\\p0}}",
]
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
            partes.append(f"{{\\c{VERMELHO}}}{w}{{\\c&HFFFFFF&}}" if limpo in dest else w)
        efeito = "{\\fad(70,0)\\fscx86\\fscy94\\t(0,110,\\fscx92\\fscy100)}"
        ev.append(f"Dialogue: 0,{ass_t(cur)},{ass_t(min(cur + d, dur))},Legenda,,0,0,0,,{efeito}{' '.join(partes)}")
        cur += d

nome_ass = f"corte_{n:02d}_v4.ass"
with open(os.path.join(pasta, "legendas", nome_ass), "w", encoding="utf-8") as f:
    f.write(CAB + "\n".join(ev) + "\n")


def ease(x):
    c = f"clip({x},0,1)"
    return f"(pow({c},2)*(3-2*{c}))"


z = "0" + "".join(f"+{inc}*{ease(f'(t-{a})/{d}')}" for a, inc, d in ZOOM_DEGRAUS.get(n, []))
# Entradas: 0 = vídeo original, 1 = logo branca (loop), 2 = máscara do painel (loop)
entrada = "[0:v]"
if n in RECORTE:
    rw, rh, rx, ry, trechos = RECORTE[n]
    rec = f"crop={rw}:{rh}:{rx}:{ry},scale=640:360:flags=lanczos"
    if trechos is None:
        entrada = f"[0:v]{rec},"
    else:
        en = "+".join(f"between(t,{a},{b})" for a, b in trechos)
        entrada = (f"[0:v]split=2[g1][g2];[g2]{rec}[gc];"
                   f"[g1][gc]overlay=x=0:y=0:enable='{en}',")
grafo = (
    # cor cinematográfica fria, como nas referências (sombras azuladas, contraste)
    f"{entrada}eq=contrast=1.10:saturation=0.92:gamma=0.97,"
    "colorbalance=rs=-0.04:bs=0.06:rh=0.03:bh=-0.02,"
    "unsharp=luma_msize_x=5:luma_msize_y=5:luma_amount=0.45,vignette=angle=PI/6,split=2[a][b];"
    # fundo: o próprio vídeo, bem desfocado e escurecido
    "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
    "gblur=sigma=50,eq=brightness=-0.20:saturation=0.75[bg];"
    # painel: vídeo com zoom suave, recortado num quadro fixo de cantos arredondados
    f"[b]scale=w='{PAINEL_W}*(1+{z})':h=-2:eval=frame:flags=lanczos[fgz];"
    f"color=c=black:s={PAINEL_W}x{PAINEL_H}:r=30:d={dur}[pc];"
    "[pc][fgz]overlay=x='(W-w)/2':y='(H-h)/2':shortest=1,format=yuva420p[pn0];"
    "[2:v]format=gray[msk];[pn0][msk]alphamerge[pn];"
    f"[bg][pn]overlay=x={(1080 - PAINEL_W) // 2}:y={PAINEL_Y}:shortest=1[c1];"
    # logo: pequena no topo durante o corte; grande na cartela final
    "[1:v]format=rgba,split=2[l1][l2];"
    "[l1]scale=150:-1,colorchannelmixer=aa=0.9[bug];"
    f"[l2]scale=440:-1,fade=t=in:st={dur}:d=0.6:alpha=1[endl];"
    "[c1][bug]overlay=x=(W-w)/2:y=210:shortest=1[c2];"
    f"[c2]ass=legendas/{nome_ass},fade=t=out:st={dur - 0.4:.2f}:d=0.4,"
    f"tpad=stop_mode=add:stop_duration={CARTELA}:color=black[c3];"
    f"[c3][endl]overlay=x=(W-w)/2:y=(H-h)/2:enable='gte(t,{dur})':shortest=1[v]"
)
with open(os.path.join(pasta, "legendas", f"corte_{n:02d}_v4.filtro.txt"), "w", encoding="utf-8") as f:
    f.write(grafo)
print(f"{t0:.2f} {dur:.2f} {total:.2f}")
