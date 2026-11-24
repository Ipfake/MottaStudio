# Propósito: montar os slides (1080x1350, 4:5) de um carrossel de Instagram da ministração,
# na identidade da Igreja Livres: fundo escuro, fotos P&B em cartão arredondado, tipografia
# condensada grande (Impact) com destaque no vermelho da logo (#DB0000), rótulos espaçados (Bahnschrift).
# As frases são trechos da transcrição (sem inventar falas). Uso: python posts.py <raiz_do_projeto>
import os
import subprocess
import sys

RAIZ = sys.argv[1]
SAIDA = os.path.join(RAIZ, "posts_instagram")
os.makedirs(SAIDA, exist_ok=True)
FOTOS = os.path.join(RAIZ, "membros da livres", "Prebistero")
F_CEIA = os.path.join(FOTOS, "WhatsApp Image 2026-11-09 at 16.51.36.jpeg")        # ministro da Ceia
F_ORANDO = os.path.join(FOTOS, "WhatsApp Image 2026-11-09 at 16.55.08 (2).jpeg")  # mãos no peito, orando
F_RONALDO = os.path.join(FOTOS, "WhatsApp Image 2026-11-09 at 16.55.08 (3).jpeg") # pregador, de óculos
LOGO = os.path.join(RAIZ, "base", "IMG_9651.PNG")

W, H = 1080, 1350
V = "{\\c&H0000DB&}"   # vermelho da logo
B = "{\\c&HFFFFFF&}"   # branco
CINZA = "{\\c&HB4B4B4&}"

CAB = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1350
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Titulo,Impact,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,7,0,0,0,1
Style: Rotulo,Bahnschrift,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,6,0,1,0,0,7,0,0,0,1
Style: Texto,Bahnschrift,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""


def ev(estilo, texto, layer=0):
    return f"Dialogue: {layer},0:00:00.00,0:00:05.00,{estilo},,0,0,0,,{texto}"


def barra(x, y, w=110, h=10):
    return ev("Rotulo", f"{{\\an7\\pos({x},{y})\\c&H0000DB&\\bord0\\p1}}m 0 0 l {w} 0 {w} {h} 0 {h}{{\\p0}}")


def vertical(texto):
    # texto vertical espaçado na lateral direita, como nos posts de referência
    return ev("Rotulo", f"{{\\an5\\pos(1032,675)\\frz-90\\fs22\\fsp14\\c&H8C8C8C&}}{texto}")


def render(nome, foto, eventos, cartao=None, fundo_foto=None, gama=1.0, logo=(96, 64)):
    """foto: imagem do cartão; cartao: (x, y, w, h, fx) com fx = posição horizontal do recorte (0 a 1)."""
    ass = f"{nome}.ass"
    with open(os.path.join(SAIDA, ass), "w", encoding="utf-8") as f:
        f.write(CAB + "\n".join(eventos) + "\n")
    entradas = ["-i", LOGO]
    fundo_src = fundo_foto or foto
    entradas += ["-i", fundo_src]
    g = (
        # fundo: foto bem desfocada, P&B e escurecida (ou preto puro se não houver foto)
        f"[1:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
        "gblur=sigma=60,hue=s=0,eq=brightness=-0.32:contrast=1.1,vignette=angle=PI/4[bg];"
    )
    ultimo = "[bg]"
    if foto and cartao:
        x, y, cw, ch, fx = cartao
        entradas += ["-i", foto]
        g += (
            f"[2:v]scale={cw}:{ch}:force_original_aspect_ratio=increase,"
            f"crop={cw}:{ch}:'(iw-{cw})*{fx}':0,hue=s=0,eq=contrast=1.14:brightness=-0.02:gamma={gama},"
            "unsharp=5:5:0.4,format=yuva420p[ft];"
            f"color=c=black:s={cw}x{ch}:d=1,format=gray,"
            f"geq=lum='if(gt(abs(X-W/2),W/2-34)*gt(abs(Y-H/2),H/2-34),"
            f"if(lte(hypot(abs(X-W/2)-(W/2-34),abs(Y-H/2)-(H/2-34)),34),255,0),255)'[mk];"
            "[ft][mk]alphamerge[card];"
            f"{ultimo}[card]overlay={x}:{y}[c1];"
        )
        ultimo = "[c1]"
    g += (
        f"[0:v]format=rgba,scale={logo[0]}:-1[lg];"
        f"{ultimo}[lg]overlay=(W-w)/2:{logo[1]}[c2];"
        f"[c2]ass={ass}[v]"
    )
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *entradas,
           "-filter_complex", g, "-map", "[v]", "-frames:v", "1", "-update", "1", f"{nome}.png"]
    r = subprocess.run(cmd, cwd=SAIDA, capture_output=True, text=True)
    print(nome, "ok" if r.returncode == 0 else r.stderr[-800:])


CARTAO = (60, 200, 960, 640)

# 1. Capa
render("01_capa", F_RONALDO, [
    ev("Rotulo", f"{{\\an7\\pos(60,880)}}{V}MINISTRAÇÃO"),
    ev("Titulo", f"{{\\an7\\pos(56,915)}}DEUS TEM UM PLANO\\N{V}DE REDENÇÃO"),
    barra(60, 1180),
    ev("Texto", f"{{\\an7\\pos(60,1215)}}{CINZA}Efésios 1:9-10  ·  Presb. Ronaldo"),
], cartao=(*CARTAO, 0.55), gama=1.45)   # foto original escura: clarear

# 2. Texto
render("02_controle", None, [
    ev("Rotulo", f"{{\\an7\\pos(80,250)}}{V}O MUNDO EM CRISE"),
    ev("Titulo", f"{{\\an7\\pos(76,300)\\fs124}}O MUNDO ESTÁ\\NEM CRISE, MAS\\NDEUS NÃO PERDEU\\NO {V}CONTROLE{B} DA\\NHISTÓRIA."),
    barra(80, 1080),
    ev("Texto", f"{{\\an7\\pos(80,1115)}}{CINZA}Presb. Ronaldo  ·  Deus tem um plano de redenção"),
    vertical("DEUS TEM UM PLANO DE REDENÇÃO"),
], fundo_foto=F_ORANDO)

# 3. Foto + frase
render("03_espiritual", F_ORANDO, [
    ev("Rotulo", f"{{\\an7\\pos(60,880)}}{V}PRESB. RONALDO"),
    ev("Titulo", f"{{\\an7\\pos(56,915)\\fs96}}O MAIOR PROBLEMA DA\\NHUMANIDADE HOJE É\\N{V}ESPIRITUAL."),
    barra(60, 1230),
], cartao=(*CARTAO, 0.5))

# 4. Texto
render("04_sinais", None, [
    ev("Rotulo", f"{{\\an7\\pos(80,250)}}{V}MATEUS 24"),
    ev("Titulo", f"{{\\an7\\pos(76,300)\\fs124}}NÃO BASTA\\NCONHECERMOS\\NOS SINAIS.\\NPRECISAMOS\\NCONHECER O\\N{V}SENHOR DOS SINAIS."),
    barra(80, 1110),
    ev("Texto", f"{{\\an7\\pos(80,1145)}}{CINZA}Presb. Ronaldo  ·  Deus tem um plano de redenção"),
    vertical("DEUS TEM UM PLANO DE REDENÇÃO"),
], fundo_foto=F_RONALDO)

# 5. Texto
render("05_governo", None, [
    ev("Rotulo", f"{{\\an7\\pos(80,250)}}{V}APOCALIPSE 21:1-5"),
    ev("Titulo", f"{{\\an7\\pos(76,300)\\fs124}}A HISTÓRIA NÃO\\NTERMINA EM CAOS,\\NMAS NO\\N{V}GOVERNO\\NDE DEUS."),
    barra(80, 1080),
    ev("Texto", f"{{\\an7\\pos(80,1115)}}{CINZA}Presb. Ronaldo  ·  Deus tem um plano de redenção"),
    vertical("DEUS TEM UM PLANO DE REDENÇÃO"),
], fundo_foto=F_ORANDO)

# 6. Ceia
render("06_ceia", F_CEIA, [
    ev("Rotulo", f"{{\\an7\\pos(60,880)}}{V}CEIA DO SENHOR"),
    ev("Titulo", f"{{\\an7\\pos(56,915)}}JESUS ME\\N{V}SUBSTITUIU."),
    barra(60, 1180),
    ev("Texto", f"{{\\an7\\pos(60,1205)}}{CINZA}E eu vivo pra glória dele.\\N{{\\fs30}}Presb. Daniel  ·  1 Coríntios 11"),
], cartao=(*CARTAO, 0.35))

# 7. Encerramento
render("07_final", None, [
    ev("Titulo", f"{{\\an5\\pos(540,820)\\fs92}}SALVE E COMPARTILHE\\NCOM ALGUÉM QUE\\N{V}PRECISA OUVIR ISSO."),
    ev("Texto", f"{{\\an5\\pos(540,1090)}}{CINZA}@igrejalivres_em_cristo"),
    ev("Rotulo", f"{{\\an5\\pos(540,1250)\\fs24\\c&H8C8C8C&}}IGREJA LIVRES  ·  JOÃO 8:36"),
], fundo_foto=F_RONALDO, logo=(300, 290))
