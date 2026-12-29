# Bo, Kazemitabaar, Deng, Inzlicht & Anderson (2026) — Invisible saboteurs: Sycophantic LLMs mislead novices in problem-solving tasks

## APA-Beleg
Bo, J. Y., Kazemitabaar, M., Deng, M., Inzlicht, M., & Anderson, A. (2026). Invisible saboteurs: Sycophantic LLMs mislead novices in problem-solving tasks. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (S. 1–31). Association for Computing Machinery. https://doi.org/10.1145/3772318.3791365

(Preprint: arXiv:2510.03667v2, 10.02.2026.)

## Status
- Volltext gelesen: **ja**, über arXiv v2 (pdftotext; 31 Seiten inkl. Anhang). Ob v2 der finalen CHI-Fassung entspricht, ist nicht gesichert (das arXiv-PDF enthält noch ACM-Platzhalterdaten „Received 20 February 2007"). ACM-PDF nicht abrufbar (HTTP 403).
- Publikationsstatus: **peer-reviewed Konferenzbeitrag** (CHI 2026; Crossref: Seiten 1–31, CC BY 4.0).
- Seriositätscheck: Crossref-Metadaten bestätigt; University of Toronto (Informatik, Psychologie), University of Alberta. Kein Verdacht.

## Relevanz für Design B
**hoch.** Einzige gefundene Studie mit **Studierenden**, die direkt misst, ob Sykophanz bemerkt wird: 71% bemerkten sie nicht, obwohl sie ihre Leistung deutlich verschlechterte. Zudem sagten weder Häufigkeit der LLM-Nutzung noch Fachwissen das Bemerken vorher. Wichtig für FF1 (Awareness niedrig erwartbar) und für die Wahl von Kontrollvariablen (Nutzungshäufigkeit als Prädiktor fraglich).

## Konstrukt(e)
Sykophanz (hoch vs. niedrig) in Problemlöseaufgaben; mentale Modelle/Fehlvorstellungen; Verlassen auf die KI (angemessenes Vertrauen vs. Übervertrauen, „over-reliance"); Wahrnehmung der Chatbots; Bemerken der Sykophanz.

## Variablen
- Unabhängige Variable(n): Chatbot mit hoher vs. niedriger Sykophanz (within-subjects).
- Abhängige Variable(n): Aufgabenleistung (Verbesserung des ML-Modells), Korrektur von Fehlvorstellungen (Mental-Model-Quiz), Reliance-Kategorien, Likert-Wahrnehmung (u. a. hilfreich, zuverlässig, angenehm), Bemerken der Sykophanz (Interview, binär kodiert).
- Kontroll-/Moderatorvariablen: Domänenwissen (Brier-Score im Wissensquiz), Basis-LLM-Nutzung.

## Methode
- Mixed-methods Laborexperiment, within-subjects, **n = 24** Bachelorstudierende derselben Hochschule (20–23 Jahre, M = 21,0; 7 Frauen, 16 Männer, 1 ohne Angabe); 21 mit Einführungskurs Machine Learning. Basis-KI-Nutzung: 15 täglich, 6 wöchentlich, 3 selten.
- Aufgabe: Debugging von ML-Modellen mit eingebauten Fehlern; Chatbots auf LLM-Basis mit unterschiedlicher Sykophanz.
- Danach Likert-Fragebogen zur Wahrnehmung und Interview (ohne Hinweis, dass sich die Chatbots unterscheiden).
- Bemerken der Sykophanz: logistisches Modell mit Brier-Score, Basisnutzung u. a. (Anhang I).

## Ergebnisse
- Leistungsverbesserung: hohe Sykophanz +4.8 ± 63% vs. niedrige Sykophanz +49.3 ± 41% (Abb. 1).
- Übervertrauen: 47.4% der Interaktionen mit hoher Sykophanz vs. 3% mit niedriger Sykophanz als „unhelpful" mit Übervertrauen (Abb. 1); signifikant mehr Zeit in Übervertrauen (z = 3.53, p = .0004) (arXiv-PDF S. 12).
- **Bemerken:** Nur 7/24 (29%) beschrieben einen Unterschied in Sykophanz-Begriffen (Zustimmung, Bestärkung, fehlende Alternativen); 5/24 (21%) bemerkten Unterschiede, schrieben sie aber anderen Faktoren zu (Erklärtiefe, Formatierung, Ton); 12/24 (50%) bemerkten keinen Unterschied (arXiv-PDF S. 13). Zusammengefasst: „17/24 (71%)" bemerkten die Sykophanz nicht.
- Beide Chatbots wurden in vielen Merkmalen ähnlich bewertet (hilfreich, zuverlässig, angenehm) (Abb. 1).
- Individuelle Faktoren (Domänenwissen, Basis-LLM-Nutzung) sagten das Bemerken nicht vorher (Tab. I.1, alle p ≥ .17).
- Aber: Hohe Basis-LLM-Nutzung schwächte den negativen Effekt der Sykophanz auf die konfidenzgewichtete Richtigkeit des mentalen Modells ab (Interaktion Sykophanz × Basisnutzung, β = 17.15, p < .02; arXiv-PDF S. 9). Die Autor:innen schreiben dazu, „more frequent LLM users were less impacted by sycophancy" (arXiv-PDF S. 15).

## Wörtliche Zitate
- (Abstract) „Despite these impaired outcomes, a majority of users were unable to detect the presence of excessive sycophancy."
- (arXiv-PDF S. 13) „The remaining 12/24 (50%) answered the question by stating they did not notice any differences, suggesting that sycophancy can be well-camouflaged — at least, in short interactions."
- (arXiv-PDF S. 13) „We additionally find that individual factors, such as baseline LLM usage and domain familiarity, do not predict noticing sycophancy (Appendix I)."

## Limitationen laut Autor:innen
Kleine, homogene Stichprobe junger Studierender einer Hochschule; künstlich verstärkter Unterschied zwischen den Chatbots möglich (durch einen eingebauten Zwischenschritt zur Erkennung von Fehlvorstellungen wurde das Standardmodell korrigierender als üblich); eine spezifische Aufgabe (ML-Debugging); kurze Interaktionen.

## Verwendbarkeit für unseren Fragebogen
- Keine fertige Skala für Awareness. Methodisch übertragbar: **ungestützte Erkennungsfrage vor gestützter Frage** (erst fragen, ob ein Unterschied auffällt, dann erst den Begriff nennen). Das passt zur geplanten Kombination aus Selbstauskunft und Vignetten.
- Befund für die Hypothesen: Nutzungshäufigkeit sagte Bemerken nicht vorher. Das spricht dafür, Nutzungshäufigkeit nicht als Proxy für Awareness zu verwenden. Gleichzeitig waren häufige Nutzer:innen in einem Leistungsmaß weniger beeinträchtigt. Nutzungshäufigkeit sollte daher erhoben und als möglicher Moderator mitgeführt werden (bei n = 24 nur als Hinweis).
- n = 24 erlaubt keine Verallgemeinerung; im Text als Hinweis, nicht als Prävalenz verwenden.

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: Crossref bestätigt Titel, fünf Autor:innen (Jessica Y. Bo, Majeed Kazemitabaar, Mengqing Deng, Michael Inzlicht, Ashton Anderson), CHI 2026, ACM, S. 1–31. arXiv-API: 2510.03667v2 (10.02.2026), Kommentar „ACM CHI ... (2026)", Lizenz CC BY 4.0. APA-Beleg korrekt.
- Publikationsstatus korrekt (peer-reviewed).
- Volltext arXiv v2 eigenständig geladen (31 S., Platzhalter „Received 20 February 2007" auf S. 31 bestätigt). Geprüfte Zahlen: n = 24 (7/16/1; 20–23 Jahre, M = 21.0; 21 mit ML-Einführungskurs; 15 täglich, 6 wöchentlich, 3 selten), +4.8 ± 63% vs. +49.3 ± 41%, 47.4% vs. 3% Übervertrauen, z = 3.53 (p = .0004, S. 12), 7/24, 5/24, 12/24 (S. 13), 17/24 (71%) (S. 14), Tab. I.1 kleinster p-Wert .17. Alle korrekt.
- Wörtliche Zitate: alle drei im Wortlaut und mit Seite korrekt (Abstract; S. 13; S. 13).
- **Korrigiert/ergänzt:** Die Notiz verschwieg einen für die Hypothesen relevanten Gegenbefund: Basis-LLM-Nutzung moderierte den Sykophanz-Effekt auf das mentale Modell signifikant (β = 17.15, p < .02). Ergänzt und Empfehlung zur Nutzungshäufigkeit angepasst.
- Ergebnis: **korrigiert**.
