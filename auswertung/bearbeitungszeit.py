"""
Wortzahl-basierte Schaetzung der Bearbeitungszeit fuer Fragebogen.md (Design B).
Stand: 2026-12-27. Aufruf: python3 bearbeitungszeit.py [Pfad zu Fragebogen.md]
Gezaehlt werden je Block alle Zitatzeilen (">") und die Spalte "Wortlaut" der Itemtabellen.
Annahmen (eigene Festlegung, im Pretest zu pruefen) siehe ANNAHMEN.
"""
import re
import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "Fragebogen.md"
text = path.read_text(encoding="utf-8")

# Aktionen je Block: (geschlossene Items, Vignettenentscheidungen, offene Felder, Seiten)
AKTIONEN = {
    1: (1, 0, 0, 2),    # EW01
    2: (3, 0, 0, 1),    # FI01, NU01, NU02
    3: (11, 0, 0, 2),   # PV01-05, AC01, PH01-05
    4: (4, 0, 0, 1),    # VT01-02, VA01-02
    5: (7, 0, 0, 1),    # NC01-05, KV01-02
    6: (0, 8, 0, 9),    # Einleitung + 8 Paare
    7: (2, 0, 0, 1),    # QW01: zwei Auswahlen
    8: (5, 0, 0, 1),    # SE01-05
    9: (3, 0, 0, 2),    # AW01-03
    10: (6, 0, 0, 1),   # SD01-06
    11: (4, 0, 1, 1),   # DM02-05 geschlossen, DM01 offen
    12: (1, 0, 0, 1),   # EN01 (EN02 freiwillig, 0 s)
    13: (0, 0, 0, 1),   # Dankseite
}
ANNAHMEN = {
    "Basis": dict(wpm=250, item=2, vignette=5, offen=5, seite=1),
    "vorsichtig": dict(wpm=180, item=3, vignette=8, offen=8, seite=2),
}
CODE = re.compile(r"^\|\s*(?:[A-Z]{2}\d{2}(?:_\d{2})?)\s*\|")


def woerter(zeile):
    zeile = re.sub(r"\*\*|\((s|a)\)", "", zeile)
    return len(zeile.split())


AUSKLAPPBAR = [0]
bloecke = re.split(r"\n## Block (\d+):", text)
ergebnis = {}
for i in range(1, len(bloecke), 2):
    nr = int(bloecke[i])
    inhalt = bloecke[i + 1].split("\n## Codebuch")[0]
    n = 0
    for zeile in inhalt.splitlines():
        if zeile.startswith(">") and "(ausklappbar)" in zeile:
            AUSKLAPPBAR[0] += woerter(zeile.lstrip(">").replace("(ausklappbar)", ""))
        elif zeile.startswith(">"):
            n += woerter(zeile.lstrip(">"))
        elif CODE.match(zeile):
            n += woerter(zeile.split("|")[2])
    if nr == 6:
        # Antwortfrage samt Optionen wird achtmal gezeigt, steht im Dokument aber nur einmal
        frage = re.search(r"### Antwortfrage je Paar.*?\n\n((?:>.*\n)+)", inhalt).group(1)
        n += 7 * sum(woerter(z.lstrip(">")) for z in frage.splitlines())
    ergebnis[nr] = n

print(f"{'Block':>5} {'Woerter':>8} " + " ".join(f"{k:>12}" for k in ANNAHMEN))
summen = {k: 0.0 for k in ANNAHMEN}
for nr in sorted(ergebnis):
    it, vg, off, s = AKTIONEN[nr]
    zeiten = []
    for k, a in ANNAHMEN.items():
        t = ergebnis[nr] / a["wpm"] * 60 + it * a["item"] + vg * a["vignette"] + off * a["offen"] + s * a["seite"]
        summen[k] += t
        zeiten.append(t)
    print(f"{nr:>5} {ergebnis[nr]:>8} " + " ".join(f"{t:>10.0f} s" for t in zeiten))
print(f"{'Summe':>5} {sum(ergebnis.values()):>8} " + " ".join(f"{summen[k] / 60:>8.1f} min" for k in ANNAHMEN))
# Kuerzungsreihenfolge laut Auswertungsplan: KSE-G (10), Quellenwahl (7), KI-Verstaendnis (Teil von 5)
for k in ANNAHMEN:
    a = ANNAHMEN[k]
    t10 = ergebnis[10] / a["wpm"] * 60 + 6 * a["item"] + a["seite"]
    t7 = ergebnis[7] / a["wpm"] * 60 + 2 * a["item"] + a["seite"]
    print(f"{k}: ohne KSE-G {(summen[k] - t10) / 60:.1f} min; ohne KSE-G und Quellenwahl {(summen[k] - t10 - t7) / 60:.1f} min")
for k, a in ANNAHMEN.items():
    print(f"{k}: ausklappbarer Datenschutztext ({AUSKLAPPBAR[0]} Woerter), falls vollstaendig gelesen: +{AUSKLAPPBAR[0] / a['wpm'] * 60:.0f} s")
    t10 = ergebnis[10] / a["wpm"] * 60 + 6 * a["item"] + a["seite"]
    print(f"{k}: Block 10 (KSE-G) allein {t10:.0f} s (Kalibrierung: laut Kemper et al., 2012, S. 19, 'deutlich weniger als eine Minute')")
