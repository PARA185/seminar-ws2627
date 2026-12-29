# Pitts et al. (2026) — Vertrauen und angemessenes Verlassen auf KI bei Studierenden

## APA-Beleg
Pitts, G., Rani, N., & Mildort, W. (2026). Trust and reliance on AI in education: AI literacy and need for cognition as moderators. In E. G. Blanchard, G. Chen, M. Chi, & S. Isotani (Hrsg.), *Artificial intelligence in education: 27th International Conference, AIED 2026, Seoul, South Korea, June 27–July 3, 2026, Proceedings, Part IV* (S. 409–423). Springer Nature Switzerland. https://doi.org/10.1007/978-3-032-29763-1_28

(Korrigiert bei Verifikation 2026-12-27: Die Proceedings-Fassung ist erschienen, Crossref: Buchkapitel, Lecture Notes in Computer Science, online 27.06.2026, S. 409–423, Hrsg. laut Crossref-Bucheintrag 10.1007/978-3-032-29763-1. LNCS-Bandnummer in Crossref nicht angegeben. Gelesen wurde nur der Preprint: Pitts, G., Rani, N., & Mildort, W. (2026). *Trust and reliance on AI in education: AI literacy and need for cognition as moderators* (arXiv:2604.01114v3). arXiv. https://arxiv.org/abs/2604.01114. Alle Seitenangaben unten beziehen sich auf den Preprint (S. 1–15), nicht auf die LNCS-Paginierung. Für Direktzitate mit Seitenzahl die LNCS-Fassung prüfen.)

## Status
- Volltext gelesen: ja (arXiv v3 vom 08.06.2026, 15 Seiten).
- Publikationsstatus: peer-reviewter Konferenzbeitrag (AIED 2026, Springer LNCS, DOI 10.1007/978-3-032-29763-1_28). Gelesen wurde der Preprint arXiv v3 (laut arXiv-Kommentar „Full paper accepted to the 27th International Conference on AI in Education (AIED 2026)"). Endfassung selbst nicht gelesen, Abweichungen möglich.
- Seriositätscheck: arXiv-Metadaten über arXiv-API geprüft; Autor:innen North Carolina State University und University of Florida; IRB-Prüfung (exempt). AIED ist eine etablierte Konferenz der International AI in Education Society. Kein Verdacht.
- Verwandt: Pitts, Rani, Mildort & Cook, „Students' reliance on AI in higher education: Identifying contributing factors" (OpenAlex: Communications in Computer and Information Science, 2026, https://doi.org/10.1007/978-3-032-12773-0_9), nicht gelesen.

## Relevanz für Design B
hoch. Behaviorales Experiment mit 432 Studierenden: Höheres Vertrauen in einen KI-Assistenten geht mit schlechterer Unterscheidung zwischen richtigen und falschen KI-Empfehlungen einher (Überverlassen). KI-Kompetenz und Need for Cognition moderieren den Zusammenhang. Liefert damit Evidenz, dass Vertrauen ein zentraler Prädiktor für fehlendes Prüfverhalten ist, und benennt NFC als sinnvolle Kontrollvariable.

## Konstrukt(e)
- Appropriate reliance (angemessenes Verlassen: richtige KI-Empfehlungen annehmen, falsche ablehnen), Overreliance, Underreliance
- Vertrauen in den KI-Assistenten (post-task)
- KI-Kompetenz (AI literacy), Need for Cognition (NFC), Programmier-Selbstwirksamkeit, Programmierkompetenz
- Theoretischer Rahmen: Kosten-Nutzen-Abwägung beim Verifizieren (Vasconcelos et al., 2023), Dual-Process (System 1/2), Automation Bias

## Variablen
- Unabhängige Variable(n): Post-task-Vertrauen in den KI-Assistenten
- Abhängige Variable(n): Appropriate reliance (Anteil angemessener Entscheidungen über 14 Aufgaben); zusätzlich Overreliance, Underreliance, Task accuracy
- Kontroll-/Moderatorvariablen: AI literacy, Need for Cognition, Programmier-Selbstwirksamkeit, Programmierkompetenz (je einzeln als Moderator)

## Methode
- Design: Laborexperiment in einer Sitzung, Within-Design mit 14 Python-Output-Vorhersageaufgaben; zu jeder Aufgabe eine KI-Empfehlung mit Begründung; 6 von 14 Empfehlungen absichtlich fehlerhaft (logische oder Syntaxfehler), 8 korrekt; Reihenfolge randomisiert; „Wizard of Oz": Erstempfehlungen vorprogrammiert, Rückfragen über gpt-3.5-turbo-0125 (Abschnitt 3.1).
- Stichprobe: N = 432 Bachelor-Studierende in Informatik-nahen Kursen, University of Florida (USA); Rekrutierung über Kursankündigungen, ggf. Kurscredit (Abschnitt 3.1).
- Instrumente: Alle Survey-Items 7-stufig (1 = Strongly Disagree bis 7 = Strongly Agree), Mittelwertbildung je Skala. Pre-task: Programmier-Selbstwirksamkeit, Programmierkompetenz, NFC, AI literacy, adaptiert aus früheren Arbeiten (zitiert werden u. a. die MAILS nach Carolus et al. 2023 und die 6-Item-NFC-Kurzform nach Lins de Holanda Coelho et al. 2020; welche Skala für welches Konstrukt genau verwendet wurde, ist im Text nicht eindeutig zugeordnet). Post-task: Vertrauen, adaptiert aus validierten Trust-Items (Pitts & Motamedi, 2025). Fragebogen auf OSF (Abschnitt 3.2, Fußnote 3).
- Reliabilität: alle Skalen Cronbachs α ≥ .70 (Einzelwerte nicht berichtet) (Abschnitt 3.2).
- Analyse: OLS-Regression (linear, quadratisch), Moderationsmodelle mit standardisierten Variablen, Simple Slopes, Johnson-Neyman (Abschnitt 3.3).

## Ergebnisse
(Abschnitt 4, Table 1 und 2)
- Appropriate reliance im Mittel 61.77 % (SD = 10.78); Task accuracy 61.21 % (SD = 10.93).
- Overreliance (Annahme fehlerhafter Empfehlungen) M = 86.03 % (SD = 25.52); Underreliance M = 2.37 % (SD = 8.27).
- Post-task-Vertrauen M = 5.01 (SD = 1.23) auf 1–7.
- Vertrauen korreliert negativ mit Appropriate reliance (r = −.42, p < .001) und Task accuracy (r = −.38, p < .001).
- AI literacy, NFC, Selbstwirksamkeit, Programmierkompetenz korrelieren nicht direkt mit Appropriate reliance (r = .03, .04, .02, −.04).
- Lineare Regression: b = −3.65, SE = 0.39, t(430) = −9.48, p < .001, R² = .173. Quadratisches Modell R² = .185; Abfall flacht bei hohem Vertrauen ab, kehrt sich aber nicht um (kein „optimales mittleres Vertrauen").
- Moderation (Table 2): AI literacy Interaktion b = −1.03, p = .014; NFC b = −0.99, p = .040; Programmier-Selbstwirksamkeit und -kompetenz nicht signifikant. Interpretation: Bei niedrigem Vertrauen verlassen sich Studierende mit höherer KI-Kompetenz bzw. NFC angemessener; der Vorteil schwindet mit steigendem Vertrauen (Abschnitt 5).

## Wörtliche Zitate
- „Results showed a non-linear relationship in which higher trust was associated with lower appropriate reliance, suggesting weaker discrimination between correct and incorrect recommendations." (Abstract, S. 1)
- „Here, underreliance was rare and overreliance was frequent, indicating that learners' interactions with generative AI is biased toward acceptance." (S. 11; grammatikalisch so im Original)
- „One possible explanation is that once students develop stronger trust in the system, even those who are generally more reflective or more familiar with AI may be less likely to verify suggestions in the moment." (S. 11)

## Limitationen laut Autor:innen
(S. 12)
- Aufgabenstruktur eng (14 kurze Annehmen/Ablehnen-Entscheidungen), Generalisierung auf offene, längere Aufgaben offen.
- Appropriate reliance eng an Aufgabengenauigkeit gekoppelt, kein Einblick in Denkprozesse.
- Selbstberichtsskalen erfassen breite Tendenzen, nicht unbedingt die konkret benötigten Prüffähigkeiten.

## Verwendbarkeit für unseren Fragebogen
- Inhaltlich: starke Begründung für die Hypothese „Vertrauen in KI → weniger Prüfverhalten" und für NFC und KI-Kompetenz als Moderatoren. Aber: KI-Kompetenz hatte keinen direkten Zusammenhang mit angemessenem Verlassen (r = .03). Passt zu Fernandes et al. (2026).
- Instrumente: Fragebogen laut Autor:innen auf OSF (https://osf.io/hgb78/, View-only-Link in Fußnote 3). Vor Übernahme dort Items prüfen. NFC-6-Item-Kurzform (Lins de Holanda Coelho et al., 2020) als ökonomische Kontrollvariable denkbar; für Deutsch alternativ die deutsche NFC-Kurzskala (Beißert et al., 2014), Quelle nicht gelesen, prüfen.
- Methodisch: Unsere Befragung misst Prüfverhalten nur selbstberichtet. Pitts et al. zeigen, dass beobachtetes Verhalten (86 % Annahme falscher Empfehlungen) stark vom Idealbild abweicht. Für die Limitationen von Design B wichtig.

## Verifikation (2026-12-27)

Unabhängige Prüfung (Halluzinationsschutz, Strang S2-KritischesDenken).

- Metadaten: arXiv v3 (08.06.2026, 15 S.) bestätigt. FEHLER korrigiert: Die Notiz behauptete, es gebe keine Proceedings-DOI. Crossref weist die publizierte Fassung aus (LNCS, AIED 2026 Proceedings Part IV, S. 409–423, DOI 10.1007/978-3-032-29763-1_28, online 27.06.2026). APA-Beleg auf die publizierte Fassung umgestellt, Preprint als gelesene Fassung vermerkt.
- Zahlen am Preprint bestätigt: N = 432, 14 Aufgaben (6 fehlerhaft, 8 korrekt), gpt-3.5-turbo-0125, Appropriate reliance 61.77 % (SD 10.78), Overreliance 86.03 % (SD 25.52), Underreliance 2.37 %, Trust M = 5.01, r = −.42 und −.38, b = −3.65, t(430) = −9.48, R² = .173/.185, Interaktionen −1.03 (p = .014) und −0.99 (p = .040), Korrelationen .03/.04/.02/−.04.
- Alle drei wörtlichen Zitate wortgleich gefunden (Abstract S. 1; S. 11). Seitenangaben beziehen sich auf den Preprint.
- Ergebnis: korrigiert (Publikationsstatus und APA-Beleg).
