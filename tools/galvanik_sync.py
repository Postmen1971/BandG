#!/usr/bin/env python3
"""Übernimmt die Galvanik-Tipps und Neuheiten aus der Zeitung (Postmen1971/zeitung, galvanik.py) in index.html.

Aufruf:  python3 tools/galvanik_sync.py PFAD/zu/galvanik.py
Die Daten stehen in index.html zwischen /*GALVANIK-DATEN-START*/ und /*GALVANIK-DATEN-ENDE*/.
"""
import importlib.util, json, sys
from pathlib import Path

quelle = Path(sys.argv[1] if len(sys.argv) > 1 else "../zeitung/galvanik.py")
spec = importlib.util.spec_from_file_location("galvanik", quelle)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

tipps = [[s, t, x] for s, t, x in g.TIPPS]
neu = [list(x) for x in getattr(g, "INNOVATIONEN", [])]
block = ("/*GALVANIK-DATEN-START*/\n"
         f"    const GALVANIK_TIPPS={json.dumps(tipps, ensure_ascii=False)};\n"
         f"    const GALVANIK_NEU={json.dumps(neu, ensure_ascii=False)};\n"
         "    /*GALVANIK-DATEN-ENDE*/")
datei = Path(__file__).resolve().parent.parent / "index.html"
s = datei.read_text("utf-8")
a, b = s.index("/*GALVANIK-DATEN-START*/"), s.index("/*GALVANIK-DATEN-ENDE*/") + len("/*GALVANIK-DATEN-ENDE*/")
neu_s = s[:a] + block + s[b:]
if neu_s != s:
    datei.write_text(neu_s, "utf-8")
    print(f"aktualisiert: {len(tipps)} Tipps, {len(neu)} Neuheiten")
else:
    print(f"unverändert: {len(tipps)} Tipps, {len(neu)} Neuheiten")
