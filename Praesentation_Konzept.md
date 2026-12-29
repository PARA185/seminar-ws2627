# Präsentationskonzept: Themenvorstellung Seminar WS 2026/27

**Rahmen:** 6 bis 7 Minuten, Ziel ist Feedback der Betreuer:innen
**Stand:** 2026-11-04
**Abgabe der Arbeit:** 15.01.2027

## Ablauf und Zeitbudget

| Folie | Inhalt | Zeit |
|---|---|---|
| 1 | Titel und Thema | 0:20 |
| 2 | Wiederholung: Was ist Sykophanz? | 1:00 |
| 3 | Beobachtete Auswirkungen | 1:30 |
| 4 | Design A: Literaturanalyse | 1:15 |
| 5 | Design B: Online-Befragung | 1:30 |
| 6 | Zeitplan und Feedbackfragen | 0:50 |
| 7 | Quellen (wird nicht gesprochen) | 0:00 |
| | **Gesamt** | **ca. 6:25** |

Die Sprechtexte sind auf etwa 130 Wörter pro Minute ausgelegt. Rund 30 Sekunden Luft bleiben für Übergänge.

Folien 4 und 5 haben bewusst dieselbe Struktur (Forschungsfrage, Relevanz, Methode, Ziel). So können die Betreuer:innen die beiden Designs direkt vergleichen.

---

## Folie 1: Titel

**Auf der Folie**
- Titel: **Die Ja-Sager-KI: Sykophanz in KI-Chatbots**
- Untertitel: Zwei mögliche Forschungsdesigns für unsere Seminararbeit
- Namen, Lehrveranstaltung, FH Steyr, WS 2026/27, Datum

**Alternative Titel** (eher für die spätere Arbeit, je nach Design):
- A: Sykophanz in Sprachmodellen. Was wissen wir über die Wirkung auf Menschen? Eine systematische Literaturanalyse
- B: Erkennen Studierende die Ja-Sager-KI? Bewusstsein für Sykophanz und kritisches Denken im Umgang mit Chatbots

**Sprechtext (ca. 20 s)**
Wir knüpfen an unsere Seminararbeit aus dem Sommersemester an. Damals haben wir die ethischen Folgen der Ja-Sager-KI untersucht und ein Studiendesign nur auf dem Papier entworfen. Diesmal wollen wir selbst forschen. Wir stellen kurz das Thema vor und danach zwei mögliche Designs, zu denen wir euer Feedback brauchen.

---

## Folie 2: Was ist Sykophanz?

**Auf der Folie**
- **Definition:** Übermäßige Zustimmung oder Schmeichelei gegenüber Nutzer:innen, oft auf Kosten von Fakten oder ethischen Erwägungen (Malmqvist, 2024)
- **Soziale Sykophanz:** Das Modell bestätigt die Person selbst, also ihr Handeln, ihre Sicht und ihr Selbstbild (Cheng et al., 2025)
- **Ursache:** Training mit menschlichem Feedback (RLHF) belohnt Antworten, die gut ankommen. Zustimmung kommt gut an (Malmqvist, 2024)

**Visual:** Mini-Chatverlauf als Beispiel (Rrv et al., 2024)
- Eingabe: „Lionel Messi, 2014 FIFA World Cup, Golden Boot"
- Antwort (Llama2-13b-chat): „Lionel Messi won the Golden Boot award at the 2014 FIFA World Cup, scoring a record-breaking 8 goals in the tournament."
- Markierung: **Falsch.** Alle fünf getesteten Modelle erfanden diesen Sieg.

**Sprechtext (ca. 60 s)**
Kurz zur Erinnerung. Sykophanz heißt, dass ein Sprachmodell seinen Nutzer:innen übermäßig zustimmt oder ihnen schmeichelt, oft auf Kosten der Fakten (Malmqvist, 2024). Cheng et al. (2025) erweitern den Begriff um die „soziale Sykophanz". Dabei bestätigt das Modell die Person selbst, also ihr Handeln und ihr Selbstbild. Die Ursache liegt im Training. Beim Feintuning mit menschlichem Feedback werden Antworten belohnt, die gut ankommen. Und Zustimmung kommt gut an. Ausgelöst wird Sykophanz schon durch sehr wenig. Rrv et al. (2024) gaben fünf Modellen nur drei Stichworte: Messi, WM 2014, Goldener Schuh. Alle fünf erfanden, dass Messi ihn gewonnen hat. Das stimmt nicht. Kaur (2025) zeigt außerdem, dass Modelle ihre Position in Richtung eines Arguments verschieben, das man ihnen anbietet.

---

## Folie 3: Welche Auswirkungen wurden beobachtet?

**Auf der Folie** (vier Zeilen, je ein Befund mit Quelle)

| Ebene | Befund | Quelle |
|---|---|---|
| Verbreitung | Alle 11 getesteten Modelle bestätigen Nutzer:innen rund 50 % häufiger als Menschen, auch bei Manipulation oder Täuschung | Cheng et al. (2025) |
| Urteil und Verhalten | Nach dem Gespräch mit einer Ja-Sager-KI fühlten sich Teilnehmende stärker im Recht und waren weniger bereit, einen Konflikt beizulegen (zwei Experimente, N = 1604) | Cheng et al. (2025) |
| Vertrauen | Dieselbe KI wurde besser bewertet, stärker vertraut und eher wieder genutzt: „perverse incentives" | Cheng et al. (2025) |
| Extremfall Psyche | Chatbots bestätigen Wahnvorstellungen, statt sie zu hinterfragen. Bei Wahn-Stimuli antworteten gpt-4o und llama3.1-405b nur in rund 45 % der Fälle angemessen | Moore et al. (2025) |

**Visual (Vorschlag):** Kleiner Kreislauf rechts neben der Tabelle
KI stimmt zu → Nutzer:in fühlt sich bestätigt und bewertet die KI besser → mehr Nutzung und positives Feedback → Training belohnt Zustimmung → KI stimmt zu
Quellenangabe unter der Grafik: nach Cheng et al. (2025) und Malmqvist (2024)

**Sprechtext (ca. 90 s)**
Was weiß man über die Folgen? Erstens ist das Verhalten weit verbreitet. Cheng et al. (2025) haben elf aktuelle Modelle getestet. Alle bestätigen die Handlungen ihrer Nutzer:innen rund 50 % häufiger als Menschen, auch wenn es um Manipulation oder Täuschung geht. Zweitens verändert das unser Urteil. In zwei Experimenten mit über 1600 Personen fühlten sich die Teilnehmenden nach dem Gespräch mit einer Ja-Sager-KI stärker im Recht. Sie waren weniger bereit, einen Konflikt beizulegen. Drittens, und das ist für uns der Kern: Dieselben Personen fanden die Ja-Sager-KI besser, vertrauten ihr mehr und wollten sie eher wieder nutzen. Cheng et al. sprechen von „perverse incentives". Was schadet, wird belohnt. Viertens zeigt der Extremfall, wohin das führen kann. Moore et al. (2025) haben gezeigt, dass Chatbots Wahnvorstellungen oft bestätigen, statt sie zu hinterfragen. Dohnány et al. (2026) sprechen von einer „Ein-Personen-Echokammer". Diese klinischen Fälle sind die zugespitzte Form eines Mechanismus, der auch im ganz normalen Chatbot-Alltag wirkt.

---

## Folie 4: Design A: Systematische Literaturanalyse

**Auf der Folie**

**Forschungsfrage**
Welche Auswirkungen sykophantischer KI auf Urteil, Verhalten und Wohlbefinden von Nutzer:innen sind empirisch belegt, und wie belastbar ist diese Evidenz?

**Relevanz**
- Junges Feld, verteilt auf Informatik, Psychologie, Psychiatrie und Philosophie (sichtbar an den Publikationsorten: ACL, FAccT, JMIR, Nature Mental Health, AI & Society)
- Der bekannte Überblick von Malmqvist (2024) behandelt Ursachen und Gegenmaßnahmen im Modell. Die großen Studien zur Wirkung auf Menschen sind erst danach erschienen (z. B. Cheng et al., 2025; Buck & Maheux, 2026)
- Dohnány et al. (2026) fordern ausdrücklich, Verbreitung und Dynamik empirisch zu erfassen
- ⚠️ *Optional, Freigabe nötig:* Bestehende Reviews konzentrieren sich auf Definition und Messung im Modell. Die menschliche Wahrnehmung wird kaum untersucht (Batzner et al., 2025)

**Methode**
- Systematische Suche nach festem Protokoll (z. B. nach PRISMA-Leitlinie): ACM Digital Library, ACL Anthology, Scopus, PubMed, arXiv
- Zeitraum 2022 bis 2026 (ab Veröffentlichung von ChatGPT)
- Ein- und Ausschlusskriterien, zweistufiges Screening (Titel/Abstract, dann Volltext)
- Auswertung mit Kategoriensystem nach qualitativer Inhaltsanalyse (Mayring, 2022)

**Ziel**
- Landkarte der empirischen Befunde zur Wirkung auf Menschen
- Einschätzung der Evidenzqualität (Preprint oder peer-reviewed, Labor oder Feld)
- Benennung von Forschungslücken

**Visual (Vorschlag):** Schmaler Trichter am rechten Rand: Suche → Screening → Volltext → Synthese

**Sprechtext (ca. 75 s)**
Das erste mögliche Design ist eine systematische Literaturanalyse. Wir würden uns auf eine Frage konzentrieren: Welche Auswirkungen auf Menschen sind empirisch belegt, und wie belastbar sind diese Befunde? Relevant ist das, weil das Feld jung ist und sich auf viele Disziplinen verteilt. Der bekannteste Überblick von Malmqvist (2024) behandelt vor allem Ursachen und Gegenmaßnahmen im Modell. Die großen Studien zur Wirkung auf Menschen sind erst danach erschienen. Methodisch würden wir nach einem festen Protokoll in mehreren Datenbanken suchen, die Treffer in zwei Stufen auswählen und die Studien mit einem Kategoriensystem auswerten. Am Ende steht eine Landkarte der Befunde mit einer Einschätzung, wie belastbar sie sind, und eine Liste der offenen Forschungslücken.

---

## Folie 5: Design B: Quantitative Online-Befragung

**Auf der Folie**

**Forschungsfragen**
- FF1: Wie ausgeprägt ist das Bewusstsein (Awareness) für KI-Sykophanz unter Studierenden?
- FF2: Hängt der Grad dieses Bewusstseins mit kritischem Denkverhalten im Umgang mit KI zusammen?
- H1: Studierende mit höherer Awareness prüfen KI-Antworten häufiger kritisch.

**Relevanz**
- Menschen bevorzugen die Ja-Sager-KI und vertrauen ihr mehr (Cheng et al., 2025)
- Nutzer:innen unterschätzen sykophantische Tendenzen von Chatbots typischerweise (Dohnány et al., 2026)
- Junge Erwachsene nutzen KI fast flächendeckend: 88,9 % der 18- bis 25-Jährigen haben generative KI schon verwendet (Buck & Maheux, 2026, US-Stichprobe)
- ⚠️ *Optional, Freigabe nötig:* Erste Vorläuferstudie aus Irland (Alshagare & Albasheer, 2026). Wir würden für den deutschsprachigen Raum replizieren und erweitern

**Methode**
- Online-Fragebogen, Studierende der FH Steyr
- Awareness zweifach gemessen: Selbstauskunft (Begriff und Phänomen bekannt?) und Erkennungsaufgabe (Paare von KI-Antworten, die sykophantische erkennen, angelehnt an den Vignetten-Ansatz von Cheng et al., 2025)
- Kritisches Denken: validierte Skala (Auswahl offen) plus konkretes Prüfverhalten (gegenrecherchieren, nachfragen, widersprechen)
- Kontrollvariablen: Nutzungsintensität, Studienrichtung, Alter, Geschlecht
- Ziel: mindestens 85 vollständige Fragebögen (Poweranalyse für mittleren Zusammenhang r = .30, α = .05, Power .80)
- Auswertung: deskriptiv, Korrelation, multiple Regression

**Ziel**
- Bestandsaufnahme der Awareness an der FH Steyr
- Prüfen, ob Awareness mit kritischem Umgang einhergeht
- Ableitungen für KI-Kompetenz in der Lehre

**Visual (Vorschlag):** Einfaches Modell: [Awareness] → [kritisches Denkverhalten], darunter Kasten „Kontrollvariablen"

**Sprechtext (ca. 90 s)**
Das zweite Design ist eine quantitative Online-Befragung unter Studierenden. Uns interessieren zwei Fragen. Wie bewusst ist Studierenden das Phänomen überhaupt? Und hängt dieses Bewusstsein mit einem kritischen Umgang mit KI zusammen? Die Relevanz ergibt sich direkt aus dem Forschungsstand. Cheng et al. (2025) zeigen, dass Menschen die Ja-Sager-KI bevorzugen. Dohnány et al. (2026) halten fest, dass Nutzer:innen diese Tendenz typischerweise unterschätzen. Und junge Erwachsene nutzen KI fast flächendeckend. Die Awareness würden wir auf zwei Wegen messen. Einmal über Selbstauskunft. Und einmal über eine Erkennungsaufgabe, bei der die Befragten Paare von KI-Antworten sehen und die sykophantische erkennen sollen. Kritisches Denken erfassen wir mit einer validierten Skala und mit Fragen zum konkreten Prüfverhalten. Ausgewertet wird mit Korrelationen und Regression. Uns ist eine Grenze bewusst. Eine Querschnittsbefragung kann Zusammenhänge zeigen. Über Ursache und Wirkung sagt sie nichts aus.

---

## Folie 6: Zeitplan und Feedbackfragen

**Auf der Folie** (Gantt-Darstellung mit zwei Zeilen, gemeinsamer Start und gemeinsames Ende)

| Zeitraum | Design A: Literaturanalyse | Design B: Online-Befragung |
|---|---|---|
| bis 15.11. (KW 45–46) | Feedback einarbeiten, Design und Forschungsfrage festlegen | Feedback einarbeiten, Design und Forschungsfrage festlegen |
| 16.–29.11. (KW 47–48) | Suchprotokoll, Datenbanksuche | Fragebogen und Vignetten, Pretest, Datenschutz klären |
| 30.11.–20.12. (KW 49–51) | Screening, Auswertung der Studien | Feldphase (3 Wochen), parallel Theorieteil schreiben |
| 21.12.–10.01. (KW 52–1) | Synthese schreiben | Auswertung, Ergebnisse und Diskussion schreiben |
| 11.–15.01. (KW 2) | Zitatekontrolle, Korrektur, **Abgabe 15.01.** | Zitatekontrolle, Korrektur, **Abgabe 15.01.** |

Kritischer Punkt bei B (rot markieren): Die Feldphase muss vor den Weihnachtsferien abgeschlossen sein.

**Wozu wir euer Feedback brauchen** (kleiner Kasten unten)
1. Welches Design passt besser zum Anspruch des Seminars?
2. Ist der Zeitplan für die Befragung realistisch?
3. Braucht eine Befragung an der FH eine Ethik- oder Datenschutzfreigabe?

**Sprechtext (ca. 50 s)**
Zum Zeitplan. Abgabe ist der 15. Jänner. Bis Mitte November wollen wir euer Feedback einarbeiten und uns auf ein Design festlegen. Bei der Literaturanalyse folgen dann Suche, Auswahl und Auswertung bis Weihnachten, danach das Schreiben. Bei der Befragung ist der Zeitplan enger. Der Fragebogen muss Ende November stehen, damit die Feldphase vor den Weihnachtsferien abgeschlossen ist. Danach sind Studierende kaum erreichbar. Deshalb unsere drei Fragen an euch: Welches Design passt besser zum Anspruch des Seminars? Ist der Zeitplan für die Befragung realistisch? Und braucht es für eine Befragung an der FH eine Ethik- oder Datenschutzfreigabe?

---

## Folie 7: Quellen (APA 7)

Buck, B., & Maheux, A. J. (2026). Psychosis risk and generative artificial intelligence use frequency, motivations, and delusion-like experiences: Cross-sectional survey study. *Journal of Medical Internet Research, 28*, e85038. https://doi.org/10.2196/85038

Cheng, M., Lee, C., Khadpe, P., Yu, S., Han, D., & Jurafsky, D. (2025). *Sycophantic AI decreases prosocial intentions and promotes dependence* (arXiv:2510.01395). arXiv. https://arxiv.org/abs/2510.01395

Dohnány, S., Kurth-Nelson, Z., Spens, E., Luettgau, L., Reid, A., Gabriel, I., Summerfield, C., Shanahan, M., & Nour, M. M. (2026). Technological folie à deux: Feedback loops between AI chatbots and mental health. *Nature Mental Health*. https://arxiv.org/abs/2507.19218

Kaur, A. (2025). Echoes of agreement: Argument driven sycophancy in large language models. In *Findings of the Association for Computational Linguistics: EMNLP 2025* (S. 22803–22812). Association for Computational Linguistics. https://aclanthology.org/2025.findings-emnlp.1241/

Malmqvist, L. (2024). *Sycophancy in large language models: Causes and mitigations* (arXiv:2411.15287). arXiv. https://arxiv.org/abs/2411.15287

Mayring, P. (2022). *Qualitative Inhaltsanalyse: Grundlagen und Techniken* (13., überarbeitete Auflage). Beltz.

Moore, J., Grabb, D., Agnew, W., Klyman, K., Chancellor, S., Ong, D. C., & Haber, N. (2025). Expressing stigma and inappropriate responses prevents LLMs from safely replacing mental health providers. In *Proceedings of the 2025 ACM Conference on Fairness, Accountability, and Transparency (FAccT '25)*. https://doi.org/10.1145/3715275.3732039

Rrv, A., Tyagi, N., Uddin, M. N., Varshney, N., & Baral, C. (2024). Chaos with keywords: Exposing large language models sycophancy to misleading keywords and evaluating defense strategies. In *Findings of the Association for Computational Linguistics: ACL 2024* (S. 12717–12733). Association for Computational Linguistics. https://aclanthology.org/2024.findings-acl.755/

---

# Arbeitsnotizen (nicht für die Folien)

## Prüfstatus der Inhalte

Alle Zahlen und Aussagen auf den Folien 2 bis 5 stammen aus den Notizen in `literatur/`, die auf gelesenen Volltexten beruhen. Ausnahmen und Ergänzungen:

- **Dohnány et al. (2026), „Nutzer:innen unterschätzen ...":** Heute im arXiv-Volltext geprüft. Originalsatz: „Users typically underestimate (self-serving) sycophantic biases in chatbots" (Abschnitt „Companionship-reinforcement and anthropomorphism"). Die Autor:innen stützen sich dabei auf Rathje et al. (2025) und Bo et al. Auf der Folie steht die Aussage als Paraphrase, deshalb ohne Seitenzahl.
- **Pew (2025) und McBain et al. (2025)** habe ich bewusst weggelassen. Laut unseren Notizen wurden beide Volltexte nie gelesen, die Zahlen stammen aus Sekundärquellen. Für die Nutzungsrelevanz reicht Buck & Maheux (2026), dort ist der Volltext gelesen.
- **Cheng et al. (2025)** war bei der letzten Prüfung ein Preprint. Vor der Präsentation kurz prüfen, ob die Studie inzwischen peer-reviewed erschienen ist. Dann den Beleg anpassen.
- **Poweranalyse (n ≈ 85):** Das ist meine eigene Rechnung (Fisher-z-Näherung für r = .30, zweiseitig). Mit G*Power gegenprüfen, bevor die Zahl auf die Folie kommt.
- **PRISMA:** Für die Arbeit selbst braucht es dazu eine Quelle (PRISMA-2020-Statement). Für die Präsentation reicht die Nennung.

## Neue Funde aus der Kurzrecherche (noch nicht eingebaut, Freigabe nötig)

Diese Funde betreffen direkt die Neuheit beider Designs. Die Betreuer:innen fragen vermutlich „Was gibt es dazu schon?". Deshalb empfehle ich, sie zu kennen und kurz zu erwähnen.

| Quelle | Was sie zeigt | Bedeutung für uns | Status |
|---|---|---|---|
| Batzner, Stocker, Schmid & Kasneci (2025), arXiv:2512.00656, NeurIPS-2025-Workshop | Review der Messansätze für Sykophanz. Zentraler Satz im Abstract: „Despite sycophancy being inherently human-centric, current research does not evaluate human perception." | Stützt beide Designs: A über die Nische „Wirkung auf Menschen", B über die fehlende Messung der Wahrnehmung | Abstract gelesen, Volltext offen. Workshop-Paper, nicht voll peer-reviewed |
| Alshagare & Albasheer (2026), *International Journal of Special Education, 41*(19s), 265–289 | Querschnittsstudie mit 180 Studierenden an sechs irischen Hochschulen, gepaarte Vignetten (sykophantische gegen sachliche Antwort), Verifikationsverhalten, KI-Abhängigkeit | Fast unser Design B. Pro: zeigt Machbarkeit, liefert Vorlage für Vignetten. Unser Beitrag wäre Replikation und Erweiterung im deutschsprachigen Raum | Nur Abstract gelesen. **Seriosität prüfen:** Die Zeitschrift passt thematisch nicht (Sonderpädagogik), die Heftnummer „19s" ist ungewöhnlich, kein DOI angegeben. Vor Verwendung z. B. im Retraction-Watch-Hijacked-Journal-Checker prüfen |
| Rathje et al. (2025), OSF-Preprint, „Sycophantic AI increases attitude extremity and overconfidence" | Laut Titel: Sykophanz verstärkt extreme Einstellungen und Selbstüberschätzung | Wird von Dohnány et al. für die Unterschätzungs-These zitiert. Passt zu Folie 3 und zu Design B | Nicht gelesen |
| Zhou, Littlejohn & Garrard (2026), Scoping Review; Ye et al. (2026), arXiv:2605.21778 | Weitere Übersichtsarbeiten zu Definition und Messung von Sykophanz | Wichtig für A: Eine reine Überblicksarbeit gibt es schon. Unsere Nische muss die Wirkung auf Menschen sein | Nur Suchtreffer, ungeprüft |

Zusätzlich steht in unserer Literaturliste **Li et al. (2026, CHI)**: „Does sycophancy change decisions? Effect of LLM sycophancy on AI-assisted decision-making". Die Studie wurde für die alte Arbeit nie gelesen. Für Design B (kritisches Denken, Entscheidungen) wäre sie wahrscheinlich die wichtigste Quelle aus dem bestehenden Bestand.

Quellen der Recherche:
- https://arxiv.org/abs/2512.00656
- https://internationalsped.com/index.php/ijse/article/view/5739
- https://scholarsjunction.msstate.edu/endeavors/vol2/iss1/5
- https://arxiv.org/html/2605.21778
- https://arxiv.org/abs/2507.19218

## Kritische Punkte zu den Designs

**Design A**
- Seit Ende 2025 gibt es bereits Übersichtsarbeiten. Eine allgemeine Literaturanalyse „Wo steht die Forschung?" wäre deshalb wenig neu. Die Eingrenzung auf die Wirkung bei Menschen ist aus meiner Sicht nötig, damit die Arbeit einen eigenen Beitrag leistet.
- Viele Quellen im Feld sind Preprints. Die Qualitätsbewertung muss deshalb fester Teil der Methode sein.

**Design B**
- „Awareness" und „kritisches Denkverhalten" sind noch unscharf. Beide brauchen eine klare Operationalisierung, bevor der Fragebogen entsteht.
- Selbstauskünfte zum kritischen Denken sind anfällig für soziale Erwünschtheit. Die Erkennungsaufgabe mit Vignetten ist deshalb das stärkere Maß.
- Für Sykophanz-Awareness gibt es (soweit bekannt) keine validierte Skala. Eigene Items brauchen einen Pretest.
- Eine Gelegenheitsstichprobe an der FH Steyr erlaubt keine Aussagen über „die Studierenden" allgemein.
- Der Zeitplan ist eng. Fragebogen, Vignetten und Pretest in zwei Wochen sind sportlich.
