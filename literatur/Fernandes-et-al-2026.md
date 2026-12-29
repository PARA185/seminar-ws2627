# Fernandes et al. (2026) — AI makes you smarter but none the wiser (Metakognition und KI-Kompetenz)

## APA-Beleg
Fernandes, D., Villa, S., Nicholls, S., Haavisto, O., Buschek, D., Schmidt, A., Kosch, T., Shen, C., & Welsch, R. (2026). AI makes you smarter but none the wiser: The disconnect between performance and metacognition. *Computers in Human Behavior, 175*, Artikel 108779. https://doi.org/10.1016/j.chb.2025.108779

(Jahr: Crossref weist für die Heftfassung Februar 2026 aus; OpenAlex führt 2025 als Online-Jahr. APA 7 richtet sich nach dem Heftjahr, daher 2026. Vor Abgabe prüfen.)

Preprint: Fernandes, D., Villa, S., Nicholls, S., Haavisto, O., Buschek, D., Schmidt, A., Kosch, T., Shen, C., & Welsch, R. (2024). *Performance and metacognition disconnect when reasoning in human-AI interaction* (arXiv:2409.16708v2). arXiv. https://arxiv.org/abs/2409.16708

## Status
- Volltext gelesen: ja, aber **nur die Preprint-Fassung arXiv v2 (5.1.2025, mit Wasserzeichen „Unpublished working draft")**. Die publizierte CHB-Fassung war nicht zugänglich (ScienceDirect 403). Titel weicht ab; Zahlen und Formulierungen können in der Endfassung geändert sein. Seitenangaben unten beziehen sich auf den Preprint.
- Publikationsstatus: peer-reviewed Journalartikel (*Computers in Human Behavior*, Elsevier, Bd. 175, Feb. 2026); arXiv-Eintrag verweist per journal_ref auf „Volume 175, February 2026, 108779".
- Seriositätscheck: Elsevier, CHB hoch indexiert (SSCI), DOI über Crossref geprüft (2026-12-27), Autor:innenliste in Crossref und Preprint identisch (Aalto, LMU München, Bayreuth, HU Berlin). Kein Verdacht.

## Relevanz für Design B
hoch. Zeigt experimentell, dass KI-Nutzung zu Selbstüberschätzung führt und dass höhere selbstberichtete KI-Kompetenz (SNAIL) mit höherer Zuversicht, aber ungenauerer Selbsteinschätzung einhergeht. Das ist ein wichtiger Gegenbefund zur naheliegenden Hypothese „mehr KI-Kompetenz = kritischerer Umgang" und muss bei der Hypothesenbildung berücksichtigt werden.

## Konstrukt(e)
- Metakognitive Genauigkeit (Differenz zwischen geschätzter und tatsächlicher Leistung, ΔEP)
- Metakognitive Sensitivität (AUC, Δconf)
- Konfidenz (Mittel der Item-Konfidenzurteile)
- Dunning-Kruger-Effekt
- KI-Kompetenz (AI literacy) mit SNAIL: Technical Understanding (TU), Critical Appraisal (CA), Practical Application (PA)
- Interaktionsstrategien mit KI (qualitativ codiert)

## Variablen
- Unabhängige Variable(n): KI-Nutzung (Studie 1: alle mit ChatGPT, Vergleich mit Normstichprobe von Jansen et al.; Studie 2: randomisiert AI vs. no-AI); KI-Kompetenz (SNAIL, korrelativ)
- Abhängige Variable(n): Leistung in 20 LSAT-Logikaufgaben; geschätzte Leistung; Konfidenz pro Item (100-stufiger Slider „unsure" bis „certain"); metakognitive Genauigkeit und Sensitivität
- Kontroll-/Moderatorvariablen: Demografie (Alter, Geschlecht, Bildung, Englischkenntnisse, LSAT-Vorerfahrung); Studie 2 mit monetärem Anreiz für genaue Selbsteinschätzung

## Methode
- Design: zwei Online-Experimente; ChatGPT-4o (gpt-4o-2024-05-13) in eine Studienoberfläche eingebettet (Preprint S. 5–6).
- Studie 1: 274 rekrutiert (Prolific, USA, englischsprachig), nach Ausschlüssen N = 246 (114 weiblich, 130 männlich, 2 nicht-binär; Alter M = 39.85, SD = 14.53). Pflicht: mindestens ein Prompt pro Aufgabe. Dauer im Mittel 42 Minuten (Preprint S. 5–7).
- Studie 2: 500 rekrutiert (Prolific, USA), je 250 in AI- und no-AI-Gruppe; im Abstract N = 452 (nach Ausschlüssen). SNAIL nur in der AI-Gruppe erhoben (Preprint S. 3, Abschnitt 4.1).
- Instrumente: 20 LSAT-Logikaufgaben (aus Jansen et al.); Konfidenz-Slider je Aufgabe; Leistungsschätzung (absolut und Perzentil, Table 1); SNAIL („Scale for the assessment of non-experts' AI literacy", Laupichler et al.) mit 31 Items, drei Faktoren TU, CA, PA (Preprint S. 5).
- Reliabilität der SNAIL in dieser Stichprobe: im Preprint nicht gefunden.

## Ergebnisse
(aus Preprint v2)
- Leistung mit KI um etwa drei Punkte besser als in der Normstichprobe, aber Überschätzung der eigenen Leistung um etwa vier Punkte (Abstract, S. 1).
- Der Dunning-Kruger-Effekt verschwand mit KI-Nutzung (Abstract; Abschnitt 3.2.4).
- „higher AI literacy was linked to less accurate self-assessment" (Abstract). Korrelationen Studie 1 (Table 2, df = 243): SNAIL TU mit ΔEP r = 0.21 (p < .01) und mit geschätzter Leistung r = 0.17 (p < .01); alle drei SNAIL-Faktoren korrelieren positiv mit mittlerer Konfidenz (TU 0.13*, CA 0.25***, PA 0.24***); keine Korrelation zwischen SNAIL und tatsächlicher Leistung (TU −0.06, CA 0.06, PA 0.06). Autor:innen: „these correlations are rather small and should thus be interpreted with caution" (S. 11).
- Studie 2 (Table 4): SNAIL TU mit ΔEP r = 0.20**, SNAIL CA mit ΔEP r = 0.14*; Muster repliziert.
- Interaktionsstrategien (Studie 1, Table 3, S. 14–15; qualitativ codiert aus der offenen Frage „Please describe how you used the AI Chatbot", also Selbstbeschreibung, keine Verhaltensmessung): 58.94 % (145 von 246) verließen sich stark auf die KI („blindly trusted"), kopierten Fragen ohne kritische Prüfung; 12.60 % (31) sahen die KI als Kollaborationspartner; 21.54 % (53) nutzten sie nur als ergänzendes Werkzeug zur Verifikation eigener Antworten; 6.91 % (17) unklar/keine Nutzung (im Fließtext steht abweichend 6.5 %).
- ChatGPT-4o allein lag bei 68.25 % korrekt (S. 20).

## Wörtliche Zitate
(Preprint v2, nicht mit Endfassung abgeglichen)
- „Interestingly, higher AI literacy was linked to less accurate self-assessment." (Abstract, S. 1)
- „Participants with more technical knowledge of AI were more confident but less precise in judging their own performance." (Abstract, S. 1)
- „The majority of participants demonstrated a high level of trust in AI, often accepting its suggestions without further inquiry." (S. 14)
- „Fifth, AI literacy was self-reported, which raises the same challenges inherent to the DKE: individuals with limited knowledge may overestimate their expertise." (S. 21)

## Limitationen laut Autor:innen
(Abschnitt 5.3, Preprint)
- Fehlender DKE könnte bedeuten, dass alle gleich „unaware" wurden.
- LSAT-Aufgaben eng; mögliche Überlappung mit Trainingsdaten der KI.
- KI-Kompetenz nur selbstberichtet; Selbstüberschätzung möglich.
- Pflicht zu mindestens einem Prompt pro Aufgabe ist keine natürliche Nutzung.
- Keine Langzeitbetrachtung.

## Verwendbarkeit für unseren Fragebogen
- SNAIL (Laupichler et al.) ist eine von deutschen Autor:innen (Bonn) entwickelte Skala für Laien; Originalquelle separat prüfen (31 Items, Faktor „Critical Appraisal" passt zu unserem Thema). Für eine kurze Online-Befragung eher zu lang; Alternative MAILS-Kurzform (siehe Koch et al., 2024).
- Inhaltlich: Hypothese H(KI-Kompetenz → Prüfverhalten) nicht naiv positiv formulieren. Fernandes et al. zeigen, dass selbstberichtete KI-Kompetenz mit Überzuversicht einhergehen kann. Vorschlag: KI-Kompetenz und Sykophanz-Bewusstsein getrennt messen.
- Idee für Kontrollitem: Selbsteinschätzung „Wie gut kann ich falsche KI-Antworten erkennen?" ist anfällig für genau diese Überschätzung. In der Diskussion als Limitation einplanen.
- Zitation: für Zahlen vor Verwendung die publizierte Fassung prüfen (Bibliothekszugang FH Steyr).

## Verifikation (2026-12-27)

Unabhängige Prüfung (Halluzinationsschutz, Strang S2-KritischesDenken).

- Metadaten: Crossref bestätigt neun Autor:innen, Titel, *CHB* 175, Artikel 108779, Heft Februar 2026. APA-Beleg korrekt. arXiv-Eintrag 2409.16708 verweist per journal_ref und DOI auf die CHB-Fassung.
- Preprint v2 (05.01.2025) heruntergeladen. Zahlen bestätigt: 274 → 246, 114/130/2, Alter 39.85 (14.53), 42 min, Studie 2: 500 rekrutiert, 452 ausgewertet, SNAIL 31 Items, Table 2 (TU–ΔEP 0.21**, TU–Estimate 0.17**, Konfidenz 0.13*/0.25***/0.24***, df = 243), Table 4 (TU 0.20**, CA 0.14*), Table 3 (58.94 %/12.60 %/21.54 %/6.91 %, Fließtext 6.5 %), ChatGPT-4o 68.25 %.
- PRÄZISIERUNG: Die 58.94 % beruhen auf qualitativer Codierung der Selbstbeschreibungen (offene Frage), nicht auf beobachtetem Verhalten. In der Notiz ergänzt. Die Kurzaussage „58.94 % übernahmen KI-Antworten ungeprüft" ist so zu stark und sollte lauten: „58.94 % beschrieben ihre Nutzung so, dass sie als blindes Vertrauen (Copy-Paste ohne Prüfung) codiert wurde".
- Wörtliche Zitate: alle vier wortgleich im Preprint gefunden (S. 1, S. 14, S. 21). ACHTUNG: Das publizierte CHB-Abstract (über OpenAlex) formuliert anders: „Interestingly, higher AI literacy correlated with lower metacognitive accuracy, suggesting that those with more technical knowledge of AI were more confident but less precise in judging their own performance." Beim Zitieren der CHB-Fassung diesen Wortlaut verwenden, nicht den Preprint-Wortlaut.
- Ergebnis: korrigiert (Präzisierung, Zitathinweis).
