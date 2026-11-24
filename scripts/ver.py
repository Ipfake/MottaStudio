# Propósito: ler e mudar o estado de um vídeo (<pasta>/_CLAUDE/projeto.json) sem abrir o arquivo inteiro.
# Usado por todas as skills edit-* (regras comuns, seção 2).
# Uso (da raiz):
#   py -3.12 scripts/ver.py <pasta> status                 etapas, cortes, pendências e alertas
#   py -3.12 scripts/ver.py <pasta> <bloco> [--json]       resumo de um bloco (ex.: cortes, midia) ou o bloco completo
#   py -3.12 scripts/ver.py <pasta> --item <id>            um item (corte, pendência...) pelo id
#   py -3.12 scripts/ver.py <pasta> --set <caminho> <valor>    ex.: --set midia.fps 30   (valor em JSON quando der)
#   py -3.12 scripts/ver.py <pasta> --etapa <etapa>=<status>
#   py -3.12 scripts/ver.py <pasta> --pendencia <etapa> "<texto>"
#   py -3.12 scripts/ver.py <pasta> --resolver <id>
import json
import os
import sys

ETAPAS = ["iniciar", "preparar", "trechos", "estilo", "montar", "entregar"]
STATUS = {"pendente", "em_andamento", "aguardando_aprovacao", "concluido", "nao_precisa"}


def caminho(pasta):
    return os.path.join(pasta, "_CLAUDE", "projeto.json")


def ler(pasta):
    p = caminho(pasta)
    if not os.path.exists(p):
        raise SystemExit(f"Sem estado: {p} não existe (vídeo não iniciado — rode a edit-iniciar).")
    return json.load(open(p, encoding="utf-8"))


def gravar(pasta, d):
    p = caminho(pasta)
    tmp = p + ".tmp"
    json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def valor(txt):
    try:
        return json.loads(txt)
    except Exception:
        return txt


def status(d):
    print(f"Projeto: {d.get('projeto')} · perfil: {d.get('perfil')} · vídeo: {d.get('video')}")
    print("Etapas: " + " → ".join(f"{e}:{d.get('etapas', {}).get(e, '?')}" for e in ETAPAS))
    cortes = d.get("cortes", [])
    if cortes:
        for c in cortes:
            print(f"  corte {c.get('id')}: {c.get('status', '?')} · estilo {c.get('estilo', '-')} · entrega {c.get('entrega', '-')}")
    else:
        print("Cortes: nenhum ainda")
    pend = [p for p in d.get("pendencias", []) if not p.get("resolvida")]
    print("Pendências: " + ("nenhuma" if not pend else ""))
    for p in pend:
        print(f"  {p['id']} [{p['etapa']}] {p['texto']}")
    # alertas simples: etapa adiante concluída com etapa anterior não concluída
    al = []
    et = d.get("etapas", {})
    for i, e in enumerate(ETAPAS):
        if et.get(e) == "concluido":
            for ant in ETAPAS[:i]:
                if et.get(ant) not in ("concluido", "nao_precisa"):
                    al.append(f"{e} concluída mas {ant} está '{et.get(ant)}'")
    for a in d.get("alertas", []):
        al.append(a)
    if al:
        print("Alertas:")
        for a in al:
            print("  " + a)


def main():
    if len(sys.argv) < 3:
        print(__doc__ or "uso: ver.py <pasta> status|<bloco>|--set|--etapa|--pendencia|--resolver|--item"); return
    pasta, cmd = sys.argv[1], sys.argv[2]
    d = ler(pasta)
    if cmd == "status":
        status(d)
    elif cmd == "--set":
        chaves, v = sys.argv[3].split("."), valor(sys.argv[4])
        alvo = d
        for k in chaves[:-1]:
            alvo = alvo.setdefault(k, {})
        alvo[chaves[-1]] = v
        gravar(pasta, d); print(f"{sys.argv[3]} = {json.dumps(v, ensure_ascii=False)}")
    elif cmd == "--etapa":
        e, s = sys.argv[3].split("=")
        if s not in STATUS:
            raise SystemExit(f"status inválido: {s} (use {sorted(STATUS)})")
        d.setdefault("etapas", {})[e] = s
        gravar(pasta, d); print(f"etapa {e} = {s}")
    elif cmd == "--pendencia":
        lst = d.setdefault("pendencias", [])
        pid = f"p{len(lst) + 1:02d}"
        lst.append({"id": pid, "etapa": sys.argv[3], "texto": sys.argv[4]})
        gravar(pasta, d); print(f"pendência {pid} criada")
    elif cmd == "--resolver":
        for p in d.get("pendencias", []):
            if p["id"] == sys.argv[3]:
                p["resolvida"] = True
        gravar(pasta, d); print(f"pendência {sys.argv[3]} resolvida")
    elif cmd == "--item":
        alvo = sys.argv[3]

        def busca(x):
            if isinstance(x, dict):
                if x.get("id") == alvo:
                    return x
                for v in x.values():
                    r = busca(v)
                    if r is not None:
                        return r
            elif isinstance(x, list):
                for v in x:
                    r = busca(v)
                    if r is not None:
                        return r
            return None
        print(json.dumps(busca(d), ensure_ascii=False, indent=1))
    else:
        bloco = d.get(cmd)
        if "--json" in sys.argv or not isinstance(bloco, (dict, list)):
            print(json.dumps(bloco, ensure_ascii=False, indent=1))
        elif isinstance(bloco, dict):
            for k, v in bloco.items():
                s = json.dumps(v, ensure_ascii=False)
                print(f"{k}: {s[:120]}{'…' if len(s) > 120 else ''}")
        else:
            for v in bloco:
                s = json.dumps(v, ensure_ascii=False)
                print(f"- {s[:140]}{'…' if len(s) > 140 else ''}")


if __name__ == "__main__":
    main()
