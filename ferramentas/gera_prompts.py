#!/usr/bin/env python3
"""Gera PROMPTS.md a partir de metodo/metodo.json (fonte única: o estúdio lê o mesmo arquivo).
    python3 ferramentas/gera_prompts.py            escreve PROMPTS.md
    python3 ferramentas/gera_prompts.py --confere  sai 1 se o PROMPTS.md está desatualizado
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def texto():
    m = json.load(open(os.path.join(RAIZ, "metodo/metodo.json"), encoding="utf-8"))
    out = ["# Os 12 passos e os prompts prontos", "",
           "> Gerado de `metodo/metodo.json` por `ferramentas/gera_prompts.py`. Não edite à mão: edite o JSON.", "",
           f"**A ideia:** {m['ideia']}", "",
           "Preencha o que está entre [colchetes]. Mantenha o resto.", ""]
    for p in m["passos"]:
        out.append(f"- [{p['n']:02d} · {p['titulo']}](#{p['n']:02d}-{p['id']})")
    out.append("")
    for p in m["passos"]:
        out += [f'<a id="{p["n"]:02d}-{p["id"]}"></a>', f"## {p['n']:02d} · {p['titulo']}", "",
                f"**Por quê:** {p['por_que']}", "", f"**Onde roda:** {p['onde']}", ""]
        for pr in p["prompts"]:
            out += [f"### {pr['nome']}", "", "```text", pr["texto"], "```", ""]
        out += [f"**Confira:** {p['conferir']}", ""]
    return "\n".join(out)


def main():
    alvo = os.path.join(RAIZ, "PROMPTS.md")
    t = texto()
    if "--confere" in sys.argv:
        atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
        if atual != t:
            print("PROMPTS.md desatualizado: rode ferramentas/gera_prompts.py")
            return 1
        print("ok: PROMPTS.md em dia")
        return 0
    open(alvo, "w", encoding="utf-8").write(t)
    print("ok:", alvo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
