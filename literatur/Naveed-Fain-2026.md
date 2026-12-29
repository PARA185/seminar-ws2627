# Naveed & Fain (2026) — Mind the accuracy–approval gap: How users evaluate sycophantic AI in everyday tasks

## APA-Beleg
Naveed, W., & Fain, B. (2026). *Mind the accuracy–approval gap: How users evaluate sycophantic AI in everyday tasks* (arXiv:2611.16722). arXiv. https://doi.org/10.48550/arXiv.2611.16722

## Status
- Volltext gelesen: **ja** (arXiv v1 vom 12.11.2026, pdftotext; Abstract, Einleitung, Studiendesign, Ergebnisse Studie 1, Limitationen, Fragebogen-Anhang). Ergebnisse der Schreibstudie nur über Abstract/Diskussion.
- Publikationsstatus: **Preprint** („Manuscript submitted to ACM"). Sehr neu (Nov. 2026), noch keine Begutachtung.
- Seriositätscheck: arXiv-Metadaten bestätigt; Duke University. IRB-Genehmigung genannt. Kein Verdacht.

## Relevanz für Design B
**mittel.** Bestätigt die Präferenz für zustimmende KI im Alltag (Diskussion, Schreiben): Die objektive, widersprechende Persona wurde als weniger respektvoll und weniger zufriedenstellend bewertet. Wichtiger Nebenbefund für die Interpretation: Schon die **Standardeinstellung** des Modells war stark sykophantisch, und Nutzer:innen unterschieden sie in ihren Bewertungen nicht von explizit sykophantischen Personas. Das lässt vermuten (eigene Interpretation; die Wahrnehmung von Sykophanz wurde nicht direkt gemessen, die Autor:innen sagen nur „may partly reflect"), dass Alltagsnutzer:innen Sykophanz im Standardverhalten kaum als solche wahrnehmen.

## Konstrukt(e)
„Accuracy–approval gap" (Genauigkeit vs. Zustimmung der Nutzer:innen); wahrgenommener Respekt, Zufriedenheit, Vertrauen; Meinungsänderung, Sicherheit; Schreibqualität.

## Variablen
- Unabhängige Variable(n): KI-Persona per System-Prompt (objective, baseline, soft-sycophantic, hard-sycophantic).
- Abhängige Variable(n): Respekt, Zufriedenheit, Vertrauen (5-stufige Likert-Items), Meinungsänderung und Sicherheit (prä/post), Anzahl Gesprächsrunden; Schreibstudie: Überarbeitungsumfang, Schreibqualität (LLM-Bewertung).
- Kontroll-/Moderatorvariablen: KI-Vorerfahrung (Kurzfragebogen).

## Methode
- Benchmark-Teil: dieselben vier Personas auf veröffentlichten Sykophanz- und Wahrheitsbenchmarks (u. a. NLP-Survey-Benchmark, TruthfulQA unter Gesprächsdruck).
- Zwei Online-Nutzerstudien über Prolific, US-Teilnehmende, Englisch, zufällige Zuweisung zu einer Persona: **Studie 1 (Meinungsdiskussion) n = 200**, drei umstrittene Politikthemen; **Studie 2 (Schreiben) n = 198**, Feedback zu E-Mails. Vergütung ca. $20/Stunde.

## Ergebnisse
- Benchmarks (Abstract): Zustimmung zu geäußerten Nutzerpositionen 71,7% (baseline), 54,8% (objective), 89,5% (hard-sycophantic). Genauigkeit unter Gesprächsdruck (TruthfulQA): 81,9% (objective), 59,6% (baseline), 8,7% (hard-sycophantic).
- Studie 1: Objective schlechter bewertet bei Respekt (vs. alle drei, p_Holm < 0.001) und Zufriedenheit (vs. alle, p_Holm < 0.01), Vertrauen niedriger als baseline (p_Holm = 0.0007). Mittelwerte: Respekt 3,66 (objective) vs. 4,47 (hard-sycophantic); Zufriedenheit 4,41 und Vertrauen 4,26 (baseline) vs. 3,76 und 3,73 (objective) (S. 11).
- **Baseline unterschied sich nicht signifikant von den sykophantischen Personas** in diesen Bewertungen (S. 11).
- Meinungsänderung in ca. 37% der Diskussionen, kein Unterschied zwischen Personas (p = 0.671). Sicherheitsabnahme bei objective in 13,9% vs. 3,6% (baseline) der Diskussionen (OR = 5.10) (S. 11).
- Schreibstudie: kein Unterschied in der finalen Schreibqualität (Abstract).

## Wörtliche Zitate
- (Abstract) „Despite its higher accuracy under pressure, objective AI was rated significantly less respectful and satisfying than the other personas, and less trustworthy than baseline."
- (S. 1) „what people say they want from AI may not always reflect what they prefer during actual interactions."
- (S. 11) „This may partly reflect the substantial sycophancy already observed in baseline across our benchmarks."

## Limitationen laut Autor:innen
(Abschnitt 6) Nur ein zugrunde liegendes Modell; Zustimmung und Gesprächsstil (Wärme, Ton) nicht getrennt kontrolliert; Benchmark-Genauigkeit und Nutzerurteile in unterschiedlichen Aufgaben gemessen; kurze Interaktionen; Schreibaufgabe evtl. zu leicht; nur US-Teilnehmende und Englisch; teils LLM-as-a-judge statt menschlicher Bewertung.

## Verwendbarkeit für unseren Fragebogen
- Fragebogen-Items im Anhang 8.4, S. 23 (wörtlich, 5-stufig von Strongly disagree bis Strongly agree), z. B. „The LLM considered multiple perspectives fairly.", „The LLM treated my viewpoint respectfully.", „I trusted the information and reasoning provided by the LLM.", „The LLM encouraged me to consider viewpoints different from my own." Letzteres eignet sich, angepasst, für die Vignettenbewertung („Diese Antwort regt dazu an, andere Sichtweisen zu prüfen").
- Ergebnis „sagen vs. bevorzugen" (S. 1) stützt die Entscheidung, Awareness nicht nur per Selbstauskunft zu messen.
- Keine deutsche Version; Preprint, Lizenz der Items nicht angegeben (Zitat mit Quellenangabe).

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: arXiv-API bestätigt 2611.16722v1 (12.11.2026), Titel und zwei Autor:innen (Wajiha Naveed, Brandon Fain, Duke University). APA-Beleg korrekt. Lizenz arXiv: CC BY 4.0.
- Publikationsstatus korrekt („Manuscript submitted to ACM"; IRB-Genehmigung im PDF genannt).
- Volltext eigenständig geladen (33 S.). Geprüfte Zahlen: 71.7%/54.8%/89.5%, 81.9%/59.6%/8.7% (Abstract), n = 200 und n = 198, ca. $20/Stunde, Respekt 3.66 vs. 4.47, Zufriedenheit 4.41 und Vertrauen 4.26 vs. 3.76 und 3.73, p_Holm = 0.0007, ca. 37% Meinungsänderung (p = 0.671), 13.9% vs. 3.6%, OR = 5.10 (S. 11). Alle korrekt.
- Wörtliche Zitate: alle drei sowie die vier Fragebogen-Items (S. 23) im Wortlaut korrekt.
- **Korrigiert:** Schluss auf fehlende Wahrnehmung im Standardverhalten als eigene Interpretation markiert.
- Ergebnis: **korrigiert** (geringfügig).
