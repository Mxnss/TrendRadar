"""Radar : traduit les libellés de TrendRadar (fr ou en) avant l'exécution.

Usage : python radar/apply_i18n.py fr   (ou en ; zh = ne rien changer)
Ne touche que les fichiers d'affichage, et jamais les lignes d'expressions régulières.
"""
import sys, pathlib, py_compile
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from i18n_map import M

FILES = [
    "trendradar/ai/formatter.py", "trendradar/notification/renderer.py",
    "trendradar/notification/splitter.py", "trendradar/notification/senders.py",
    "trendradar/notification/batch.py", "trendradar/notification/formatters.py",
    "trendradar/report/html.py", "trendradar/report/rss_html.py",
    "trendradar/report/formatter.py", "trendradar/report/helpers.py",
]

def main(lang: str) -> None:
    if lang not in ("fr", "en"):
        print(f"i18n : langue {lang!r}, rien à faire"); return
    idx = 0 if lang == "fr" else 1
    keys = sorted(M, key=len, reverse=True)
    root = pathlib.Path(__file__).resolve().parent.parent
    for rel in FILES:
        p = root / rel
        if not p.exists():
            continue
        out = []
        for line in p.read_text(encoding="utf-8").splitlines(keepends=True):
            if "re.sub" not in line and "re.compile" not in line and "re.split" not in line:
                for k in keys:
                    if k in line:
                        line = line.replace(k, M[k][idx])
            out.append(line)
        p.write_text("".join(out), encoding="utf-8")
        py_compile.compile(str(p), doraise=True)
    print(f"i18n : libellés traduits ({lang})")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "fr")
