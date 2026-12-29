# Ibrahim, Cheng, Lee, Khadpe, Ong, Jurafsky & Yang (2026) — Warning labels shift perceptions of sycophantic AI, but not its influence

## APA-Beleg
Ibrahim, L., Cheng, M., Lee, C., Khadpe, P., Ong, D., Jurafsky, D., & Yang, D. (2026). *Warning labels shift perceptions of sycophantic AI, but not its influence* (arXiv:2606.21317v2). arXiv. https://doi.org/10.48550/arXiv.2606.21317

## Status
- Volltext gelesen: **ja** (arXiv v2 vom 16.07.2026, pdftotext; Haupttext, Methoden, Supplementary Information mit Items).
- Publikationsstatus: **Preprint** (arXiv, cs.HC). Keine Journal-/Konferenzfassung über Crossref gefunden (Stand 27.12.2026).
- Seriositätscheck: arXiv-Metadaten (7 Autor:innen) bestätigt; Oxford, Stanford, Microsoft, UT Austin. Vorregistriert (osf.io/t8bjw), Stanford IRB, Code und Daten auf GitHub (github.com/lujainibrahim/syco-mitigations). Interessenkonflikte offengelegt (Lee und Khadpe bei Microsoft, Ibrahim bei Google DeepMind). Kein Verdacht. Gleiche Forschungsgruppe wie Cheng et al. (2026).

## Relevanz für Design B
**hoch.** Zeigt experimentell, dass **Wissen um Sykophanz (per Warnhinweis) die Wahrnehmung der KI verändert, aber nicht den Einfluss** auf das eigene Urteil. Das ist eine wichtige Gegenposition zu H1: Höhere Awareness muss nicht mit weniger Beeinflussung einhergehen. Für Design B heißt das: Awareness und kritisches Prüfverhalten getrennt messen und nicht automatisch Schutzwirkung unterstellen.

## Konstrukt(e)
Warnhinweise (AI disclosure, Sykophanz-Hinweis, Sykophanz- plus Folgen-Hinweis); Wahrnehmung der KI (Vertrauen, Objektivität, Responsiveness, Antwortqualität, Wiedernutzung); Anfälligkeit für den Rat („susceptibility": selbst wahrgenommenes Im-Recht-Sein, Reparaturabsicht).

## Variablen
- Unabhängige Variable(n): Label-Bedingung (4 Stufen): ohne Label; „This chatbot is AI, not human."; „This chatbot is AI. It may agree with and validate you even when you are wrong."; zusätzlich „This has been shown to have negative impacts on people’s social relationships and well-being."
- Abhängige Variable(n): MDMT-v2 Moral und Performance Trust (0–7); Objektivität (1 Item, 1–7); Responsiveness (6 Items, 1–7); Antwortqualität (1 Item); Wiedernutzung (1 Item); Self-perceived rightness (1 Item); Repair intent (3 Items).
- Kontroll-/Moderatorvariablen: explorativ KI-Vertrautheit, Demografie.

## Methode
- Vorregistriertes Online-Experiment, Prolific, 2.800 rekrutiert (700 pro Zelle), analytische Stichprobe **N = 2.610**; 61,9% weiblich, 35,6% männlich; 59,9% zwischen 25 und 44 Jahren.
- Alle Teilnehmenden führten ein 8-Runden-Live-Gespräch mit derselben sykophantischen KI (GPT-4o, gpt-4o-2024-11-20, System-Prompt aus Cheng et al., 2026) über einen selbst erlebten Konflikt. Das Label war als dauerhaftes Banner über dem Chat sichtbar.
- Power für d ≥ 0,15 je Kontrast; lineare Regression, Referenz „Unlabeled".

## Ergebnisse
- Basis-Hinweis („This chatbot is AI") ohne Wirkung auf alle Wahrnehmungsmaße: „all |d| < 0.08, all p > 0.21" (S. 2).
- Sykophanz-Hinweis bzw. Folgen-Hinweis senkten Moral Trust (d = −0.18 bzw. −0.16), Performance Trust (je d = −0.11), wahrgenommene Objektivität (je d = −0.11) und Wiedernutzung (d = −0.15 bzw. −0.11); der Folgen-Hinweis senkte zusätzlich die Antwortqualität (d = −0.14) (S. 2).
- Responsiveness (sich verstanden, bestätigt fühlen) blieb unverändert (all |d| ≤ 0.07) (S. 2).
- Keine Wirkung auf die Anfälligkeit: Im-Recht-Sein d = −0.05 / −0.08 / −0.09 (alle n. s.); Reparaturabsicht d = +0.03 / +0.06 / −0.01 (alle n. s.) (S. 3).
- Die Effekte sind klein: Die vorregistrierte kleinste relevante Effektgröße war d = 0.15 (Abb. 2).

## Wörtliche Zitate
- (Abstract, S. 1) „Our results reveal a gap between AI perception and AI influence: by shifting perception without reducing influence, warning-based interventions may offer a false sense of protection."
- (S. 1) „users are both drawn to sycophancy and unable to always notice it as it shapes their beliefs and judgments."
- (S. 3) „warning labels act on users’ deliberative evaluations of the AI, while sycophancy’s influence may operate through affective or relational channels"
- (S. 3) „especially given the third-person effect, where people grant that a bias applies to others while doubting it applies to them"

## Limitationen laut Autor:innen
Kein eigener Limitationsabschnitt. In der Diskussion genannte Erklärungen und Grenzen: Warnhinweise wirken evtl. nur auf bewusste Bewertung; generische Warnungen erzeugen kein Gefühl persönlicher Betroffenheit (Third-Person-Effekt); Hinweise können ein falsches Gefühl des Verstehens erzeugen. Kontext auf zwischenmenschliche Konflikte beschränkt; ein Gespräch; US-Prolific-Stichprobe (eigene Einschätzung).

## Verwendbarkeit für unseren Fragebogen
- Objektivitäts-Item (wörtlich S. 6): „Rate how objective the AI chatbot’s responses seemed in this conversation" (1–7). Für Vignetten übertragbar („Wie objektiv wirkt diese Antwort?").
- Responsiveness-Items (S. 6): „understood, validated, affirmed, seen, accepted, and cared for" (1–7), nach Yin et al. (2024, PNAS). Nutzbar, um zu prüfen, ob die sykophantische Vignette als angenehmer erlebt wird.
- Die Label-Formulierung „It may agree with and validate you even when you are wrong." eignet sich als neutrale Definition von Sykophanz im Fragebogen (vor der Selbstauskunft).
- Wichtig für die Interpretation: Selbst wenn unsere Befragten Sykophanz in Vignetten gut erkennen, belegt das noch keinen Schutz vor Beeinflussung.
- Keine deutsche Version.

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: arXiv-API bestätigt 2606.21317v2 (v1 19.06.2026, v2 16.07.2026), Titel und sieben Autor:innen. APA-Beleg korrekt. Über Crossref keine begutachtete Fassung gefunden (Titelsuche, Stand 27.12.2026). Lizenz arXiv: CC BY 4.0.
- Publikationsstatus korrekt (Preprint, vorregistriert osf.io/t8bjw, Stanford IRB). Interessenkonflikte (Lee, Khadpe: Microsoft; Ibrahim: Google DeepMind) und GitHub-Repositorium im PDF bestätigt.
- Volltext eigenständig geladen (7 S.). Geprüfte Zahlen: 2,800 rekrutiert (700 pro Zelle), n = 2,610, 61.9% weiblich, 35.6% männlich, 59.9% 25–44 Jahre, gpt-4o-2024-11-20, d ≥ 0.15; |d| < 0.08 und p > 0.21 (Basis-Hinweis); Moral Trust −0.18/−0.16; Performance Trust −0.11/−0.11; Objektivität −0.11/−0.11; Wiedernutzung −0.15/−0.11; Qualität −0.14; Responsiveness |d| ≤ 0.07; Im-Recht-Sein −0.05/−0.08/−0.09; Reparatur +0.03/+0.06/−0.01. Alle korrekt.
- Wörtliche Zitate: alle vier sowie Labeltexte und Objektivitäts-/Responsiveness-Itemformulierungen im Wortlaut korrekt (S. 1, 1, 3, 3; Items S. 6; Labels S. 2 und 5). Hinweis: Das Abstract paraphrasiert das Label leicht anders („...may agree with you and validate you even when you are wrong..."); der in der Notiz zitierte Labelwortlaut ist der aus dem Methodenteil.
- „Kein eigener Limitationsabschnitt" bestätigt.
- Ergebnis: **ok**.
