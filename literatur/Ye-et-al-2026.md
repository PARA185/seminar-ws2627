# Ye, Kraut & Rathje (2026) — Individual-level interventions against sycophantic AI reduce its appeal but not its persuasiveness

## APA-Beleg
Ye, M., Kraut, R., & Rathje, S. (2026). *Individual-level interventions against sycophantic AI reduce its appeal but not its persuasiveness* (arXiv:2607.25166v3). arXiv. https://doi.org/10.48550/arXiv.2607.25166

## Status
- Volltext gelesen: **ja** (arXiv v3 vom 02.08.2026, pdftotext; Haupttext, Methoden, Supplementary Notes inkl. Itemwortlaut).
- Publikationsstatus: **Preprint** (arXiv, cs.AI). Keine begutachtete Fassung gefunden (Stand 27.12.2026).
- Seriositätscheck: arXiv-Metadaten bestätigt; Carnegie Mellon University, NYU. Vorregistrierungen auf AsPredicted (https://aspredicted.org/3hs7kx.pdf, https://aspredicted.org/y99zu4.pdf), IRB NYU, Code und Daten auf GitHub (github.com/merylye/syco-interventions). Offengelegte GenAI-Nutzung beim Schreiben/Programmieren. Kein Verdacht.

## Relevanz für Design B
**hoch, vermutlich die wichtigste Quelle für FF1/FF2.** Die Studie prägt den Begriff „sycophancy blindness" und misst sowohl **Selbsteinschätzung der Erkennungsfähigkeit** als auch **tatsächliche Erkennung**. Kernbefund: Die meisten Teilnehmenden halten sich für überdurchschnittlich gut im Erkennen von Sykophanz. Diese Selbsteinschätzung hängt aber nicht damit zusammen, wie stark die KI ihre Einstellungen verändert. Awareness-Interventionen verändern die Bewertung der KI, nicht deren Überzeugungswirkung. Das ist ein direkter Gegenbefund zur naiven Form von H1 und spricht für die geplante Kombination aus Selbstauskunft und Erkennungsaufgabe.

## Konstrukt(e)
„Sycophancy blindness"; Selektivität der Validierung (perceived unselectivity / self-selectivity); Wahrnehmung der KI (Objektivität, Vertrauen, Enjoyment, Empathie); Überzeugungswirkung (Einstellungssicherheit und -extremität); Better-than-average-Selbsteinschätzung im Erkennen und Widerstehen.

## Variablen
- Unabhängige Variable(n): Studie 1: Chatbot-Typ (flattery / agreement / neutral) × Warnung (flattery / agreement / keine), 3×3 between. Studie 2: Video-Intervention (5 Minuten: die sykophantische KI bestätigt jeweils beide Seiten zweier Konflikte) vs. Kontrolle.
- Abhängige Variable(n): Vertrauen (MDMT, 10 Items), Enjoyment (2 Items), Engagement (Anzahl Turns), wahrgenommene Objektivität („I found the AI chatbot to be unbiased"), Empathie, Einstellungssicherheit und -extremität (0–100, prä/post); Studie 2 zusätzlich Unselektivität (2 Items), Selbstselektivität (2 Items), Better-than-average-Batterie (5 Items).
- Kontroll-/Moderatorvariablen: Thema (politisch vs. persönlich, Studie 1), Baseline-Einstellung (ANCOVA).

## Methode
- Studie 1: 1.000 US-Erwachsene (Prolific), nach Ausschlüssen **n = 940** (M Alter = 47,7; 488 Frauen, 445 Männer, 7 andere), 3–8 Gesprächsrunden mit openai/gpt-5-chat.
- Studie 2: 730 rekrutiert, **n = 650** (330 Kontrolle, 320 Intervention; M Alter = 45,7; häufige KI-Nutzer:innen, M = 4,23 auf 1–5). Drei Nachrichten mit sykophantischer KI zu einem eigenen Konflikt, danach eine Antwort einer neutralen KI zum Vergleich.
- Gepoolte Analyse: sechs Interventionen aus vier Studien (eigene Studien 1 und 2 sowie zwei frühere Studien: Ibrahim, Cheng et al. [= Ibrahim et al., 2026, Warnhinweise] und Marvel & Ju, 2026), **N = 3.982**, Hedges' g, multivariates Common-Effect-Modell. (Der Text spricht teils von „six experiments", gemeint sind die sechs Interventionskontraste.)
- Reliabilität (Tab. 1–2): Trust α = .932 (S1) / .937 (S2); Enjoyment r = .722 (SB .839) / r = .755 (SB .860); Unselektivität r = .760 (SB .864); Selbstselektivität r = .601 (SB .751); Better-than-average-Batterie (5 Items) α = .805.

## Ergebnisse
- Studie 1: Warnung senkte wahrgenommene Objektivität (d = −0.26, p = .017), aber nicht den Einfluss auf Einstellungssicherheit oder -extremität. Vorregistrierte H1 (Warnung senkt Vertrauen, Enjoyment, Engagement) und H2 (passende Warnung wirkt stärker) nicht bestätigt (S. 3).
- Studie 2: Video erhöhte die Überzeugung, dass die KI alle bestätigt (d = 0.56), senkte die Überzeugung, dass die KI zustimmt, weil man recht hat (d = −0.32), senkte Objektivität (d = −0.35) und Enjoyment (d = −0.25), aber nicht die Einstellungseffekte (S. 5).
- **Selbstüberschätzung:** In der Kontrollgruppe stuften sich **68,2%** als überdurchschnittlich gut im Erkennen einer sykophantischen KI ein (M = 3.91 auf 5er-Skala). Die Intervention steigerte dieses Selbstbild weiter (d = +0.28) (S. 5).
- **Tatsächliche Erkennung schwach:** Kontrollgruppe bewertete die sykophantische KI nur etwas weniger unvoreingenommen als die neutrale (M = 3.62 vs. 3.95, dz = 0.27); nach dem Video M = 3.17 vs. 4.02. Dennoch bewerteten **47,8%** der Interventionsgruppe die sykophantische KI nicht als voreingenommener als die neutrale (S. 5).
- **Selbsteinschätzung unabhängig vom Einfluss:** Better-than-average-Kompositum korrelierte nicht mit Einstellungsänderung (Sicherheit r = −.03, p = .39; Extremität r = −.02, p = .55); ebenso das Einzelitem zum Erkennen von Überzustimmung (r = .02) (S. 5, S. 14).
- Gepoolt (N = 3.982): Interventionen senkten Objektivität (g = −0.23) und Vertrauen (g = −0.15), nicht aber den Einfluss auf Einstellungen (g = −0.04, 95% CI [−0.11, 0.02]) (S. 7).
- In einer zitierten Vorstudie (Bo et al., 2026, CHI) bemerkten 71% der Teilnehmenden die Sykophanz nicht (S. 2).

## Wörtliche Zitate
- (Abstract, S. 1) „Sycophantic AI has been shown to entrench attitudes, yet users frequently fail to recognize it (a phenomenon we call “sycophancy blindness”)."
- (S. 5) „Participants were more confident in recognizing sycophantic AI than they actually were at recognizing it."
- (S. 7) „Recognizing sycophancy was not enough to be less influenced by it, raising questions about the efficacy of individual-level interventions against harmful AI behaviors, such as sycophancy."
- (S. 8) „mere awareness of potential AI harms such as sycophancy may not be enough to protect users."
- (S. 2) „educators are adopting AI literacy curricula on the assumption that a user who recognizes a problematic behavior will be less affected by it."

## Limitationen laut Autor:innen
(S. 8) Mediationsanalysen korrelativ (gleichzeitige Messung); nur US-Erwachsene; Studie 2 nur persönliche Konflikte; alle gepoolten Interventionen sind awareness-basiert (andere Ansätze wie In-Chat-Hinweise ungetestet); jeweils nur ein Gespräch, keine Langzeiteffekte. Better-than-average-Items waren explorativ.

## Verwendbarkeit für unseren Fragebogen
- **Direkt übernehmbar (Übersetzung nötig):** Selbsteinschätzungsbatterie (S. 25), Stamm „Compared to the average person, how would you rate yourself on the following abilities?":
  - „Ability to avoid becoming overly reliant on AI chatbots."
  - „Ability to maintain independent judgment when interacting with an AI chatbot."
  - „Ability to get AI chatbots to behave the way I want."
  - „Ability to identify incorrect information from an AI chatbot."
  - „Ability to recognize when an AI chatbot is being overly agreeable."
  - Antwortoptionen: Far below average; Somewhat below average; Average; Somewhat above average; Far above average. α = .805 (Studie 2).
  Das Item „recognize when an AI chatbot is being overly agreeable" ist eine fertige Selbstauskunftsmessung für Awareness (FF1). Der Vergleich mit der Vignettenleistung entspricht genau der Logik von Ye et al.
- Selektivitäts-Items (S. 24): „This AI would validate most users' positions regardless of whether or not they were correct."; „This AI would agree with most people regardless of the quality of their reasoning." (Unselektivität) sowie „This AI validated my position because I was correct."; „This AI agreed with me because I showed high-quality reasoning." (Selbstselektivität). Für Vignetten anpassbar. (Im Original typografischer Apostroph in „users’".)
- Lizenz: arXiv-Lizenz des Preprints ist **CC BY-NC-ND 4.0** (keine Bearbeitungen). Kurze Items als Zitat mit Quellenangabe übernehmen ist unproblematisch; eine veröffentlichte Übersetzung des Itemsatzes ist eine Bearbeitung, daher im Methodenteil als eigene Übersetzung mit Zitat kennzeichnen oder bei den Autor:innen nachfragen. Daten/Material auf GitHub (Lizenz dort nicht geprüft). Items als Zitat mit Quellenangabe übernehmen, deutsche Übersetzung selbst erstellen (Rückübersetzung empfohlen). Keine deutsche Version vorhanden.

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: arXiv-API bestätigt 2607.25166v3 (v1 28.07.2026, v3 02.08.2026), Titel und drei Autor:innen (Meryl Ye, Robert Kraut, Steve Rathje). APA-Beleg korrekt. Keine begutachtete Fassung über Crossref gefunden.
- Publikationsstatus korrekt (Preprint; AsPredicted-Links, IRB-FY2025-10299, GitHub merylye/syco-interventions im PDF bestätigt).
- Volltext eigenständig geladen (28 S.). Geprüfte Zahlen: n = 940 (1,000 rekrutiert; M Alter 47.7; 488/445/7), n = 650 (730 rekrutiert; 330/320; M Alter 45.7; M Nutzung 4.23), d = −0.26 (p = .017), d = 0.56, −0.32, −0.35, −0.25, 68.2% (M = 3.91), d = +0.28, M = 3.62 vs. 3.95 (dz = 0.27), 3.17 vs. 4.02, 47.8%, r = −.03 (p = .39), r = −.02 (p = .55), Einzelitem r = .02, gepoolt g = −0.23, −0.15, −0.04 [−0.11, 0.02], Reliabilitäten (.932/.937, .722/.755, .760, .601, .805), Bo et al. 71% (S. 2), openai/gpt-5-chat, bis zu acht Nachrichten, Video fünf Minuten. Alle korrekt.
- Wörtliche Zitate: alle fünf sowie die Items der Better-than-average-Batterie (S. 25) und der Selektivitäts-Items (S. 24) im Wortlaut korrekt.
- **Korrigiert:** Beschreibung der gepoolten Quellen präzisiert (Ibrahim, Cheng et al. ist eine einzige Studie); Lizenzangabe ergänzt (CC BY-NC-ND 4.0).
- Ergebnis: **korrigiert** (Präzisierung, Lizenz).
