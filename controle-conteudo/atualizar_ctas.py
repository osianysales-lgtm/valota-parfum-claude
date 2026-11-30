#!/usr/bin/env python3
"""Aplica a biblioteca de CTAs e as séries Parte 1 → Parte 2 no plano que já existe.

Uso (com o controle FECHADO):
  python3 atualizar_ctas.py           # CTAs novos nos posts não postados + séries (se ainda não houver)
  python3 atualizar_ctas.py --so-md   # só regera copy-viral-perfumes/conhecimento/ctas.md
"""
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

import ctas

BASE = Path(__file__).resolve().parent
DADOS = BASE / "dados" / "plano.json"
MD = Path("/Users/osianysales/Downloads/ClaudCode/squads/@valotaparfum") / "copy-viral-perfumes" / "conhecimento" / "ctas.md"


def main():
    estado = json.loads(DADOS.read_text(encoding="utf-8"))
    lib = estado["config"].get("cta_lib")  # a biblioteca editada na tela tem prioridade
    MD.write_text(ctas.markdown(lib), encoding="utf-8")
    print(f"OK: {MD}")
    if "--so-md" in sys.argv:
        return
    (DADOS.parent / "backups").mkdir(exist_ok=True)
    shutil.copy2(DADOS, DADOS.parent / "backups" / f"plano-antes-ctas-{datetime.now():%Y%m%d-%H%M%S}.json")
    posts = estado["posts"]
    lib = estado["config"].setdefault("cta_lib", ctas.biblioteca())
    novos = []
    if not any(p.get("serie") for p in posts):
        prox = max(p["id"] for p in posts) + 1
        novos = ctas.criar_series(posts, prox, lib=lib)
        posts.extend(novos)
    ctas.aplicar_ctas(posts, lib=lib)
    DADOS.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(1 for p in posts if (p.get("serie") or {}).get("parte") == 1)
    print(f"OK: CTAs aplicados · {n} séries · {len(novos)} pautas foram pro Banco de ideias")


if __name__ == "__main__":
    main()
