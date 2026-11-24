# Propósito: converter a transcrição colada do YouTube (com rótulos de acessibilidade
# "1 hora, 1 minuto e 15 segundos") em linhas limpas "[HH:MM:SS] texto" e checar a ordem dos tempos.
import re
import sys

entrada, saida = sys.argv[1], sys.argv[2]
rot = re.compile(
    r"^(?:\d+:\d\d(?::\d\d)?)?"
    r"(?:(?P<h>\d+) horas?)?(?:, | e )?"
    r"(?:(?P<m>\d+) minutos?)?(?: e )?"
    r"(?:(?P<s>\d+) segundos?)?"
)
linhas, ruins, ant = [], [], -1
with open(entrada, encoding="utf-8-sig") as f:
    for bruto in f:
        bruto = bruto.rstrip("\n")
        if not bruto.strip():
            continue
        partes = bruto.split("\t", 1)
        corpo = partes[1] if len(partes) == 2 else partes[0]
        m = rot.match(corpo)
        if not m or not (m["h"] or m["m"] or m["s"]):
            ruins.append(bruto[:80])
            continue
        t = int(m["h"] or 0) * 3600 + int(m["m"] or 0) * 60 + int(m["s"] or 0)
        texto = corpo[m.end():].strip()
        if t < ant:
            ruins.append(f"fora de ordem: {bruto[:80]}")
        ant = t
        linhas.append((t, texto))


def fmt(t):
    return f"{t//3600:d}:{t%3600//60:02d}:{t%60:02d}"


with open(saida, "w", encoding="utf-8") as g:
    for t, tx in linhas:
        g.write(f"[{fmt(t)}] {tx}\n")
print(f"{len(linhas)} linhas; de {fmt(linhas[0][0])} a {fmt(linhas[-1][0])}")
print(f"{len(ruins)} linhas problemáticas")
for r in ruins[:10]:
    print("  ", r)
