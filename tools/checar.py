#!/usr/bin/env python3
"""Suíte do Projeto 2040. Uso: python3 tools/checar.py  → última linha "OK n testes" ou "FALHOU".
Confere: o método e os 7 desafios existem, cada uma tem título e rodapé com o guia, nenhum número proibido (fatos.md do vídeo),
nenhuma promessa de idade errada, e a versão para imprimir está montada e atualizada."""
import re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FOLHAS = {
    "desafios": ["00-o-metodo", "01-isso-e-real", "02-o-robo-da-rotina", "03-teste-antes-de-gostar", "04-placar-do-esforco",
                 "05-meu-primeiro-robo", "06-o-que-os-outros-querem", "07-projeto-de-6-semanas"],
}
PROIBIDO = [r"McCoy", r"First Movers", r"cdt39qq", r"40\s*(a|-|–)\s*60\s*%", r"\bMIT\b(?!\.edu)", r"Stanford", r"neurocientist", r"viver até 100", r"garante"]
RODAPE = "https://linnoff88-dev.github.io/arckhe-projeto2040/guia/"
falhas, n = [], 0


def ok(cond, msg):
    global n
    n += 1
    if not cond:
        falhas.append(msg)


for trilha, nomes in FOLHAS.items():
    for nome in nomes:
        f = RAIZ / trilha / f"{nome}.md"
        ok(f.exists(), f"falta {f}")
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8")
        ok(t.startswith("# "), f"{nome}: sem título")
        ok(RODAPE in t, f"{nome}: sem rodapé do guia")
        if nome != "00-o-metodo":
            for campo in ("**Idade:**", "**Tempo:**", "**Material:**", "## A pergunta do mundo real", "## A missão", "## O placar", "## Para mostrar"):
                ok(campo in t, f"{nome}: falta {campo}")
        for p in PROIBIDO:
            ok(not re.search(p, t, re.I), f"{nome}: termo proibido /{p}/")

r = subprocess.run([sys.executable, str(RAIZ / "tools/montar_impressao.py")], capture_output=True, text=True)
ok(r.returncode == 0, f"montar_impressao falhou: {r.stderr[-300:]}")
imp = RAIZ / "desafios/imprimir/index.html"
ok(imp.exists(), "desafios/imprimir/index.html não existe")
if imp.exists():
    h = imp.read_text(encoding="utf-8")
    ok(len(re.findall(r'class="folha[ "]', h)) == sum(len(v) for v in FOLHAS.values()), "imprimir: número de folhas errado")
    ok("[ ]" not in h, "imprimir: caixa de marcar não convertida")

for m in falhas:
    print("✗", m)
print(f"OK {n} testes" if not falhas else f"FALHOU {len(falhas)} de {n}")
sys.exit(1 if falhas else 0)
