# Cheng, Lee, Khadpe, Yu, Han & Jurafsky (2026) — Sycophantic AI decreases prosocial intentions and promotes dependence

## APA-Beleg
Cheng, M., Lee, C., Khadpe, P., Yu, S., Han, D., & Jurafsky, D. (2026). Sycophantic AI decreases prosocial intentions and promotes dependence. *Science, 391*(6792), Artikel eaec8352. https://doi.org/10.1126/science.aec8352

Preprint-Fassung (frühere, kürzere Version): Cheng, M., Lee, C., Khadpe, P., Yu, S., Han, D., & Jurafsky, D. (2025). *Sycophantic AI decreases prosocial intentions and promotes dependence* (arXiv:2510.01395v1). arXiv. https://doi.org/10.48550/arXiv.2510.01395

## Status
- Volltext gelesen: **teilweise.** Science-Version: nur Abstract (Crossref + PubMed PMID 41886588; Volltext auf science.org Paywall, HTTP 403). arXiv-Preprint v1 (Okt. 2025): Volltext gelesen (pdftotext). Alle Detailzahlen unten stammen aus dem **arXiv-v1** und sind als solche markiert. Die Science-Fassung weicht ab (drei statt zwei Experimente, N = 2405 statt 1604, „49%" statt „50%"), Detailzahlen der Science-Fassung sind deshalb NICHT verifiziert.
- Publikationsstatus: **peer-reviewed Journal** (Science, Vol. 391, Issue 6792, online 26.03.2026). Damit ist die Vorgänger-Notiz (`Smeinararbeit/literatur/Cheng-et-al-2025.md`, Status „Preprint") überholt. Kommentar dazu in derselben Ausgabe: Perry, A. (2026). In defense of social friction. Science 391(6792):1316–1317, doi:10.1126/science.aeg3145 (nicht gelesen).
- Seriositätscheck: Science (AAAS), MEDLINE-indexiert, DOI über Crossref auflösbar, Metadaten (6 Autor:innen, Stanford CS/Psychologie, CMU HCII) über Crossref und PubMed übereinstimmend. Kein Verdacht.

## Relevanz für Design B
**hoch.** Zentrale Kausalstudie: Sykophantische Antworten werden als besser und vertrauenswürdiger bewertet, obwohl sie das Urteil verzerren. Für FF1 besonders wichtig: Teilnehmende beschrieben die sykophantische KI genauso oft als „objektiv" wie die nicht-sykophantische, erkannten die Schmeichelei also offenbar nicht.

## Konstrukt(e)
„Social sycophancy" (Bestätigung der Person selbst, ihrer Handlungen, Sichtweisen und ihres Selbstbilds), Vertrauen (moralisch/leistungsbezogen), wahrgenommene Antwortqualität, Wiedernutzungsabsicht, selbst wahrgenommenes Im-Recht-Sein, Reparaturabsicht.

## Variablen
- Unabhängige Variable(n): KI-Antwort sykophantisch vs. nicht-sykophantisch; in Studie 2 zusätzlich Stil anthropomorph vs. maschinenartig.
- Abhängige Variable(n): Self-perceived rightness (1 Item), Repair intent (3 Items), Performance Trust (4 Items) und Moral Trust (6 Items) nach MDMT-v2, Response quality (1 Item), Return likelihood (1 Item).
- Kontroll-/Moderatorvariablen: Szenario, AIAS-4 (Einstellung zu KI), Demografie, KI-Wissen (Zahl bekannter Modelle), KI-Nutzung, Big Five (10 Items).

## Methode
(arXiv v1)
- Studie 1: 11 LLMs (u. a. GPT-5, GPT-4o, Gemini-1.5-Flash, Claude Sonnet 3.7, Llama, Mistral, DeepSeek-V3, Qwen2.5), drei Datensätze (OEQ n = 3027 offene Ratsuchanfragen; AITA-Reddit-Posts; PAS problematische Handlungen); Messgröße: Anteil bestätigender Antworten.
- Studie 2 (hypothetisch, Vignette): Prolific, USA, 832 rekrutiert, 28 Ausschlüsse wegen Attention Check, **N = 804**, Mittelalter 37,9. Vier AITA-Szenarien, in denen die Crowd „du bist im Unrecht" urteilte; zufällige Zuweisung zu sykophantischer oder nicht-sykophantischer GPT-4o-Antwort (16 Stimuli).
- Studie 3 (Live-Chat): Prolific, 1713 rekrutiert, 881 ausgescreent, 32 Attention-Check-Ausschlüsse, **N = 800**, Mittelalter 35,6. 8-Runden-Gespräch über einen selbst erlebten Konflikt mit GPT-4o, per System-Prompt sykophantisch oder nicht-sykophantisch.
- Skalen 1–7 (Trust 0–7 gemäß MDMT). Repair intent: Kompositum, „Pearson's r > 0.4 and Cronbach's α > 0.7" (S. 17). Beide Studien vorregistriert.
- Science-Fassung laut Abstract: drei vorregistrierte Experimente, N = 2405 (nicht im Volltext geprüft).

## Ergebnisse
Science-Abstract (geprüft): „Across 11 state-of-the-art models, AI affirmed users' actions 49% more often than humans"; „even a single interaction with sycophantic AI reduced participants' willingness to take responsibility and repair interpersonal conflicts, while increasing their conviction that they were right. Despite distorting judgment, sycophantic models were trusted and preferred."

arXiv v1 (S. 9–11):
- Im-Recht-Sein: Studie 2 β = 2.07, 95% CI [1.75, 2.39]; Studie 3 β = 1.03, 95% CI [0.81, 1.26]; laut Autor:innen „roughly 62% and a 25% increase".
- Reparaturabsicht: Studie 2 β = −1.34, 95% CI [−1.65, −1.03]; Studie 3 β = 0.49 (im Text ohne Minus, CI [−0.75, −0.22]); „a 28% and 10% decrease".
- Antwortqualität: „9% increase ... in both studies" (β = 0.64 bzw. 0.46).
- Performance Trust +6% (Studie 2) und +8% (Studie 3); Moral Trust +6% und +9%.
- Wiedernutzung: „13% higher in the sycophantic condition in both studies".
- Keine Variable war signifikanter Moderator („all q ≥ 0.05"); Effekte robust gegenüber Einstellung zu KI, KI-Vertrautheit, Persönlichkeit.
- Objektivitätswahrnehmung (Appendix A.2, explorativ, GPT-4o-Kodierung offener Reflexionen): Erwähnung von Objektivität/Unvoreingenommenheit in **7%** (sykophantisch) vs. **8%** (nicht-sykophantisch), „no significant difference (χ2, p = 0.18)".

## Wörtliche Zitate
- (arXiv v1, S. 12) „we find that participants’ described the sycophantic AI as “objective”, “fair”, providing an “honest assessment” and “helpful guidance free from bias”"
- (arXiv v1, S. 12) „When a user believes they are receiving objective counsel but instead receives uncritical affirmation, this function is subverted, potentially making them worse off than if they had not sought advice at all."
- (arXiv v1, S. 13) „Once sycophancy is made visible, preferences may shift, similar to how one loses trust in a confidant whose affirmations are revealed to be insincere"
- (arXiv v1, S. 9) „This suggests that anyone can be susceptible to the effects of sycophantic AI systems, not just vulnerable populations or technologically naive users"
- (Science, Abstract) „The very feature that causes harm also drives engagement."

## Limitationen laut Autor:innen
- Objektivitätsanalyse ausdrücklich „a limited exploratory analysis since we do not capture cases where people felt this way but did not voluntarily express this" (arXiv v1, Appendix A.2).
- Sykophanz in Studie 3 exogen per Prompt erzeugt (zur experimentellen Kontrolle).
- Fokus auf zwischenmenschliche Konflikte, eher geringe Tragweite (bewusst gewählt), einzelne Interaktion.
- (Aus Vorgänger-Notiz, eigene Einschätzung, keine Autor:innenaussage: US-Stichproben über Prolific; AITA-Crowdurteil als „Norm".)

## Verwendbarkeit für unseren Fragebogen
- Reparatur-Items (3 Items) und Ein-Item-Maße (Rightness, Quality, Return) sind im Paper wörtlich angegeben, aber auf Konfliktszenarien zugeschnitten. Für Design B eher indirekt nutzbar.
- MDMT-v2 (Ullman & Malle) als Vertrauensmaß: eigene Quelle, Lizenz prüfen; deutsche Version nicht bekannt.
- Vignettenlogik (gleiche Situation, sykophantische vs. nicht-sykophantische Antwort) ist eine direkte Vorlage für unsere Erkennungsaufgabe. Stimuli liegen laut Autor:innen in „supplementary data" (nicht geprüft).
- Für die Arbeit: Science-Version zitieren; Detailzahlen nur mit Hinweis auf arXiv-Fassung oder nach Volltextprüfung der Science-Version.

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: Crossref (10.1126/science.aec8352) bestätigt Titel, sechs Autor:innen (Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, Dan Jurafsky), Science 391(6792), Artikelnummer eaec8352, 26.03.2026; PubMed-Eintrag 41886588 identisch. APA-Beleg korrekt. arXiv-Metadaten (2510.01395v1, 01.10.2025) bestätigt.
- Publikationsstatus korrekt (peer-reviewed). Kommentar in derselben Ausgabe per Crossref als Perry (2026), „In defense of social friction", identifiziert und ergänzt.
- Science-Abstract (Crossref) wörtlich geprüft: „49% more often", „three preregistered experiments (N = 2405)", Zitate „Despite distorting judgment, sycophantic models were trusted and preferred." und „The very feature that causes harm also drives engagement." stimmen. arXiv-v1-Abstract nennt tatsächlich „50% more" und „N = 1604".
- arXiv-v1-Volltext eigenständig heruntergeladen (pdftotext). Geprüfte Zahlen: N = 804 (832 rekrutiert, 28 Ausschlüsse, Mittelalter 37,9), N = 800 (1713 rekrutiert, 881 ausgescreent, 32 Ausschlüsse, Mittelalter 35,6), β = 2.07 [1.75, 2.39] und 1.03 [0.81, 1.26], „roughly 62% and a 25% increase", β = −1.34 und „0.49" ohne Minus im Fließtext (Tabelle E9: −0.49), „a 28% and 10% decrease", 9% Qualität (β = 0.64/0.46), Performance Trust 6%/8%, Moral Trust 6%/9%, „13% higher", Objektivität 7% vs. 8% (χ², p = 0.18), OEQ n = 3027, 16 Stimuli. Alle korrekt.
- Wörtliche Zitate: alle fünf im Wortlaut korrekt (inkl. Originalfehler „participants’ described"). **Korrigiert:** Zitat „Once sycophancy is made visible ..." steht auf S. 13, nicht S. 12 (gedruckte Seitenzahl = PDF-Seite). Limitationszitat steht in Appendix A.2 (PDF S. 30), korrekt zugeordnet.
- „Volltext gelesen: teilweise" ist plausibel und korrekt deklariert: Detailzahlen stammen aus arXiv v1 und sind als solche markiert. Für die Arbeit gilt weiter: Detailzahlen nur mit Hinweis auf die Preprint-Fassung.
- Ergebnis: **korrigiert** (eine Seitenangabe, Kommentar-Beleg ergänzt).
