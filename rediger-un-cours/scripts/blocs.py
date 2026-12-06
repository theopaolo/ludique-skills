"""Liste ou extrait les blocs de code d'un cours en Markdown.

    python3 -I blocs.py src/cours/sql-orm                 # inventaire par langage
    python3 -I blocs.py src/cours/sql-orm --lang sql      # chaque bloc avec fichier:ligne
    python3 -I blocs.py src/cours/sql-orm --lang ts --out /tmp/blocs

Avec --out, chaque bloc devient un fichier <chapitre>-<ligne>.<lang>, prêt à
être exécuté ou assemblé par un vérificateur propre au cours.
"""

import argparse
import collections
import re
import sys
from pathlib import Path

FENCE = re.compile(r"^(`{3,})(\S*)[^\n]*\n(.*?)^\1[ \t]*$", re.M | re.S)


def blocs(dossier):
    for page in sorted(Path(dossier).glob("*.md")):
        texte = page.read_text(encoding="utf-8")
        for m in FENCE.finditer(texte):
            ligne = texte.count("\n", 0, m.start()) + 1
            yield page, ligne, m.group(2) or "sans-langage", m.group(3)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("dossier")
    p.add_argument("--lang")
    p.add_argument("--out")
    a = p.parse_args()

    trouves = [b for b in blocs(a.dossier) if not a.lang or b[2] == a.lang]
    if not a.lang:
        for lang, n in collections.Counter(b[2] for b in trouves).most_common():
            print(f"{n:4}  {lang}")
        return
    if a.out:
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        for page, ligne, lang, code in trouves:
            (out / f"{page.stem}-{ligne}.{lang}").write_text(code, encoding="utf-8")
        print(f"{len(trouves)} blocs {a.lang} écrits dans {out}")
        return
    for page, ligne, _, code in trouves:
        print(f"--- {page}:{ligne}\n{code}")


if __name__ == "__main__":
    sys.exit(main())
