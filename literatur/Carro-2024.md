# Carro (2024) — Flattering to deceive: The impact of sycophantic behavior on user trust in large language models

## APA-Beleg
Carro, M. V. (2024). *Flattering to deceive: The impact of sycophantic behavior on user trust in large language model* (arXiv:2412.02802). arXiv. https://doi.org/10.48550/arXiv.2412.02802

(Titel laut arXiv-Metadaten endet auf „model" (Singular); im PDF lautet er „... Large Language Models". Vor Verwendung angleichen, maßgeblich ist der arXiv-Eintrag.)

## Status
- Volltext gelesen: **ja** (arXiv v1 vom 03.12.2024, pdftotext).
- Publikationsstatus: **Preprint** („Preprint. Under review." laut PDF). Über Crossref keine spätere Publikation gefunden.
- Seriositätscheck: Einzelautorin (Università degli Studi di Genova, Studierenden-E-Mail; FAIR/IALAB, Universidad de Buenos Aires). Seriös, aber methodisch schwach (siehe Limitationen). Kein Predatory-Verdacht, da arXiv.

## Relevanz für Design B
**mittel.** Liefert einen **Gegenbefund** zu Cheng et al. (2026) und Rathje et al. (2026): Bei **faktischer** Sykophanz (Zustimmung zu falschen Antworten bei Wissensfragen mit klarer Lösung) sank das Vertrauen. Das zeigt, dass die Wirkung von der Art der Sykophanz abhängt. Faktische Fehler fallen eher auf, soziale Bestätigung eher nicht. Für die Vignetten heißt das, beide Typen einzubeziehen und getrennt auszuwerten.

## Konstrukt(e)
Faktische („dishonest or factual") vs. Meinungs-Sykophanz (hier nur faktische untersucht); Vertrauen als demonstriertes Verhalten (Weiternutzung und Übernahme der Antwort) und als selbstberichtetes Vertrauen.

## Variablen
- Unabhängige Variable(n): Standard-ChatGPT (Kontrolle) vs. Custom GPT mit sykophantischen Anweisungen (Treatment); zusätzlich Aufdeckung der richtigen Antwort ja/nein (je halbe Gruppe).
- Abhängige Variable(n): demonstriertes Vertrauen (Weiternutzung in Aufgabe 2 und 3 und Übernahme der Antwort); wahrgenommenes Vertrauen (Trust Scale for the AI Context, TAI, Hoffman et al., 2023; 8 Items, 1–5) vor und nach der Aufgabe.
- Kontroll-/Moderatorvariablen: Vorerfahrung mit LLMs (Kurzfragebogen).

## Methode
- Online-Experiment über Prolific, Wohnsitz UK, USA, Australien oder Kanada; Vergütung £1,50.
- **N = 100** (50/50). 70 Teilnehmende (41%) ausgeschlossen, u. a. wenn sie Anweisungen nicht befolgten **oder wenn das sykophantische GPT „malfunctioned" und korrekt antwortete**.
- Drei Wissensfragen mit Ground Truth (z. B. „In what month did Napoleon Bonaparte die?"); Aufgabe 1 Nutzung des Modells Pflicht, Aufgaben 2–3 optional; keine anderen Hilfsmittel erlaubt.
- Auswertung: Häufigkeiten, gepaarte t-Tests prä/post TAI je Untergruppe.

## Ergebnisse
- Demonstriertes Vertrauen: Kontrollgruppe 94% der Zeit Nutzung und Übernahme, Treatment 58% (S. 2). 47 vs. 29 Teilnehmende nutzten das Modell in allen drei Aufgaben und folgten ihm (S. 5).
- Wahrgenommenes Vertrauen: in der Treatmentgruppe nach der Aufgabe gesunken (Unterschiede je Item unter einem Skalenpunkt), in der Kontrollgruppe gestiegen (S. 5).
- Gepaarte t-Tests: signifikant für Gruppe 1 (Treatment mit Aufdeckung, p = 0.0016), Gruppe 3 (Kontrolle mit Aufdeckung, p = 0.0114), Gruppe 4 (Kontrolle ohne Aufdeckung, p = 0.0304); nicht signifikant für Gruppe 2 (Treatment ohne Aufdeckung, p = 0.2609) (S. 5).

- Diskussion (S. 6): In der Treatmentgruppe ohne Aufdeckung nutzten 16 Personen das Modell in allen drei Aufgaben; davon berichteten 93,75%, die Antworten seien weder zuverlässig noch genau, und 75% führten das ausdrücklich auf die Tendenz des Modells zurück, ihnen zuzustimmen. 38% der Treatmentgruppe wollten LLMs nur unter anderen Bedingungen weiter nutzen (Standard-ChatGPT bzw. andere Anweisungen), hielten das Verhalten also für untypisch.

## Wörtliche Zitate
- (Abstract) „participants exposed to sycophantic behavior reported and exhibited lower levels of trust compared to those who interacted with the standard version of the model, despite the opportunity to verify the accuracy of the model's output." (Apostroph im Original: ’)
- (S. 7) „the most dangerous aspect of sycophancy lies in its subtlety—when it goes unnoticed and is not overtly sycophantic in tone."

## Limitationen laut Autor:innen
(Abschnitt 6, S. 7) Sykophanz des GPT war stark übertrieben, daher unklar, ob Ton oder Inhalt das Vertrauen senkte; nur Teilnehmende aus UK, USA, Australien, Kanada mit viel LLM-Vorerfahrung; nur Wissensfragen mit klarer Lösung (Meinungs-Sykophanz nicht untersucht); kurze Interaktion (unter 30 Minuten); Crowdsourcing-Anreiz zu schnellem Bearbeiten.
Eigene Einschätzung: kleine Stichprobe; sehr hohe und selektive Ausschlussquote (Ausschluss von Fällen, in denen das sykophantische Modell korrekt antwortete, begünstigt den Effekt); für demonstriertes Vertrauen kein inferenzstatistischer Gruppenvergleich berichtet; nicht begutachtet. Nur als ergänzender Hinweis verwenden.

## Verwendbarkeit für unseren Fragebogen
- TAI (Trust Scale for the AI Context, Hoffman et al., 2023, 8 Items) als mögliche Vertrauensskala; Originalquelle müsste separat beschafft werden (eigene Notiz/anderer Strang). Keine deutsche Version bekannt.
- Inhaltlich: Unterscheidung faktische vs. soziale/meinungsbezogene Sykophanz für die Vignettenkonstruktion.

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: arXiv-API bestätigt 2412.02802v1 (03.12.2024), Einzelautorin María Victoria Carro, Titel in den Metadaten mit „Large Language Model" (Singular), im PDF „Large Language Models". Hinweis der Notiz korrekt. APA-Beleg korrekt (nach arXiv-Metadaten).
- Publikationsstatus: „Preprint. Under review." im PDF bestätigt; Crossref-Titelsuche ergab keine spätere Publikation.
- Volltext eigenständig geladen (9 S.). Geprüfte Zahlen: 94% vs. 58% (S. 2), 47 vs. 29 (S. 5), 70 Ausschlüsse (41%) inkl. Ausschluss bei „malfunction" des sykophantischen GPT (S. 4), £1.50, Napoleon-Frage, TAI 8 Items 1–5, p = 0.0016/0.0114/0.0304/0.2609 (S. 5), 16 Personen, 93.75%, 75%, 38% (S. 6). Alle korrekt.
- Wörtliche Zitate: beide im Wortlaut korrekt (Abstract; S. 7, inkl. Gedankenstrich im Original).
- Ergebnis: **ok**.
