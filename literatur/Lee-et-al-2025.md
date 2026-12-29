# Lee et al. (2025) — GenAI und kritisches Denken bei Wissensarbeiter:innen

## APA-Beleg
Lee, H.-P., Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R., & Wilson, N. (2025). The impact of generative AI on critical thinking: Self-reported reductions in cognitive effort and confidence effects from a survey of knowledge workers. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems* (S. 1–22). Association for Computing Machinery. https://doi.org/10.1145/3706598.3713778

(Hinweis: Der Erstautor führt sich im Paper als „Hao-Ping (Hank) Lee". Crossref gibt Seiten 1–22 an; das PDF selbst spricht im ACM Reference Format von „23 pages". Vor Abgabe Seitenangabe im ACM DL final prüfen.)

## Status
- Volltext gelesen: ja (Autor:innen-Version, Microsoft Research: https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf; laut Kopfzeile identisch mit der in CHI 2025 publizierten Fassung). Seitenzahlen der Autor:innen-Version nicht im Text ausgewiesen, daher Belege per Abschnitt.
- Publikationsstatus: peer-reviewed Konferenzbeitrag (CHI '25, Yokohama, ACM), Open Access CC BY 4.0.
- Seriositätscheck: ACM, Top-Venue der HCI, DOI auflösbar (Crossref geprüft 2026-12-27), Metadaten stimmen. Kein Verdacht.

## Relevanz für Design B
hoch. Liefert die zentrale Befundlage, dass Vertrauen in die KI (task-spezifisch) negativ und Selbstvertrauen sowie Reflexionsneigung positiv mit selbstberichtetem kritischem Denken bei GenAI-Nutzung zusammenhängen. Die Operationalisierung (Kember-Inventar, angepasste Propensity-to-Trust-Skala, Ja/Nein-Item „kritisch gedacht?", Verifikationsstrategien) ist direkt auf eine Online-Befragung übertragbar.

## Konstrukt(e)
- „Perceived enaction of critical thinking" (wahrgenommenes Ausüben kritischen Denkens, explizit Verhaltens-/Manifestationsebene statt kritisches Denken „an sich", Abschnitt 1)
- Wahrgenommener Aufwand für kognitive Aktivitäten nach Bloom-Taxonomie (Knowledge, Comprehension, Application, Analysis, Synthesis, Evaluation)
- Task-Confidence: Vertrauen in sich selbst, in GenAI, in die eigene Fähigkeit zur Bewertung von KI-Output
- Reflexionsneigung (Tendency to reflect, als Proxy für Disposition zu kritischem Denken)
- Allgemeines Vertrauen in GenAI (Trust in GenAI)
- Qualitativ: Verifikationsstrategien, Motivatoren und Hemmnisse (Awareness, Motivation, Ability)

## Variablen
- Unabhängige Variable(n): Task-Typ (Creation / Information / Advice nach Brachman et al.), Confidence in self, Confidence in AI, Confidence in evaluation (je 1 Item pro Aufgabe, 5-stufig); Tendency to reflect; Trust in GenAI
- Abhängige Variable(n): (1) Perceived enaction of critical thinking (binär ja/nein pro Aufgabe); (2) sechs Aufwandsskalen (Bloom-Aktivitäten, 5-stufig von „much less effort" bis „much more effort", kodiert −2 bis +2, N/A möglich)
- Kontroll-/Moderatorvariablen: Geschlecht, Altersgruppe, Beruf (O*NET, dichotomisiert nach Automatisierungsrisiko); Participant-ID als Random Intercept

## Methode
- Design: Online-Querschnittsbefragung mit Critical-Incident-artigem Teil (je Person drei reale Beispiele von GenAI-Nutzung bei der Arbeit), quantitative Mixed-Effects-Modelle + qualitative Codierung der Freitexte (Abschnitt 3).
- Stichprobe: 333 Antworten, 14 wegen geringer Antwortqualität ausgeschlossen, N = 319 Wissensarbeiter:innen; 936 auswertbare Aufgabenbeispiele (374 Creation, 303 Information, 259 Advice) (Abschnitt 3.2, 3.3.1).
- Rekrutierung: Prolific, Einschlusskriterium GenAI-Nutzung bei der Arbeit mindestens einmal pro Woche; Vergütung GBP £10; Bearbeitungszeit im Mittel 43.19 Minuten (STD = 23.13).
- Land: international; Top-5 Wohnsitzländer UK 11.60 %, Kanada 7.84 %, USA 6.27 %, Südafrika 5.64 %, Polen 5.33 % (Table 3). Befragung nur auf Englisch.
- Demografie (Table 3): 159 Männer, 153 Frauen, 5 nicht-binär, 2 keine Angabe; Alter 18–24: 26.96 %, 25–34: 44.83 %. ChatGPT von 96.87 % genutzt.
- Instrumente:
  - Confidence-Items (je Aufgabe, 5-stufig, 1 „not at all confident" bis 5 „extremely confident"): „How confident are you in your ability to do this task without GenAI?" / „How confident are you in the ability of GenAI to do this task?" / „How confident are you, in the course of your normal work, in evaluating the output that AI produces for this task?" (Abschnitt 3.1.1).
  - Reflexionsneigung: Reflective Thinking Inventory von Kember et al. (2000), im Anhang A.1.2 Frage 7 mit 4 Items (5-stufig, Strongly disagree bis Strongly agree), z. B. „I often reflect on my actions to see whether I could have improved on what I did."
  - Trust in GenAI: sechs Items der Propensity to Trust Technology Scale (Jessup et al., 2019), „technology" durch „GenAI" ersetzt (Abschnitt 3.1.2; Anhang A.1.2 Frage 8, 5-stufig). Items: „Generally, I trust GenAI." / „GenAI helps me solve many problems." / „I think it's a good idea to rely on GenAI for help." / „I don't trust the information I get from GenAI." / „GenAI is reliable." / „I rely on GenAI."
  - Kritisches Denken: Ja/Nein-Frage pro Aufgabe + Freitext; vorab Sensibilisierung mit Beispielen entlang der Bloom-Taxonomie.
- Reliabilität: im Paper keine Cronbachs-Alpha-Werte gefunden (Suche im Volltext ergebnislos).
- Analyse: eine Random-Intercept-Logistikregression + sechs Random-Intercept-Linearregressionen; Benjamini-Hochberg-Korrektur über 98 Prädiktoren, korrigierte Schwelle p = 0.007 (Abschnitt 3.3.2).

## Ergebnisse
- Kritisches Denken wurde für 555 von 936 Beispielen (59.29 %) als ausgeübt berichtet; insgesamt wurden kritische Denkaktivitäten mit GenAI als weniger aufwendig wahrgenommen (Abschnitt 3.3.1, 4.2).
- Confidence in AI korreliert negativ mit wahrgenommenem kritischem Denken (β = −0.69, p < 0.001); Confidence in self (β = 0.26, p = 0.026) und Confidence in evaluation (β = 0.31, p = 0.046) positiv (Abschnitt 4.2.1, Table 4; nicht-standardisierte Koeffizienten, Log-Odds).
- Reflexionsneigung wirkt positiv (β = 0.52, p < 0.001); allgemeines Trust in GenAI hängt nicht signifikant mit dem Ausüben kritischen Denkens zusammen (β = −0.01, p = 0.967) (Abschnitt 4.2.2, Table 4). Erklärungsangebot der Autor:innen: aufgabenspezifisches Vertrauen bindet die Varianz.
- Trust in GenAI hängt aber negativ mit dem wahrgenommenen Aufwand für Evaluation zusammen (−0.24, p < 0.001) sowie für Knowledge (−0.12), Application (−0.17) und Analysis (−0.12) (Table 4).
- Task-Typ ohne Haupteffekt (Abschnitt 4.2.1).
- Verifikationsstrategien (qualitativ): „Verify information by cross-referencing external sources" (114/319), „Verify information by assessing referenced sources" (23/319), „Ensure quality through objective criteria" (125/319) (Abschnitt 4.1.2).
- Hemmnisse: Awareness (u. a. „trust and reliance on GenAI" 83/319, Aufgabe als trivial wahrgenommen 55/319), Motivation (Zeitmangel 44/319), Ability (Hürden beim Prüfen von KI-Antworten, z. B. fehlendes Domänenwissen, 58/319; Hürden beim Verbessern der Antwort 72/319) (Abschnitt 4.3.2).
- Verschiebung: von Informationssuche zu Informationsverifikation, von Problemlösen zu Integration von KI-Antworten, von Ausführung zu „task stewardship" (Abschnitt 6.2).

## Wörtliche Zitate
- „Specifically, higher confidence in GenAI is associated with less critical thinking, while higher self-confidence is associated with more critical thinking." (Abstract)
- „Qualitatively, GenAI shifts the nature of critical thinking toward information verification, response integration, and task stewardship." (Abstract)
- „We focus on “enaction” (i.e., actions that are signals or manifestations) of critical thinking rather than critical thinking per se, because critical thinking itself as a pure mental phenomenon is difficult for people to self-observe, reflect on, and report." (Abschnitt 1)
- „knowledge workers' confidence in AI doing the tasks indeed negatively correlates with their enaction of critical thinking" (Abschnitt 4.2.1)
- „Users often adopt a mental model that assumes AI is competent for simple tasks." (Abschnitt 4.3.2)

## Limitationen laut Autor:innen
(Abschnitt 6.3)
- Teilnehmende verwechselten teils geringeren Aufwand der GenAI-Nutzung mit geringerem Aufwand für kritisches Denken; mögliche ungenaue Selbstauskunft. Vorschlag: Think-Aloud oder aufgabenbasierte Messungen.
- Subjektives Selbstvertrauen muss nicht mit objektiver Expertise übereinstimmen.
- Nur englischsprachige Befragung.
- Stichprobe jünger und technikaffiner (wöchentliche GenAI-Nutzung).
- GenAI-Tools verändern sich schnell; grobe Task-Taxonomie.

## Verwendbarkeit für unseren Fragebogen
- Sehr gut übertragbar: (a) die drei Confidence-Items (könnten auf eine typische Studienaufgabe bezogen werden), (b) die sechs Trust-in-GenAI-Items (adaptiert nach Jessup et al., 2019; Originalquelle für Zitation prüfen), (c) Kember-Reflexionsitems als Kontrollvariable (Disposition), (d) Ja/Nein „kritisch gedacht?" plus Liste von Verifikationsstrategien (Gegenrecherche, Quellen prüfen, objektive Kriterien) als AV-Ideen.
- Keine deutsche Version im Paper. Übersetzung + Rückübersetzung nötig.
- Lizenz: Artikel CC BY 4.0; Items sind im Anhang veröffentlicht, Verwendung mit Zitation der Originalskalen (Kember et al., 2000; Jessup et al., 2019) unproblematisch, aber Original-Copyright der Skalen beachten.
- Wichtig für Design B: Lee et al. zeigen, dass allgemeines Vertrauen schwächer wirkt als aufgabenspezifisches Vertrauen. Das spricht dafür, Vertrauen sowohl allgemein als auch situationsbezogen zu messen.

## Verifikation (2026-12-27)

Unabhängige Prüfung (Halluzinationsschutz, Strang S2-KritischesDenken).

- Metadaten: Crossref bestätigt Autor:innen (Erstautor „Hao-Ping (Hank) Lee"), Titel, Proceedings CHI 2025, ACM, S. 1–22. APA-Beleg korrekt.
- Status: peer-reviewed, kein Verdacht.
- Volltext (Microsoft-Research-PDF, 23 S.) erneut heruntergeladen und geprüft. Zahlen bestätigt: N = 319 (333 minus 14), 936 Beispiele (374/303/259), 555 (59.29 %), 43.19 min (STD 23.13), GBP £10, Länderanteile Table 3, 96.87 % ChatGPT, BH-Schwelle 0.007 bei 98 Prädiktoren, Table 4: Confidence in AI −0.69, self 0.26 (p = .026), evaluation 0.31 (p = .046), Tendency to reflect 0.52, Trust in GenAI −0.01 (p = .967) bzw. Evaluation −0.24, Knowledge −0.12, Application −0.17, Analysis −0.12. Häufigkeiten 114/23/125, 83/55/44/58/72 bestätigt.
- Alle fünf wörtlichen Zitate wortgleich gefunden (Abstract, Abschnitt 1, 4.2.1, 4.3.2). Confidence-, Kember- und Trust-Items wortgleich.
- Ergebnis: ok, keine Korrektur nötig.
