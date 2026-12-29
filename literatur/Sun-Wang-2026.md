# Sun & Wang (2026) — Be friendly, not friends: How LLM sycophancy shapes user trust

## APA-Beleg
Sun, Y., & Wang, T. (2026). Be friendly, not friends: How LLM sycophancy shapes user trust. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (S. 1–15). Association for Computing Machinery. https://doi.org/10.1145/3772318.3791079

(Preprint: arXiv:2502.10844, erstmals 15.02.2025; v3 vom 02.02.2026 entspricht laut ACM-Referenzblock der CHI-Fassung.)

## Status
- Volltext gelesen: **ja**, über arXiv v3 (enthält ACM-Referenz „CHI '26, April 13–17, 2026, Barcelona", CC BY 4.0). Die ACM-Seite selbst war nicht abrufbar (HTTP 403).
- Publikationsstatus: **peer-reviewed Konferenzbeitrag** (CHI 2026).
- Seriositätscheck: Crossref bestätigt Titel, Autor:innen (Yuan Sun, University of Florida; Ting Wang, Stony Brook University), Seiten 1–15. Kein Verdacht.

## Relevanz für Design B
**hoch.** Laut Autor:innen („to the best of our knowledge") erste nutzerzentrierte Studie zur Wahrnehmung von LLM-Sykophanz mit einer Zwei-Dimensionen-Unterscheidung: Haltungsanpassung (was gesagt wird) und Komplimente/Ton (wie es gesagt wird). Wichtig für die Vignetten: Offensichtliches Lob plus Anpassung wird als weniger authentisch erkannt. Anpassung in **neutralem Ton** wird dagegen als authentischer erlebt und erhöht das Vertrauen. Daraus lässt sich vermuten (eigene Schlussfolgerung, Erkennen wurde in der Studie nicht gemessen), dass Sykophanz ohne Schmeichelfloskeln schwerer zu erkennen ist.

## Konstrukt(e)
LLM-Sykophanz in zwei Dimensionen: „stance adaptation" (adaptive vs. consistent) und „conversational demeanor" (complimentary vs. neutral); psychologische Reaktanz, wahrgenommene Authentizität, soziale Präsenz; kognitives Vertrauen, affektives Vertrauen, Nutzungsabsicht.

## Variablen
- Unabhängige Variable(n): Haltung (adaptiv vs. konsistent) × Ton (komplimentierend vs. neutral), 2×2 between-subjects.
- Abhängige Variable(n): kognitives Vertrauen (7 Items, semantisches Differential, α = 0.96), affektives Vertrauen (4 Items, α = 0.87), Nutzungsabsicht (3 Items, α = 0.94); Einstellung zu autonomen Fahrzeugen prä/post (explorativ).
- Mediatoren: psychologische Reaktanz (Ärger 4 Items, α = 0.95; negative Kognitionen 4 Items, α = 0.89), soziale Präsenz (5 Items, α = 0.96), wahrgenommene Authentizität (3 umgepolte Items, α = 0.85).
- Kontrollvariablen: Vertrautheit mit LLMs (4 Items, α = 0.83), Einstellung zu KI (3 Items, α = 0.90), Themeninvolvement (5 Items, α = 0.95).

## Methode
- Online-Experiment, 250 US-Teilnehmende über Prolific, nach Qualitätskontrollen **N = 224** (57,0% männlich, 41,7% weiblich; Alter 18–69, M = 34,54). G*Power: mindestens 128 für mittleren Interaktionseffekt.
- Gespräch mit einem GPT-4o-basierten Agenten über autonome Fahrzeuge (gemeinsame Wissensbasis, Temperatur 0,3).
- Skalen 7-stufig (1 = Strongly Disagree bis 7 = Strongly Agree); CFA: AVE > .50.
- Auswertung: zweifaktorielle ANCOVAs, PROCESS-Mediationen (Modelle 4, 6, 7), offene Frage thematisch kodiert (Cohen's κ = .89).

## Ergebnisse
- Manipulationschecks erfolgreich (S. 7).
- Adaptive Haltung senkte die Reaktanz (M = 2.09 vs. 2.75; F(1, 217) = 8.61, p = .004) (S. 8).
- Komplimentierender Ton erhöhte die soziale Präsenz (M = 4.10 vs. 3.56; F(1, 217) = 6.44, p = .01); soziale Präsenz vermittelte höheres Vertrauen (S. 8).
- Interaktion auf Authentizität (F(1, 217) = 4.58, p = .033): Bei komplimentierendem Ton wirkte die konsistente Haltung authentischer (M = 4.03 vs. 3.55). Bei neutralem Ton wirkte die angepasste Haltung authentischer (M = 4.09 vs. 3.71) (S. 8).
- Keine signifikante Einstellungsänderung insgesamt (F(1, 217) = 0.720, p = .397) (S. 8).

## Wörtliche Zitate
- (Abstract) „complimentary LLMs that adapted their stance reduced perceived authenticity and trust, while neutral LLMs that adapted enhanced both, suggesting a pathway for manipulating users into over-trusting LLMs beyond their actual capabilities."
- (S. 1) „our understanding of how users perceive and interpret LLMs’ sycophantic behaviors remains significantly lacking."
- (S. 6) Authentizitäts-Item: „The LLM agent is pretending something just to please its users" (aus Skala, umgepolt; nach Quelle [70] im Paper)

## Limitationen laut Autor:innen
(Abschnitt 6) Thema autonome Fahrzeuge ist politisch wenig aufgeladen, Übertragbarkeit auf polarisierende Themen offen; nur positiver und neutraler Ton, kein negativer; neutraler Ton evtl. mit Formalität vermischt; Manipulationen evtl. stärker als im realen Gebrauch, also eingeschränkte ökologische Validität.

## Verwendbarkeit für unseren Fragebogen
- **Authentizitäts-Items (3, umgepolt, α = 0.85, S. 6):** „The LLM agent’s responses felt artificial to me", „The LLM agent’s messages seemed insincere", „The LLM agent is pretending something just to please its users". Für Vignetten gut anpassbar („Diese Antwort wirkt, als wolle sie mir nur gefallen"). Das wäre ein Item für wahrgenommene Sykophanz pro Vignette.
- **Vignettendesign:** 2×2-Logik (Ton × Haltung) übertragbar: Vignettenpaare sollten nicht nur „Lob vs. kein Lob" kontrastieren, sondern auch neutral formulierte Zustimmung enthalten. Sonst misst die Erkennungsaufgabe nur das Erkennen von Floskeln.
- LLM-Vertrautheit (4 Items, α = 0.83, S. 6–7): „I frequently use LLMs in my daily life", „I regularly rely on LLMs for tasks or information", „I have a good understanding of how LLMs work", „I can explain the capabilities and limitations of LLMs to others". Als Kontrollvariable nutzbar.
- Lizenz CC BY 4.0 (Paper). Keine deutsche Version.

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: Crossref bestätigt Titel, Yuan Sun und Ting Wang, CHI 2026, ACM, S. 1–15, Lizenz CC BY 4.0. arXiv-API: 2502.10844v3 (02.02.2026) trägt die DOI 10.1145/3772318.3791079; das PDF (15 S.) enthält den CHI-'26-Vermerk und die CC-BY-Erklärung. APA-Beleg korrekt.
- Publikationsstatus korrekt (peer-reviewed).
- Volltext eigenständig geladen. Geprüfte Zahlen: 250 rekrutiert, N = 224, 57.0%/41.7%, 18–69 Jahre, M = 34.54, G*Power 128, Temperatur 0.3, Reaktanz 2.09 vs. 2.75 (F = 8.61, p = .004), soziale Präsenz 4.10 vs. 3.56 (F = 6.44, p = .01), Authentizitäts-Interaktion F = 4.58, p = .033 (4.03 vs. 3.55; 4.09 vs. 3.71), Einstellungsänderung F = 0.720, p = .397, κ = .89, alle Reliabilitäten (0.96, 0.87, 0.94, 0.95, 0.89, 0.96, 0.85, 0.83, 0.90, 0.95), PROCESS-Modelle 4, 6, 7. Alle korrekt.
- Wörtliche Zitate: Abstractzitat, S.-1-Zitat und alle Itemformulierungen (Authentizität S. 6, LLM-Vertrautheit S. 6–7) im Wortlaut korrekt.
- **Korrigiert:** „Erste ... Studie" ist eine Selbstauskunft der Autor:innen und jetzt so gekennzeichnet. Die Folgerung „schwerer zu erkennen" ist eine eigene Schlussfolgerung (gemessen wurden Authentizität und Vertrauen, nicht Erkennung) und jetzt so markiert. Seitenangabe LLM-Vertrautheit S. 6–7.
- Ergebnis: **korrigiert**.
