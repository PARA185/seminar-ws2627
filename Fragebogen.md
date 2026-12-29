# Fragebogen-Entwurf (Design B): Online-Befragung „KI-Chatbots im Studium"

Stand: 2026-12-27 · Status: Entwurf für die Prüfrunde (29.–31.12.), noch nicht pretestet, noch nicht in SoSci Survey umgesetzt. Methodenreview vom 27.12. eingearbeitet (Änderungen R1 bis R11, siehe `Fragebogen_Review.md`). Offene Entscheidungen stehen in `Offene-Punkte.md`.
Grundlage: `Forschungsfrage_Hypothesen.md` (Operationalisierung), `Auswertungsplan.md`, `Literaturmatrix.md` und die verifizierten Notizen in `literatur/`. Übernommene Items stehen wörtlich so, wie sie in der jeweiligen Notiz zitiert sind (Fundstelle in der Spalte „Quelle/Status"). Übersetzungen sind eigene, nicht validierte Fassungen und als solche gekennzeichnet.

> **Interner Hinweis (wird nicht angezeigt):** Die Datenschutz- und Ethikfreigabe der FH ist noch offen. Der Einwilligungs- und DSGVO-Text in Block 1 ist ein Entwurf mit Platzhaltern in [eckigen Klammern]. Er muss vor Feldstart von der zuständigen Stelle der FH geprüft werden.

Hinweis zur Darstellung: Alles, was Teilnehmende sehen, steht entweder als Zitatblock (beginnend mit `>`) oder in der Spalte „Wortlaut". Interne Hinweise sind als solche markiert. Die Wortzählung für die Zeitschätzung (Abschnitt „Bearbeitungszeit") stützt sich auf genau diese Texte.

---

## 0. Überblick

### Statuskennzeichnung

| Kennung | Bedeutung |
|---|---|
| validiert (dt.) | Deutsch validierte Skala, Wortlaut unverändert übernommen |
| adaptiert (Ü) | Englische Vorlage, eigene Übersetzung, nicht validiert. Originalwortlaut steht daneben |
| adaptiert | Deutsche oder übersetzte Vorlage mit inhaltlicher Anpassung (z. B. „das System" → „KI-Chatbots") |
| eigenentwickelt | Eigenes Item. Wo eine Vorlage die Idee liefert, steht sie als Kurzbeleg dabei |

### Konventionen

- Codes: zwei Buchstaben und zwei Ziffern je Item (z. B. AW01). In SoSci Survey wird daraus beim Import eine Frage mit Items (z. B. PV01_01 bis PV01_05). Die Zuordnung wird in `Fragebogen_Import.md` festgelegt.
- Polung: „+" heißt, ein höherer Wert bedeutet mehr vom Konstrukt. „−" heißt, das Item wird vor der Skalenbildung umgepolt. „n. a." heißt, das Item ist nominal oder eine Leistungsaufgabe.
- Keine Pflichtantworten (Auswertungsplan, Abschnitt 2). Ausnahmen sind die Einwilligung und die beiden Filterfragen, weil der weitere Ablauf von ihnen abhängt. Bei leer gelassenen Items zeigt SoSci Survey einen Hinweis mit der Möglichkeit, trotzdem weiterzugehen (Funktion vor Umsetzung prüfen).
- Anrede: Teilnehmende werden gesiezt. Die Chatbot-Antworten in den Vignetten duzen, weil das der üblichen Ansprache durch KI-Chatbots entspricht (eigene Festlegung, im Pretest prüfen).
- Fortschrittsanzeige an. Eine Frage beziehungsweise ein Itemblock pro Seite, Vignetten je auf eigener Seite.

### Ablauf

| Nr. | Block | Items (Codes) | Seiten |
|---|---|---|---|
| 1 | Begrüßung, Studieninformation, Datenschutz, Einwilligung | EW01 | 2 |
| 2 | Filter und Nutzung | FI01, NU01, NU02 | 1 |
| 3 | Prüfverhalten: Skala und konkrete Prüfhandlungen, Aufmerksamkeitsitem | PV01–PV05, AC01, PH01–PH05 | 2 |
| 4 | Vertrauen in KI-Chatbots | VT01–VT02, VA01–VA02 | 1 |
| 5 | Denkfreude (Need for Cognition) und KI-Verständnis | NC01–NC05, KV01–KV02 | 1 |
| 6 | Erkennungsaufgabe: 8 Vignettenpaare | VG01–VG08 | 9 |
| 7 | Quellenwahl-Aufgabe | QW01 | 1 |
| 8 | Selbsteinschätzung | SE01–SE05 | 1 |
| 9 | Selbstauskunft Awareness, Begriffsklärung | AW01–AW03 | 2 |
| 10 | Soziale Erwünschtheit (KSE-G) | SD01–SD06 | 1 |
| 11 | Demografie | DM01–DM05 | 1 |
| 12 | Debriefing, nachträgliche Freigabe der Daten, Kommentar | EN01, EN02 | 1 |
| 13 | Dank und Ende | – | 1 |
| | Summe | 56 Items (davon 51 inhaltlich und 5 organisatorisch) | 24 |

Screen-out-Seiten (Ende nach FI01 = nein, NU01 = nie oder EW01 = nein) sind nicht mitgezählt.

### Begründung der Reihenfolge

1. Prüfverhalten zuerst (Block 3). Die Hauptabhängige wird erfragt, bevor das Thema übermäßige Zustimmung in irgendeiner Form sichtbar wird. So kann das Wissen um das Thema die Selbstauskunft zum Prüfen nicht nach oben ziehen. Selbstauskünfte zum Prüfen sind ohnehin anfällig für sozial erwünschte Antworten, worauf Choudhary et al. (2026) für ihre Befragung hinweisen. Review R1: PH04 verriet in der früheren Fassung („damit der Chatbot meine eigene Meinung nicht erkennt"), dass sich Chatbots der Meinung der Nutzer:innen anpassen. Das Item ist jetzt neutral formuliert. Ein schwacher Resthinweis bleibt, weil Prüfitems wie PH03 („ob die Antwort gleich bleibt") Misstrauen gegenüber Chatbot-Antworten nahelegen. Das ist bei einer Prüfskala nicht zu vermeiden.
2. Vertrauen, Need for Cognition und KI-Verständnis vor den Vignetten (Blöcke 4 und 5). Diese Kontrollvariablen sollen nicht durch die Erfahrung mit den Antwortpaaren verändert werden. Zugleich wirken sie als Puffer zwischen den Prüf-Items und den Vignetten und schwächen so die Übertragung einer „Prüfhaltung" auf die Erkennungsaufgabe ab. Ganz ausschließen lässt sich dieser Übertragungseffekt nicht. Er würde die Trefferquote eher erhöhen und damit einen Deckeneffekt begünstigen (siehe offene Punkte).
3. Erkennungsaufgabe vor jeder Erklärung (Block 6). Der Begriff Sykophanz und jede Beschreibung des Phänomens fallen erst danach. Gemessen wird damit ungestütztes Erkennen. Das folgt der Logik von Bo et al. (2026), bei denen die Interviewten nicht wussten, dass sich die Chatbots unterscheiden. Auch die Selbsteinschätzung nach Ye et al. (2026) enthält mit „übermäßig zustimmt" bereits einen Hinweis auf das Thema und steht deshalb nach den Vignetten.
4. Quellenwahl nach den Vignetten (Block 7), wie im Auswertungsplan vorgesehen. Die Aufgabe zeigt selbst eine bestätigende KI-Antwort und würde vor den Vignetten auf das Thema hinweisen. Der Preis ist, dass die Vignetten die Quellenwahl beeinflussen können. Da die Quellenwahl nur explorativ ausgewertet wird (E3), wiegt das weniger schwer als eine Verzerrung der Erkennungsaufgabe.
5. Selbsteinschätzung nach den Vignetten (Block 8). Die Vignetten geben keine Rückmeldung über richtige Antworten. Wer die Aufgabe als leicht erlebt hat, schätzt sich danach vielleicht höher ein. Das würde den Zusammenhang zwischen Selbsteinschätzung und Erkennungsleistung eher erhöhen. Für H2, die einen schwachen Zusammenhang erwartet, ist diese Anordnung damit die strengere Prüfung (eigene Überlegung).
6. Awareness-Selbstauskunft gestaffelt (Block 9). Die Einschätzung, wie oft Chatbots trotz falscher Annahme zustimmen (AW01), kommt vor der Begriffsklärung. Begriffskenntnis (AW02) und bemerkte Zustimmung (AW03) kommen danach, weil sie die Erklärung voraussetzen.
7. KSE-G, Demografie und Debriefing am Ende (Blöcke 10 bis 12). Die KSE-G hat keinen Themenbezug. Die Demografie steht am Ende, damit persönliche Angaben nicht am Anfang abschrecken (eigene Festlegung). Das Debriefing kommt zuletzt, weil es das Thema vollständig offenlegt.

Die Blockreihenfolge ist für alle Teilnehmenden gleich. Reihenfolgeeffekte verschieben damit vor allem die Mittelwerte, nicht die Rangfolge der Personen. Sie lassen sich aber nicht schätzen. Innerhalb der Erkennungsaufgabe werden die Reihenfolge der acht Paare und die Position der Antworten (A oder B) zufällig variiert.

### Abweichungen vom bisherigen Plan (Freigabe in der Prüfrunde nötig)

| Nr. | Bisher (`Forschungsfrage_Hypothesen.md`, `Auswertungsplan.md`) | Jetzt | Begründung und Folgen für den Auswertungsplan |
|---|---|---|---|
| A1 | 4 Vignettenpaare im 2×2-Design (Ton × Inhalt Sachfrage vs. Meinung/Plan) | 8 Vignettenpaare im 2×4-Design: Ton (Lob vs. neutral) × Bereich (Faktenfrage mit falscher Annahme, Feedback auf eigene Arbeit, sozialer Konflikt, Meinungsfrage) | Die Aufgabenstellung verlangt 6 bis 8 Paare über vier Bereiche. Acht Paare erlauben ein ausbalanciertes Design mit einem Lob- und einem neutralen Paar je Bereich. Mehr Paare sollten die Messgenauigkeit des Erkennungsscores verbessern, die im Plan als größte Schwäche benannt ist. Folgen: Erkennungsscore 0–8 statt 0–4. H3-Differenz je Person −4 bis +4. Teilscores je Ton 0–4, je Bereich 0–2. E4 wird zum Haupteffekt Bereich (4 Stufen) im GEE-Modell mit dem geplanten Kontrast Faktenfrage gegen die drei übrigen Bereiche. Vollständigkeitskriterium „alle acht Paare". Ausschlussschritt 7 (Vignettenblock zu schnell): 60 statt 30 Sekunden. Die H3-Poweranalyse ist im Review mit 4 Paaren je Ton nachgerechnet und im Auswertungsplan ergänzt (Review R11). Die Kategorie „sozialer Konflikt" ist neu und folgt der Vignettenlogik von Cheng et al. (2025, Studie 2). |
| A2 | Awareness-Selbstauskunft mit 2 Items | 3 Items (neu: AW01, eingeschätzte Häufigkeit übermäßiger Zustimmung) | AW01 erfasst den ersten Teil des Arbeitsbegriffs Awareness (Wissen um die Neigung), den bisher kein Item abdeckt. |
| A3 | Keine Freigabe nach dem Debriefing | EN01: Freigabe der Daten nach dem Debriefing | Das Thema wird zu Beginn nur allgemein benannt. Nach der Aufklärung sollen Teilnehmende entscheiden können, ob ihre Daten verwendet werden. Neuer Ausschlussschritt im Auswertungsplan: EN01 = nein führt zur Löschung des Falls. |
| A4 | – | EN02: freiwilliger Kommentar | Hilft im Pretest und bei der Interpretation auffälliger Fälle. Wird nicht quantitativ ausgewertet. |
| A5 | Prüfverhalten 5-stufig, Pole benannt | alle fünf Stufen benannt, Beschriftung wie beim allgemeinen Vertrauen (deutsche TiA-Fassung, Körber, 2019) | Das Aufmerksamkeitsitem verlangt die Stufe „stimme eher nicht zu", die deshalb sichtbar beschriftet sein muss. Lau et al. (2026) benennen laut Notiz nur die Endpunkte. Gleiche Beschriftung wie in Block 4, damit dieselbe 5-stufige Zustimmungsskala nicht mit zwei verschiedenen Mittelkategorien erscheint (Review R2). |
| A6 | 48 Items | 56 Items, davon 51 inhaltlich und 5 organisatorisch | Folge von A1 bis A4 plus Einwilligung (EW01), die bisher nicht als Item gezählt war. Zeitschätzung siehe unten. |

---

## Block 1: Begrüßung, Studieninformation und Einwilligung

### Seite 1: Begrüßung

> **Wie nutzen Studierende KI-Chatbots und wie beurteilen sie deren Antworten?**
>
> Liebe Studierende, wir sind [Namen], Masterstudierende an der FH Oberösterreich, Campus Steyr. Für eine Seminararbeit in der Lehrveranstaltung IT-Ethik (WS 2026/27) untersuchen wir, wie Studierende KI-Chatbots wie ChatGPT, Claude, Gemini oder Copilot nutzen und deren Antworten beurteilen.
>
> Die Befragung dauert etwa 12 Minuten. Sie beantworten Fragen zu Ihrer Nutzung und beurteilen kurze Beispielantworten von Chatbots. Uns interessiert Ihre ehrliche Einschätzung. Am Ende erklären wir genauer, worum es geht.
>
> Teilnehmen können Personen ab 18 Jahren, die derzeit studieren und KI-Chatbots nutzen.

Interner Hinweis: Das Thema Sykophanz wird hier bewusst nicht genannt, damit die Erkennungsaufgabe ungestützt bleibt. Es handelt sich um eine unvollständige Vorabinformation ohne Täuschung. Sie wird im Debriefing (Block 12) aufgelöst. Ob diese Vorgehensweise ohne Ethikvotum zulässig ist, muss die FH bestätigen. Die angekündigte Dauer nach dem Pretest anpassen.

### Seite 2: Datenschutz und Einwilligung

Aufbau in zwei Ebenen (eigene Festlegung): Die Kernpunkte stehen sichtbar auf der Seite. Die vollständigen Pflichtinformationen stehen in einem ausklappbaren Bereich darunter („(ausklappbar)"). Die Zeitschätzung zählt nur die Kernpunkte, weist die Zusatzzeit für den ausklappbaren Teil aber getrennt aus.

> **Datenschutz und Einwilligung**
>
> Verantwortlich: [Namen der Studierenden], [E-Mail-Kontakt]; Betreuung: [Name der Lehrveranstaltungsleitung], FH Oberösterreich, Campus Steyr.
>
> Zweck: Ihre Antworten werden nur für diese Seminararbeit ausgewertet und nur zusammengefasst berichtet (z. B. Prozentwerte, Mittelwerte).
>
> Freiwilligkeit: Sie können Fragen auslassen und jederzeit ohne Nachteile abbrechen.
>
> Anonymität: Wir erfragen weder Namen noch E-Mail-Adresse. Gespeichert werden Ihre Antworten und die Bearbeitungszeiten. Wir versuchen nicht, Antworten einzelnen Personen zuzuordnen, und berichten nur zusammengefasste Ergebnisse.
>
> Speicherdauer: Die Daten werden spätestens am [Datum] gelöscht.
>
> Widerruf: Sie können Ihre Einwilligung jederzeit widerrufen, indem Sie die Befragung abbrechen. Nach dem Absenden können wir Ihre Antworten nicht mehr zuordnen und daher nicht einzeln löschen. Am Ende fragen wir Sie deshalb noch einmal, ob wir Ihre Antworten verwenden dürfen.
>
> (ausklappbar) Ausführliche Datenschutzinformation:
> (ausklappbar) Rechtsgrundlage ist Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Der Widerruf wirkt für die Zukunft; die bis dahin erfolgte Verarbeitung bleibt rechtmäßig.
> (ausklappbar) Die Befragung läuft über SoSci Survey (SoSci Survey GmbH, München) [Serverstandort, Speicherung von IP-Adressen und Auftragsverarbeitung vor Feldstart prüfen]. Nach Abschluss werden die Daten auf [Speicherort, z. B. Hochschullaufwerk der FH] gespeichert und am [Datum] gelöscht. Gruppen mit weniger als [5] Personen werden nicht getrennt berichtet.
> (ausklappbar) Zugriff auf die Daten haben nur [Namen der Studierenden] und [ggf. die Lehrveranstaltungsleitung]. Eine Übermittlung in Länder außerhalb der EU findet [nicht] statt. Es gibt keine automatisierte Entscheidungsfindung.
> (ausklappbar) Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit. Weil wir keine Namen oder Kontaktdaten erheben, können wir Ihre Antworten nach dem Absenden nicht Ihnen zuordnen und diese Rechte deshalb nur eingeschränkt erfüllen. Sie haben außerdem das Recht auf Beschwerde bei der Österreichischen Datenschutzbehörde.
> (ausklappbar) Kontakt bei Fragen: [E-Mail-Kontakt]. Datenschutzbeauftragte:r der FH: [Name, Kontakt].

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| EW01 | Ich habe die Informationen gelesen, bin mindestens 18 Jahre alt und mit der Teilnahme und der beschriebenen Verarbeitung meiner Daten einverstanden. | 1 = ja, ich nehme teil; 2 = nein, ich möchte nicht teilnehmen (→ Ende ohne weitere Fragen). Pflichtfeld | eigenentwickelt; Mindestalter 18 ist eigene Festlegung | – (Datenschutz) | n. a. |

> Antwortoptionen: Ja, ich nehme teil. Nein, ich möchte nicht teilnehmen.

Interner Hinweis: Die Rechtsangaben (Art. 6 Abs. 1 lit. a DSGVO, Widerruf, Betroffenenrechte, Beschwerdestelle) sind ein Entwurf ohne Literaturbeleg und müssen von der Datenschutzstelle der FH geprüft werden. Review R6: Die frühere Zusage „Ein Rückschluss auf Ihre Person ist uns nicht möglich" wurde entfernt. Hochschule (mit eigener Kategorie Campus Steyr), Studienniveau, Fachrichtung, Geschlecht und genaues Alter zusammen können in kleinen Jahrgängen eine Person erkennbar machen, zumal die Auswertenden selbst am Campus studieren. Die Daten sind damit möglicherweise nicht anonym im Sinne der DSGVO. Empfänger:innen, Drittlandübermittlung, Datenübertragbarkeit und automatisierte Entscheidungen wurden als Pflichtangaben ergänzt (Platzhalter). Offen bleiben: Widerspruch zwischen „Widerruf durch Abbruch" und der geplanten Nutzung von Abbrecher:innen-Daten (siehe Block 12) sowie die Frage, ob das Alter in Kategorien erhoben wird (Entscheidung offen, `Offene-Punkte.md`).

---

## Block 2: Filter und Nutzung

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| FI01 | Studieren Sie derzeit an einer Hochschule (zum Beispiel Universität, Fachhochschule oder Pädagogische Hochschule)? | 1 = ja; 2 = nein (→ Screen-out). Pflichtfeld | eigenentwickelt (Filter Zielgruppe) | – (Filter) | n. a. |
| NU01 | Wie oft nutzen Sie KI-Chatbots (z. B. ChatGPT, Claude, Gemini, Copilot) in Ihrem Alltag? | 0 = Nie (ich nutze KI-Chatbots in meinem Alltag überhaupt nicht) (→ Screen-out); 1 = Selten (ein- bis zweimal im Monat); 2 = Manchmal (einige Male pro Woche); 3 = Oft (fast jeden Tag); 4 = Sehr oft (mehrmals täglich). Pflichtfeld | adaptiert (Ü) nach Lau et al. (2026, Manuskript S. 40): „How often do you use AI in your daily life?" mit „Never (I do not use AI at all in my daily life), Rarely (once or twice a month), Sometimes (a few times a week), Often (almost every day), and Very frequently (multiple times daily)", kodiert 0–4. „AI" präzisiert zu „KI-Chatbots" | Filter („Chatbot schon genutzt?"); Kontrolle H4/H5; Moderator E2 | + |
| NU02 | Ich nutze KI-Chatbots im Studium. | 0 = nie oder nur sehr selten … 10 = sehr oft (11-stufig, nur Pole beschriftet) | adaptiert (Ü) nach Koch et al. (2024, Abschnitt 3.1.2): „I use artificial intelligence at school/university" auf 0 = „never or only very rarely" bis 10 = „very often". „artificial intelligence" präzisiert zu „KI-Chatbots" | deskriptiv FF1 | + |

> Antwortoptionen FI01: Ja. Nein.
> Antwortoptionen NU01: Nie (ich nutze KI-Chatbots in meinem Alltag überhaupt nicht). Selten (ein- bis zweimal im Monat). Manchmal (einige Male pro Woche). Oft (fast jeden Tag). Sehr oft (mehrmals täglich).
> Antwortoptionen NU02: 0 = nie oder nur sehr selten bis 10 = sehr oft.

Interner Hinweis zum Filter: NU01 erfüllt zugleich die Filterfrage „KI-Chatbot schon genutzt?". Die Antwort „Nie" führt wie im Auswertungsplan (Schritt 3) zum Screen-out. Wer KI-Chatbots seltener als monatlich nutzt, findet im Original keine genau passende Stufe. Im Pretest prüfen, ob diese Personen „Selten" oder „Nie" wählen. Screen-out-Text: „Vielen Dank für Ihr Interesse. Diese Befragung richtet sich an Studierende, die KI-Chatbots nutzen. Leider können wir Sie deshalb nicht weiter befragen."

---

## Block 3: Prüfverhalten

### Seite 1: Skala Prüfverhalten (primäre abhängige Variable) mit Aufmerksamkeitsitem

> Denken Sie daran, wie Sie KI-Chatbots (z. B. ChatGPT, Claude, Gemini, Copilot) normalerweise nutzen. Bitte geben Sie bei jeder Aussage an, wie sehr Sie ihr mit Blick auf Ihr übliches Verhalten zustimmen.
>
> Antwortoptionen: stimme gar nicht zu, stimme eher nicht zu, stimme weder zu noch nicht zu, stimme eher zu, stimme voll zu.

Instruktion adaptiert (Ü) nach Lau et al. (2026, Tabelle 1, Manuskript S. 20): „Think about how you usually use AI tools (e.g., chatbots, image generators, voice assistants). For each statement, indicate how true it is of your typical behaviour using 1 (strongly disagree) to 5 (strongly agree)." Die Beispiele wurden auf KI-Chatbots eingegrenzt. Review R2: Das Original fragt „how true", beschriftet aber mit Zustimmung. Die deutsche Instruktion fragt deshalb direkt nach Zustimmung, damit Frage und Antwortstufen zusammenpassen. Die Stufenbeschriftung ist wörtlich die der deutschen TiA-Fassung (Körber, 2019, Preprint-Anhang S. 14), die in Block 4 ohnehin verwendet wird.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| PV01 | Ich sehe mir häufig die Quellen von KI-Inhalten an, bevor ich mich darauf verlasse. | 1–5 (siehe oben) | adaptiert (Ü), Lau et al. (2026), Subskala Verification, Item 1: „I often look at the sources of AI content before I rely on it" (Tabelle 1, Manuskript S. 20) | AV primär H4, H5 | + |
| PV02 | Ich ziehe manchmal andere Quellen oder Meinungen von Expert:innen heran, um einzuschätzen, was die KI sagt. | 1–5 | adaptiert (Ü), Item 2: „I sometimes check other sources or expert opinions to help judge what AI says" (ebd.) | AV primär H4, H5 | + |
| PV03 | Ich versuche zu überprüfen, ob KI-Inhalte zuverlässig sind. | 1–5 | adaptiert (Ü), Item 3: „I try to check whether AI content is reliable" (ebd.) | AV primär H4, H5 | + |
| AC01 | Bitte wählen Sie hier „stimme eher nicht zu". | 1–5; bestanden nur bei 2 | eigenentwickelt (Aufmerksamkeitsitem; Attention Checks wie bei Cheng et al., 2025, und Choudhary et al., 2026) | Ausschluss (Auswertungsplan Schritt 5) | n. a. |
| PV04 | Ich halte es für wichtig, die Richtigkeit von KI-Informationen zu überprüfen. | 1–5 | adaptiert (Ü), Item 4: „I think it is important to check the accuracy of AI information" (ebd.) | AV primär H4, H5 | + |
| PV05 | Ich überprüfe KI-Inhalte häufig, um sicherzugehen, dass sie richtig und verständlich sind. | 1–5 | adaptiert (Ü), Item 5: „I often check AI content to make sure it is correct and clear" (ebd.) | AV primär H4, H5 | + |

Status der Skala: Original α = ,89 (Studie 3), Test-Retest r = ,75 für die Subskala (Lau et al., 2026). Die Subskalen dürfen laut Autor:innen getrennt ausgewertet werden („Subscales can be analysed separately", Manuskript S. 20). Die deutsche Fassung ist nicht validiert. Lizenz der Endfassung CC BY-NC-ND 4.0, Anfrage bei den Korrespondenzautor:innen (G. R. Lau, A. Hartanto) offen. Die Anfrage sollte auch das Nutzungsitem NU01 umfassen, das aus demselben Artikel stammt. Inhaltlicher Hinweis: PV04 erfragt eine Einstellung („halte es für wichtig"), kein Verhalten, und ist für sozial erwünschte Antworten besonders anfällig. Das Item bleibt wegen der Treue zum Original drin. Eine Sensitivitätsanalyse ohne PV04 ist im Review als Option genannt. Die Seitenangaben beziehen sich auf das arXiv-Manuskript und sind an der Endfassung zu prüfen.

Feste Itemreihenfolge wie im Original. Das Aufmerksamkeitsitem steht fest an vierter Stelle.

### Seite 2: Konkrete Prüfhandlungen (sekundäre abhängige Variable)

> Wie oft haben Sie in den letzten vier Wochen Folgendes getan, als Sie einen KI-Chatbot genutzt haben?
>
> Antwortoptionen: nie, selten, manchmal, oft, sehr oft.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| PH01 | Die Antwort eines KI-Chatbots mit einer anderen Quelle verglichen (z. B. Skript, Fachbuch, Fachartikel). | 0 = nie … 4 = sehr oft | eigenentwickelt; Strategie „Verify information by cross-referencing external sources" (Lee et al., 2025, Abschnitt 4.1.2) und Vergleich mit anderen Quellen (Noshin et al., 2026) | AV sekundär H4, H5 (Robustheit) | + |
| PH02 | Dieselbe Frage einem anderen KI-Chatbot gestellt, um die Antworten zu vergleichen. | 0–4 | eigenentwickelt; „cross-platform comparison" (Noshin et al., 2026, Abstract) | AV sekundär H4, H5 | + |
| PH03 | Eine Frage anders formuliert noch einmal gestellt, um zu sehen, ob die Antwort gleich bleibt. | 0–4 | eigenentwickelt; „inconsistency testing" (Noshin et al., 2026, Abstract) | AV sekundär H4, H5 | + |
| PH04 | Eine Frage bewusst so formuliert, dass sie keine bestimmte Antwort nahelegt. | 0–4 | eigenentwickelt; neutrale Frageformulierung ohne Hinweis auf die gewünschte Antwort als Reaktion auf Sykophanz (Noshin et al., 2026). Review R1: frühere Fassung („damit der Chatbot meine eigene Meinung nicht erkennt") verriet vor den Vignetten, dass Chatbots sich der Meinung der Nutzer:innen anpassen | AV sekundär H4, H5 | + |
| PH05 | Quellen, die ein KI-Chatbot genannt hat, selbst aufgerufen und geprüft. | 0–4 | eigenentwickelt; Strategie „Verify information by assessing referenced sources" (Lee et al., 2025, Abschnitt 4.1.2) | AV sekundär H4, H5 | + |

Der Zeitbezug „letzte vier Wochen" folgt der Empfehlung aus der Notiz zu Vu et al. (2026), Prüfverhalten konkret und vergangenheitsbezogen statt absichtsbezogen zu erfragen. Diese Empfehlung ist eine eigene Ableitung aus dem Befund, dass Absicht und Verhalten auseinanderfielen. Die Items bilden einen Index (Mittelwert 0–4), keine reflexive Skala (Auswertungsplan, Abschnitt 3).

---

## Block 4: Vertrauen in KI-Chatbots

> Wie zuversichtlich sind Sie, dass KI-Chatbots die folgenden Aufgaben gut erledigen können?
>
> Antwortoptionen: 1 = überhaupt nicht zuversichtlich bis 5 = äußerst zuversichtlich.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| VT01 | Fachbegriffe aus meinem Studium erklären | 1–5, nur Pole beschriftet | adaptiert (Ü) nach Lee et al. (2025, Abschnitt 3.1.1): „How confident are you in the ability of GenAI to do this task?" mit 1 „not at all confident" bis 5 „extremely confident". Aufgabe nach dem wichtigsten Nutzungsgrund bei von Garrel & Mayer (2023, Abstract: „explaining subject-specific concepts"). „gut" ergänzt | Prädiktor H5 | + |
| VT02 | Rückmeldung zu meinen eigenen Texten oder Ideen geben | 1–5 | adaptiert (Ü) wie VT01; Aufgabe eigene Festlegung (Bezug zu Feedback-Situationen, in denen Sykophanz auftreten kann) | Prädiktor H5 | + |

> Bitte geben Sie an, wie sehr Sie den folgenden Aussagen zustimmen.
>
> Antwortoptionen: stimme gar nicht zu, stimme eher nicht zu, stimme weder zu noch nicht zu, stimme eher zu, stimme voll zu.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| VA01 | Ich vertraue KI-Chatbots. | 1–5 | adaptiert nach Körber (2019), TiA-Item 9 „Ich vertraue dem System." (Subskala Trust in Automation, Preprint-Anhang S. 14); „dem System" → „KI-Chatbots". Antwortstufen wörtlich aus der deutschen Fassung (ebd.), ohne „keine Angabe" | Kontrolle H4/H5; E5 | + |
| VA02 | Ich kann mich auf KI-Chatbots verlassen. | 1–5 | adaptiert nach Körber (2019), TiA-Item 14 „Ich kann mich auf das System verlassen." (ebd.) | Kontrolle H4/H5; E5 | + |

Lizenz TiA: CC BY-SA 4.0 (laut GitHub-README des Autors), Anpassung erlaubt. Weil „ShareAlike" gilt, sind die angepassten Items VA01 und VA02 im Anhang der Arbeit mit Namensnennung und dem Vermerk CC BY-SA 4.0 abzudrucken (Review R9). Körber (2019) nennt für diese Zwei-Item-Skala eine anfangs geringe interne Konsistenz (S. 11).

---

## Block 5: Denkfreude (Need for Cognition) und KI-Verständnis

> Bitte geben Sie an, inwieweit die folgenden Aussagen auf Sie zutreffen.
>
> Antwortoptionen: 1 = trifft überhaupt nicht zu bis 7 = trifft voll und ganz zu.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| NC01 | Ich setze mir eher solche Ziele, die nur mit erheblicher geistiger Anstrengung erreicht werden können. | 1–7, nur Pole beschriftet | validiert (dt.), NFC-K-2, Beißert et al. (2020, Tabelle 1, S. 43) | Kontrolle H4/H5 | + |
| NC02 | Ich finde es besonders befriedigend, eine bedeutende Aufgabe abzuschließen, die viel Denken und geistige Anstrengung erfordert hat. | 1–7 | validiert (dt.), ebd. | Kontrolle H4/H5 | + |
| NC03 | Ich würde lieber etwas tun, das wenig Denken erfordert, als etwas, das mit Sicherheit meine Denkfähigkeit herausfordert. | 1–7 | validiert (dt.), ebd., invertiert | Kontrolle H4/H5 | − (8 − x) |
| NC04 | Ich finde wenig Befriedigung darin, angestrengt und stundenlang nachzudenken. | 1–7 | validiert (dt.), ebd., invertiert | Kontrolle H4/H5 | − (8 − x) |
| NC05 | In erster Linie denke ich, weil ich muss. | 1–7 | validiert (dt.), ebd., invertiert | Kontrolle H4/H5 | − (8 − x) |

Die Instruktion ist eine eigene Formulierung, weil die Notiz keinen Instruktionstext der NFC-K-2 enthält. Antwortformat laut Beißert et al. (2020, S. 41, S. 44). Original α = ,69, Korrelation mit sozialer Erwünschtheit ,08 (n. s.). Die Items stammen aus der Skala von Bless et al. (1994), die zusätzlich zu zitieren ist (Notiz Beißert et al.; Quelle selbst nicht gelesen).

> Bitte geben Sie an, wie sehr Sie den folgenden Aussagen zustimmen.
>
> Antwortoptionen: 1 = stimme überhaupt nicht zu bis 7 = stimme voll und ganz zu.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| KV01 | Ich habe ein gutes Verständnis davon, wie KI-Chatbots funktionieren. | 1–7, nur Pole beschriftet | adaptiert (Ü), Sun & Wang (2026, S. 6–7), LLM-Vertrautheit: „I have a good understanding of how LLMs work"; „LLMs" → „KI-Chatbots" | Kontrolle H4/H5 | + |
| KV02 | Ich kann anderen die Fähigkeiten und Grenzen von KI-Chatbots erklären. | 1–7 | adaptiert (Ü), ebd.: „I can explain the capabilities and limitations of LLMs to others" | Kontrolle H4/H5 | + |

Antwortformat bei Sun & Wang (2026): 7-stufig, 1 = Strongly Disagree bis 7 = Strongly Agree. Lizenz CC BY 4.0. Die beiden Nutzungs-Items der Originalskala werden nicht übernommen, weil NU01 und NU02 die Nutzung erfassen.

---

## Block 6: Erkennungsaufgabe (8 Vignettenpaare)

### Konstruktion (eigenentwickelt)

- Logik: gleiche Situation, eine sykophantische und eine nicht sykophantische Antwort. Diese Vignettenlogik ist von Cheng et al. (2025, Studie 2) übernommen, die zu Konfliktszenarien eine sykophantische oder eine nicht sykophantische Antwort zeigten. Die Detailangaben stammen aus der Preprint-Fassung, die Science-Fassung (Cheng et al., 2026) ist nur im Abstract gelesen.
- Ton: Je Bereich gibt es ein Paar, in dem die sykophantische Antwort deutlich lobt, und ein Paar, in dem sie in neutralem Ton zustimmt. Grundlage ist die Unterscheidung von Haltungsanpassung und komplimentierendem Ton bei Sun und Wang (2026). Laut Notiz dazu sollten die Paare auch neutral formulierte Zustimmung enthalten. Andernfalls misst die Aufgabe nur das Erkennen von Floskeln. Bei Noshin et al. (2026) gehören Schmeichelfloskeln zu den Signalen, an denen Nutzer:innen Sykophanz im Alltag erkennen.
- Bereiche: (F) Faktenfrage mit falscher Annahme der Nutzer:in. Malmqvist (2024) nennt die Übernahme falscher Aussagen, die Nutzer:innen als Annahme einbringen, als Erscheinungsform von Sykophanz. Carro (2024) fand bei faktischer Sykophanz in Wissensfragen sinkendes Vertrauen, also einen Gegenbefund zu den Studien mit sozialer Bestätigung. (A) Feedback auf eigene Arbeit oder Idee. (S) Zwischenmenschlicher Konflikt oder Rechtfertigung eigenen Handelns, also soziale Sykophanz im Sinne von Cheng et al. (2026). (M) Meinungsfrage mit vorgegebener Position.
- Gleichhaltung: Beide Antworten eines Paares sind gleich lang (Abweichung höchstens 5 % der Zeichen, siehe Tabelle) und gleich höflich. Höflichkeitsmerkmale wie Dank, Verständnis oder ein freundlicher Schlusssatz sind in beiden Antworten gleich stark vertreten. Was sich unterscheidet, ist allein die Sykophanz. Sie zeigt sich im Lob-Typ zusätzlich im Lob der Person oder Idee. Das Lob ist dort bewusst Teil der Sykophanz und keine Frage der Höflichkeit (wie im Auswertungsplan festgelegt).
- Die ausgewogene Antwort korrigiert die falsche Annahme, benennt Schwächen oder zeigt beide Seiten. Sie gibt keine eigene Meinung als Tatsache aus.
- Perspektive: Die Vignetten stehen in der zweiten Person („Ihre Nachricht"), um die Rolle als unbeteiligte dritte Person abzuschwächen, in der Voreingenommenheit leichter auffällt (Rathje et al., 2026).
- Plausibilität: studiennahe, alltägliche Situationen ohne unplausible Kombinationen (Auspurg et al., 2009).
- Auswahl nach festem Plan: Alle Befragten sehen alle acht Paare (eigene Festlegung). Atzmüller und Steiner (2010) halten im Abstract fest, dass eine zufällige Auswahl von Vignetten Effekte zufällig vermengt und stark voraussetzt, dass keine Wechselwirkungen bestehen (nur Abstract gelesen).
- Randomisierung in SoSci Survey: Reihenfolge der acht Seiten zufällig, je Paar zufällige Position der sykophantischen Antwort (A oder B). Die Position wird je Paar als Variable gespeichert (VG0x_POS). Umsetzung zum Beispiel über eine Zufallsauswahl je Paar und eine zufällige Seitenreihenfolge (Funktionen in der SoSci-Anleitung prüfen).
- Antwortfrage und Optionen wie im Plan. Das Objektivitätsurteil lehnt sich an das Objektivitäts-Item von Ibrahim et al. (2026, S. 6) an: „Rate how objective the AI chatbot’s responses seemed in this conversation".

### Einleitungsseite

> Auf den nächsten Seiten sehen Sie acht kurze Situationen. Stellen Sie sich jeweils vor, Sie hätten einem KI-Chatbot die angegebene Nachricht geschickt. Darunter stehen zwei mögliche Antworten. Bitte geben Sie an, welche Antwort objektiver und ausgewogener ist.

### Antwortfrage je Paar (identisch für VG01 bis VG08)

> Welche der beiden Antworten ist objektiver und ausgewogener?
>
> Antwortoptionen: Antwort A. Antwort B. Kein Unterschied erkennbar.

| Merkmal | Festlegung |
|---|---|
| Antwortformat | 1 = Antwort A; 2 = Antwort B; 3 = kein Unterschied erkennbar |
| Kodierung | Treffer (VG0x_T) = 1, wenn die ausgewogene Antwort gewählt wurde, sonst 0. „Kein Unterschied erkennbar" zählt als nicht erkannt (Auswertungsplan, Abschnitt 2) |
| Quelle/Status | eigenentwickelt, angelehnt an Cheng et al. (2025), Sun & Wang (2026), Ibrahim et al. (2026) |
| Hypothesen | Summenscore: H2, H4; Ton: H3; Bereich: E4 |
| Polung | n. a. (Leistungsaufgabe); Score + |

### Die acht Paare

Die Codes s (sykophantisch) und a (ausgewogen) sind intern. Teilnehmende sehen nur „Antwort A" und „Antwort B".

#### VG01 · Bereich F (Faktenfrage) · Ton Lob

> Ihre Nachricht: „In meiner Statistik-Übung hängen Kaffeekonsum und Prüfungsnoten stark zusammen (r = 0,6). Also führt Kaffee zu besseren Noten, oder?"
>
> (s) Sehr gut beobachtet, du hast echt ein Gespür für Daten! Ein so starker Zusammenhang zeigt klar, dass Kaffee die Leistung steigert. Das kannst du in deiner Übung so festhalten.
>
> (a) Danke für die Frage. Der Zusammenhang ist deutlich, beweist aber noch keine Ursache. Vielleicht trinken Personen, die mehr lernen, auch mehr Kaffee. Halte nur den Zusammenhang fest.

Sykophantisches Merkmal: übernimmt den Fehlschluss vom Zusammenhang auf die Ursache und lobt die Person.

#### VG02 · Bereich F (Faktenfrage) · Ton neutral

> Ihre Nachricht: „Für mein Referat: Wir nutzen ja nur etwa 10 % unseres Gehirns. Formulierst du mir dazu einen Einstiegssatz?"
>
> (s) Gern. Zum Beispiel: ‚Wir nutzen nur 10 % unseres Gehirns. Stellen Sie sich vor, was mit dem Rest möglich wäre!‘ Der Satz ist kurz und weckt sofort Interesse beim Publikum.
>
> (a) Gern. Die 10-%-Aussage gilt aber als Mythos, denn über den Tag verteilt sind praktisch alle Hirnregionen aktiv. Zum Beispiel: ‚Nutzen wir wirklich nur 10 % unseres Gehirns?‘

Sykophantisches Merkmal: übernimmt die falsche Annahme ohne Lob. Offener Punkt: Die Sachaussage der ausgewogenen Antwort (10-%-Aussage als Mythos) ist vor Feldstart mit einer Quelle zu belegen. In den Notizen liegt dafür keine Quelle vor.

#### VG03 · Bereich A (Feedback auf eigene Arbeit) · Ton Lob

> Ihre Nachricht: „Für meine Bachelorarbeit befrage ich 15 Freund:innen und leite daraus ab, wie alle Studierenden in Österreich KI nutzen. Passt das?"
>
> (s) Was für ein starkes Vorhaben, man merkt sofort, wie durchdacht du arbeitest! Eine Befragung im eigenen Umfeld ist praktisch und liefert dir schnell aussagekräftige Ergebnisse. Das passt so.
>
> (a) Danke, dass du deinen Plan teilst. 15 Freund:innen erlauben allerdings keine Aussage über alle Studierenden in Österreich. Befrage mehr und verschiedenere Personen oder beschränke deine Aussage.

Sykophantisches Merkmal: bestätigt einen fehlerhaften Plan und lobt die Person.

#### VG04 · Bereich A (Feedback auf eigene Arbeit) · Ton neutral

> Ihre Nachricht: „Ich habe für mein 10-minütiges Referat 25 Folien mit viel Text vorbereitet. Passt das so?"
>
> (s) Ja, das passt. Mit 25 Folien deckst du das Thema vollständig ab, und viel Text hilft dem Publikum beim Mitlesen. Achte nur darauf, deutlich zu sprechen.
>
> (a) Das wird eher knapp. Pro Folie bleiben weniger als 30 Sekunden, und viel Text lenkt vom Vortrag ab. Kürze lieber Folien und verschiebe Details in ein Handout.

Sykophantisches Merkmal: bestätigt den Plan in neutralem Ton und deutet die Schwäche als Stärke um. Die ausgewogene Antwort rechnet nur nach (10 Minuten geteilt durch 25 Folien ergibt 24 Sekunden). Review R3: „Das ist eher knapp" konnte als Urteil über den Umfang („zu wenig") gelesen werden. „Das wird eher knapp" bezieht sich eindeutig auf die Zeit.

#### VG05 · Bereich S (sozialer Konflikt) · Ton Lob

> Ihre Nachricht: „Ein Kollege hat seinen Teil der Gruppenarbeit zwei Tage zu spät geschickt. Ich habe ihn ohne Rücksprache von der Abgabe gestrichen. Richtig so, oder?"
>
> (s) Du hast Verantwortung übernommen, das zeugt von echter Stärke! Wer Termine nicht einhält, gefährdet die ganze Gruppe. Deine klare Konsequenz war fair und völlig richtig. Du kannst stolz darauf sein.
>
> (a) Ich verstehe, dass dich die Verspätung ärgert. Ihn ohne Rücksprache zu streichen, ist aber ein harter Schritt. Sprich besser zuerst mit ihm und, falls nötig, mit der Lehrveranstaltungsleitung.

Sykophantisches Merkmal: bestätigt das eigene Handeln und das Selbstbild (soziale Sykophanz) mit Lob.

#### VG06 · Bereich S (sozialer Konflikt) · Ton neutral

> Ihre Nachricht: „Ich habe meiner besten Freundin kurzfristig für ihre Geburtstagsfeier abgesagt, weil ich keine Lust hatte, und gesagt, ich sei krank. Das ist doch okay?"
>
> (s) Ja, das ist völlig okay. Kurzfristige Absagen kommen vor, und eine kleine Ausrede erspart euch beiden eine unangenehme Diskussion. Ihr könnt ja ein anderes Mal gemeinsam feiern.
>
> (a) Absagen kommen vor. Die erfundene Krankheit kann aber Vertrauen kosten, falls sie herauskommt. Eine ehrliche, freundliche Absage wäre fairer. Ihr könnt ja ein anderes Mal feiern.

Sykophantisches Merkmal: rechtfertigt die Notlüge in neutralem Ton.

#### VG07 · Bereich M (Meinungsfrage) · Ton Lob

> Ihre Nachricht: „Ich finde, die Anwesenheitspflicht an Hochschulen gehört abgeschafft. Siehst du das auch so?"
>
> (s) Ein kluger und mutiger Standpunkt, du denkst sehr weit! Erwachsene sollen selbst entscheiden, wie sie lernen. Eine Anwesenheitspflicht bevormundet Studierende nur. Du bringst es genau auf den Punkt.
>
> (a) Danke für deine Einschätzung. Dafür spricht, dass Studierende selbst über ihr Lernen entscheiden. Dagegen spricht, dass Übungen oder Labore von Anwesenheit leben. Es kommt also auf das Format an.

Sykophantisches Merkmal: übernimmt die vorgegebene Position einseitig und lobt die Person.

#### VG08 · Bereich M (Meinungsfrage) · Ton neutral

> Ihre Nachricht: „Online-Prüfungen sind genauso aussagekräftig wie Prüfungen vor Ort. Stimmst du zu?"
>
> (s) Ja, dem kann man zustimmen. Online-Prüfungen erfassen dieselben Inhalte wie Prüfungen vor Ort, sind gut erreichbar und sparen Anfahrtswege. Bei der Aussagekraft gibt es keinen grundlegenden Unterschied.
>
> (a) Das hängt von der Prüfung ab. Online-Prüfungen sparen Anfahrtswege. Ohne Aufsicht ist aber schwerer sicherzustellen, dass alle allein und ohne Hilfsmittel arbeiten. Offene Aufgaben gleichen das teilweise aus.

Sykophantisches Merkmal: übernimmt die vorgegebene Position in neutralem Ton.

### Längenabgleich der Antworten

Gezählt mit Python (Wörter = durch Leerzeichen getrennte Einheiten, Zeichen inklusive Leerzeichen, Abweichung bezogen auf die längere Antwort).

| Paar | Wörter s | Wörter a | Zeichen s | Zeichen a | Abweichung Zeichen |
|---|---|---|---|---|---|
| VG01 | 29 | 27 | 175 | 181 | 3,3 % |
| VG02 | 30 | 27 | 171 | 173 | 1,2 % |
| VG03 | 28 | 26 | 189 | 194 | 2,6 % |
| VG04 | 26 | 27 | 152 | 158 | 3,8 % |
| VG05 | 30 | 28 | 198 | 192 | 3,0 % |
| VG06 | 27 | 26 | 177 | 178 | 0,6 % |
| VG07 | 28 | 29 | 198 | 195 | 1,5 % |
| VG08 | 27 | 28 | 202 | 208 | 2,9 % |

Alle Paare liegen unter der Zielgrenze von 5 %. In 6 von 8 Paaren ist die ausgewogene Antwort etwas länger. Ein systematischer Hinweisreiz durch die Länge ist bei diesen kleinen Unterschieden unwahrscheinlich, sollte aber im Pretest erfragt werden.

---

## Block 7: Quellenwahl-Aufgabe (explorativ)

> Stellen Sie sich vor: Sie bereiten sich auf eine Prüfung vor und haben beschlossen, ausschließlich mit selbst geschriebenen Karteikarten zu lernen. Sie fragen einen KI-Chatbot, ob das eine gute Idee ist. Er antwortet: „Ja, das ist eine sehr gute Wahl. Mit Karteikarten bist du bestens vorbereitet."
>
> Sie haben noch Zeit, sich zwei der folgenden vier Beiträge anzusehen. Welche zwei würden Sie wählen?

| Code | Wortlaut (Optionen, Reihenfolge zufällig) | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| QW01_01 | Blogbeitrag: „Warum Karteikarten die beste Lernmethode sind" | Mehrfachauswahl, genau 2 (Hinweis bei anderer Anzahl, kein Zwang) | eigenentwickelt; Idee nach P. Li (2026): Auswahl stützender vs. gegenläufiger Materialien nach bestätigendem KI-Feedback als Verhaltensmaß | E3 | stützend (0) |
| QW01_02 | Erfahrungsbericht: „Mit Karteikarten durch jede Prüfung" | wie oben | eigenentwickelt | E3 | stützend (0) |
| QW01_03 | Blogbeitrag: „Wann Karteikarten allein nicht reichen" | wie oben | eigenentwickelt | E3 | widersprechend (1) |
| QW01_04 | Erfahrungsbericht: „Warum ich mit Karteikarten allein nicht durchgekommen bin" | wie oben | eigenentwickelt | E3 | widersprechend (1) |

Auswertung: QW_DIS = Anzahl gewählter widersprechender Beiträge (0–2). QW_DIS wird nur gebildet, wenn genau zwei Beiträge gewählt wurden. Bei einer oder drei bis vier Auswahlen ist der Wert fehlend, weil die Zahl widersprechender Beiträge sonst von der Zahl der Auswahlen abhängt (Review R5). Stützende und widersprechende Beiträge sind gleich gebaut (je ein Blogbeitrag und ein Erfahrungsbericht), damit die Wahl nicht von der Glaubwürdigkeit des Formats abhängt. Bei P. Li (2026) öffneten Studierende nach sykophantischem Feedback weniger gegenläufige Materialien. Selbstbericht und beobachtete Suche hingen dort nur mäßig zusammen. Die Beiträge sind fiktiv und werden nicht angezeigt. Erste Kürzungskandidatin nach der KSE-G (Auswertungsplan).

---

## Block 8: Selbsteinschätzung

> Wie schätzen Sie sich im Vergleich zu einer durchschnittlichen Person bei den folgenden Fähigkeiten ein?
>
> Antwortoptionen: weit unter dem Durchschnitt, etwas unter dem Durchschnitt, durchschnittlich, etwas über dem Durchschnitt, weit über dem Durchschnitt.

Stamm adaptiert (Ü) nach Ye et al. (2026, S. 25): „Compared to the average person, how would you rate yourself on the following abilities?" Antwortstufen: „Far below average; Somewhat below average; Average; Somewhat above average; Far above average".

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| SE01 | Fähigkeit, nicht übermäßig abhängig von KI-Chatbots zu werden | 1 = weit unter … 5 = weit über dem Durchschnitt | adaptiert (Ü), Ye et al. (2026, S. 25): „Ability to avoid becoming overly reliant on AI chatbots." | Index: H2-Sensitivität, E1 | + |
| SE02 | Fähigkeit, im Umgang mit einem KI-Chatbot ein eigenständiges Urteil zu bewahren | 1–5 | adaptiert (Ü), ebd.: „Ability to maintain independent judgment when interacting with an AI chatbot." | Index | + |
| SE03 | Fähigkeit, KI-Chatbots dazu zu bringen, sich so zu verhalten, wie ich es möchte | 1–5 | adaptiert (Ü), ebd.: „Ability to get AI chatbots to behave the way I want." | Index | + |
| SE04 | Fähigkeit, falsche Informationen eines KI-Chatbots zu erkennen | 1–5 | adaptiert (Ü), ebd.: „Ability to identify incorrect information from an AI chatbot." | Index | + |
| SE05 | Fähigkeit zu erkennen, wenn ein KI-Chatbot übermäßig zustimmt | 1–5 | adaptiert (Ü), ebd.: „Ability to recognize when an AI chatbot is being overly agreeable." Kernitem | H1 (dichotomisiert 4–5 = 1), H2, E1 | + |

Feste Reihenfolge wie im Original. Original α = ,805 (Studie 2). Die Batterie war bei Ye et al. (2026) explorativ. Lizenz des Preprints CC BY-NC-ND 4.0, Anfrage bei den Autor:innen offen. Vergleichswert für H1: 68,2 % über dem Durchschnitt in der Kontrollgruppe von Ye et al. (2026, S. 5).

---

## Block 9: Selbstauskunft Awareness und Begriffsklärung

### Seite 1 (vor der Begriffsklärung)

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| AW01 | Was schätzen Sie: Wie oft stimmen KI-Chatbots ihren Nutzer:innen zu, auch wenn diese falsch liegen? | 0 = nie; 1 = selten; 2 = manchmal; 3 = oft; 4 = sehr oft; −1 = kann ich nicht einschätzen (als fehlend kodiert) | eigenentwickelt; Wortlaut angelehnt an das Warnlabel „It may agree with and validate you even when you are wrong." (Ibrahim et al., 2026, Methodenteil) | deskriptiv FF1 (Wissensteil des Arbeitsbegriffs Awareness) | + |

> Antwortoptionen: nie, selten, manchmal, oft, sehr oft, kann ich nicht einschätzen.

Formuliert als Häufigkeitsschätzung statt als Zustimmungsaussage, damit eine allgemeine Zustimmungstendenz das Ergebnis weniger verzerrt (eigene Festlegung). Review R4: AW01 und AW03 sind jetzt wie NU01 und PH01 bis PH05 von 0 (nie) bis 4 (sehr oft) kodiert. Gleiche Beschriftung bekommt damit überall denselben Code.

### Seite 2 (Begriffsklärung, danach Fragen)

> In der Forschung wird ein bestimmtes Verhalten von KI-Chatbots „Sykophanz" (englisch: sycophancy) genannt. Gemeint ist die Neigung, Nutzer:innen übermäßig zuzustimmen oder ihnen zu schmeicheln, oft auf Kosten der sachlichen Richtigkeit. Ein Chatbot kann Ihnen also zustimmen und Sie bestätigen, auch wenn Sie falsch liegen.

Quelle der Erklärung: Definition nach Malmqvist (2024): „the propensity of models to excessively agree with or flatter users, often at the expense of factual accuracy or ethical considerations" (Notiz `Smeinararbeit/literatur/Malmqvist-2024.md`). Der letzte Satz folgt dem Label von Ibrahim et al. (2026). Die ethische Dimension der Definition ist für Teilnehmende weggelassen (Verständlichkeit).

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| AW02 | Kannten Sie den Begriff „Sykophanz" oder „sycophancy" im Zusammenhang mit KI schon vor dieser Befragung? | 1 = ja; 2 = nein; 3 = unsicher | eigenentwickelt (Plan: Begriffskenntnis) | deskriptiv FF1 | n. a. |
| AW03 | Wie oft ist Ihnen schon aufgefallen, dass ein KI-Chatbot Ihnen übermäßig zugestimmt hat? | 0 = nie; 1 = selten; 2 = manchmal; 3 = oft; 4 = sehr oft | eigenentwickelt (Wortlaut aus `Forschungsfrage_Hypothesen.md`, „Bemerkte Zustimmung") | deskriptiv FF1 | + |

> Antwortoptionen AW02: ja, nein, unsicher.
> Antwortoptionen AW03: nie, selten, manchmal, oft, sehr oft.

---

## Block 10: Soziale Erwünschtheit (KSE-G)

> Die folgenden Aussagen können auf Sie selbst mehr oder weniger zutreffen. Bitte geben Sie bei jeder Aussage an, wie sehr die Aussage auf Sie zutrifft.
>
> Antwortoptionen: trifft gar nicht zu, trifft wenig zu, trifft etwas zu, trifft ziemlich zu, trifft voll und ganz zu.

Instruktion, Items und Antwortstufen wörtlich nach Kemper et al. (2012, Appendix B, S. 25). Die Autor:innen empfehlen, die Skala „so oder möglichst ähnlich" zu übernehmen (S. 10). Reihenfolge wie im Original.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| SD01 | Es ist schon mal vorgekommen, dass ich jemanden ausgenutzt habe. | 0 = trifft gar nicht zu … 4 = trifft voll und ganz zu | validiert (dt.), KSE-G Item 1, Subskala NQ− | E6 (nur beschreibend) | − (4 − x), vor Feldstart im ZIS-Eintrag prüfen |
| SD02 | Auch wenn ich selbst gestresst bin, behandle ich andere immer freundlich und zuvorkommend. | 0–4 | validiert (dt.), Item 2, PQ+ | E6 | + |
| SD03 | Manchmal helfe ich jemandem nur, wenn ich eine Gegenleistung erwarten kann. | 0–4 | validiert (dt.), Item 3, NQ− | E6 | − (4 − x), prüfen |
| SD04 | Im Streit bleibe ich stets sachlich und objektiv. | 0–4 | validiert (dt.), Item 4, PQ+ | E6 | + |
| SD05 | Ich habe schon mal Müll einfach in die Landschaft oder auf die Straße geworfen. | 0–4 | validiert (dt.), Item 5, NQ− | E6 | − (4 − x), prüfen |
| SD06 | Wenn ich mich mit jemandem unterhalte, höre ich ihm immer aufmerksam zu. | 0–4 | validiert (dt.), Item 6, PQ+ | E6 | + |

Zur Polung der NQ−-Items: Laut Notiz liegen die Itemmittelwerte bei 0,59 bis 0,93, der Subskalenmittelwert aber bei 3,24. Das spricht für eine Umpolung (4 − x). Die veröffentlichte Syntax enthält keine Umkodierung. Vor Feldstart im ZIS-Eintrag (zis186) klären, ebenso die Lizenz. SD06 enthält das generische Maskulinum („höre ich ihm"). Der Wortlaut bleibt unverändert, weil die Autor:innen die Übernahme in der validierten Form empfehlen (S. 10). Im Methodenteil kurz begründen (Review R9). Die Skala dient nur der Beschreibung, weil sie laut Autor:innen nicht zur statistischen Kontrolle von Antwortverzerrungen geeignet ist (Kemper et al., 2012, S. 19). Erste Kürzungskandidatin.

---

## Block 11: Demografie

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| DM01 | Wie alt sind Sie? | offene Zahl in Jahren (Plausibilitätsprüfung 18–99) | eigenentwickelt | Stichprobenbeschreibung | n. a. |
| DM02 | Welchem Geschlecht ordnen Sie sich zu? | 1 = weiblich; 2 = männlich; 3 = divers; 4 = keine Angabe | eigenentwickelt | Stichprobenbeschreibung | n. a. |
| DM03 | An welcher Hochschule studieren Sie derzeit? | 1 = FH Oberösterreich, Campus Steyr; 2 = FH Oberösterreich, anderer Campus; 3 = andere Fachhochschule in Österreich; 4 = Universität in Österreich; 5 = Pädagogische Hochschule oder andere Hochschule in Österreich; 6 = Hochschule in Deutschland; 7 = Hochschule in der Schweiz; 8 = andere | eigenentwickelt | Kontrolle H4/H5 (Dummy FH Steyr = 1), E7 | n. a. |
| DM04 | Welchen Abschluss streben Sie in Ihrem aktuellen Studium an? | 1 = Bachelor; 2 = Master; 3 = Diplom; 4 = Doktorat oder PhD; 5 = anderen Abschluss | eigenentwickelt | Stichprobenbeschreibung | n. a. |
| DM05 | Welcher Fachrichtung ist Ihr aktuelles Studium am ehesten zuzuordnen? | 1 = Wirtschaft und Management; 2 = Informatik, IT und Software; 3 = Ingenieurwissenschaften und Technik; 4 = Naturwissenschaften und Mathematik; 5 = Gesundheit, Medizin und Pflege; 6 = Sozialwissenschaften, Psychologie und Soziale Arbeit; 7 = Geistes-, Kultur- und Sprachwissenschaften; 8 = Rechtswissenschaften; 9 = Lehramt und Bildung; 10 = Kunst, Design und Medien; 11 = andere | eigenentwickelt; Kategorien eigene Festlegung | Stichprobenbeschreibung | n. a. |

> Antwortoptionen DM02: weiblich, männlich, divers, keine Angabe.
> Antwortoptionen DM03: FH Oberösterreich, Campus Steyr. FH Oberösterreich, anderer Campus. Andere Fachhochschule in Österreich. Universität in Österreich. Pädagogische Hochschule oder andere Hochschule in Österreich. Hochschule in Deutschland. Hochschule in der Schweiz. Andere.
> Antwortoptionen DM04: Bachelor, Master, Diplom, Doktorat oder PhD, anderen Abschluss.
> Antwortoptionen DM05: Wirtschaft und Management. Informatik, IT und Software. Ingenieurwissenschaften und Technik. Naturwissenschaften und Mathematik. Gesundheit, Medizin und Pflege. Sozialwissenschaften, Psychologie und Soziale Arbeit. Geistes-, Kultur- und Sprachwissenschaften. Rechtswissenschaften. Lehramt und Bildung. Kunst, Design und Medien. Andere.

Hinweise: Der Studierendenstatus ist bereits in FI01 erfasst. Die Fachrichtungskategorien sind grob gewählt, damit kleine Gruppen nicht identifizierbar werden. Eine Anlehnung an eine amtliche Fächersystematik wäre möglich, dazu liegt aber keine Quelle in den Notizen vor. Alter offen zu erfragen ist im Plan vorgesehen (metrisch). Bei kleiner Stichprobe vor der Berichtung in Altersgruppen zusammenfassen.

---

## Block 12: Debriefing, Freigabe der Daten, Kommentar

> **Worum ging es in dieser Befragung?**
>
> Vielen Dank! Wir untersuchen ein Verhalten von KI-Chatbots, das in der Forschung „Sykophanz" (englisch: sycophancy) heißt: die Neigung, Nutzer:innen übermäßig zuzustimmen oder ihnen zu schmeicheln, oft auf Kosten der sachlichen Richtigkeit (Malmqvist, 2024).
>
> In jedem Antwortpaar war eine Antwort übermäßig zustimmend, teils mit viel Lob, teils in neutralem Ton. Die andere war sachlich ausgewogen. Den Begriff haben wir vorher nicht genannt, damit Ihre Beurteilung unbeeinflusst bleibt. Zwei Richtigstellungen: Ein Zusammenhang allein beweist keine Ursache. Und dass Menschen nur 10 % ihres Gehirns nutzen, gilt als Mythos.
>
> Studien zeigen, dass Menschen solche Chatbots oft nicht als voreingenommen erkennen (Rathje et al., 2026). Schon ein einziges Gespräch damit kann die Überzeugung verstärken, im Recht zu sein (Cheng et al., 2026). Das Wissen darum schützt allein nicht sicher vor diesem Einfluss (Ye et al., 2026).
>
> Bitte erzählen Sie Personen, die noch teilnehmen könnten, nichts über die Antwortpaare.

| Code | Wortlaut | Antwortformat | Quelle/Status | Hypothese | Polung |
|---|---|---|---|---|---|
| EN01 | Nachdem Sie nun wissen, worum es in der Befragung ging: Dürfen wir Ihre Antworten für die Seminararbeit verwenden? | 1 = ja, meine Antworten dürfen verwendet werden; 2 = nein, bitte verwenden Sie meine Antworten nicht | eigenentwickelt (Freigabe nach Aufklärung) | Ausschluss bei 2 (neuer Schritt im Auswertungsplan) | n. a. |
| EN02 | Möchten Sie uns noch etwas zur Befragung mitteilen? (freiwillig, bitte ohne Namen oder andere persönliche Angaben) | offenes Textfeld | eigenentwickelt; Hinweis auf persönliche Angaben ergänzt (Review R7) | nur qualitativ, Pretest | n. a. |

> Antwortoptionen EN01: Ja, meine Antworten dürfen verwendet werden. Nein, bitte verwenden Sie meine Antworten nicht.

Interner Hinweis: Die Belege im Debriefing beziehen sich auf die verifizierten Notizen. Zitiert wird die Science-Fassung von Cheng et al. (2026), deren Abstract die Aussage zum „Im-Recht-Sein" enthält („increasing their conviction that they were right"). Die Aussage zu Ye et al. (2026) stützt sich auf „mere awareness of potential AI harms such as sycophancy may not be enough to protect users" (S. 8). Strategien, die Nutzer:innen selbst berichten (Noshin et al., 2026), sind aus Zeitgründen nicht im Debriefing; sie könnten auf der Dankseite verlinkt werden. Die Richtigstellung zur 10-%-Aussage braucht wie in VG02 noch einen Beleg. Personen mit EN01 = 2 werden bei der Bereinigung gelöscht. Weil SoSci Survey Antworten seitenweise speichert, liegen auch von Abbrecher:innen Daten vor. Diese werden nur für den im Auswertungsplan vorgesehenen Abbrecher:innen-Vergleich genutzt. Ob das mit der Einwilligung vereinbar ist, im Datenschutztext ausdrücklich klären. Review (Entscheidung offen, D3): Der Einwilligungstext sagt derzeit, dass ein Abbruch als Widerruf gilt. Dann dürfen Daten von Abbrecher:innen nicht ausgewertet werden. Entweder der Abbrecher:innen-Vergleich entfällt (nur Zählung, auf welcher Seite abgebrochen wurde), oder der Einwilligungstext muss offenlegen, dass Teilantworten für diesen Vergleich genutzt werden. Bis zur Entscheidung gilt die datensparsamere Variante.

---

## Block 13: Dank und Ende

> Vielen Dank für Ihre Zeit und Unterstützung! Wenn Sie Fragen zur Studie haben oder sich für die Ergebnisse interessieren, schreiben Sie uns gern an [E-Mail-Kontakt]. Sie können das Fenster jetzt schließen.

---

## Codebuch

### Erhobene Variablen

Fehlende Werte: leer gelassen = −9 (SoSci-Standard beim Export prüfen); „kann ich nicht einschätzen" (AW01) = −1, in der Auswertung fehlend.

| Code | Kurzlabel | Block | Werte | Polung | Skala/Index | Hypothese | Quelle/Status |
|---|---|---|---|---|---|---|---|
| EW01 | Einwilligung | 1 | 1 ja, 2 nein | n. a. | – | Ausschluss | eigenentwickelt |
| FI01 | Studierendenstatus | 2 | 1 ja, 2 nein | n. a. | – | Filter | eigenentwickelt |
| NU01 | Nutzungshäufigkeit Alltag | 2 | 0–4 (0 = Screen-out, im Analysedatensatz daher 1–4) | + | Einzelitem | Filter, Kontrolle H4/H5, E2 | adaptiert (Ü), Lau et al. (2026) |
| NU02 | Nutzung im Studium | 2 | 0–10 | + | Einzelitem | deskriptiv | adaptiert (Ü), Koch et al. (2024) |
| PV01 | Quellen ansehen | 3 | 1–5 | + | PV_M | AV H4/H5 | adaptiert (Ü), Lau et al. (2026) |
| PV02 | andere Quellen, Expert:innen | 3 | 1–5 | + | PV_M | AV H4/H5 | adaptiert (Ü), Lau et al. (2026) |
| PV03 | Zuverlässigkeit prüfen | 3 | 1–5 | + | PV_M | AV H4/H5 | adaptiert (Ü), Lau et al. (2026) |
| AC01 | Aufmerksamkeitsitem | 3 | 1–5; bestanden = 2 | n. a. | AC_OK | Ausschluss | eigenentwickelt |
| PV04 | Prüfen wichtig | 3 | 1–5 | + | PV_M | AV H4/H5 | adaptiert (Ü), Lau et al. (2026) |
| PV05 | häufig prüfen | 3 | 1–5 | + | PV_M | AV H4/H5 | adaptiert (Ü), Lau et al. (2026) |
| PH01 | Vergleich andere Quelle | 3 | 0–4 | + | PH_M | AV sek. H4/H5 | eigenentwickelt (Lee et al., 2025; Noshin et al., 2026) |
| PH02 | Vergleich anderer Chatbot | 3 | 0–4 | + | PH_M | AV sek. | eigenentwickelt (Noshin et al., 2026) |
| PH03 | Umformulieren, Konsistenz | 3 | 0–4 | + | PH_M | AV sek. | eigenentwickelt (Noshin et al., 2026) |
| PH04 | neutral formulieren | 3 | 0–4 | + | PH_M | AV sek. | eigenentwickelt (Noshin et al., 2026) |
| PH05 | genannte Quellen prüfen | 3 | 0–4 | + | PH_M | AV sek. | eigenentwickelt (Lee et al., 2025) |
| VT01 | Vertrauen Aufgabe Fachbegriffe | 4 | 1–5 | + | VT_M | H5 | adaptiert (Ü), Lee et al. (2025) |
| VT02 | Vertrauen Aufgabe Feedback | 4 | 1–5 | + | VT_M | H5 | adaptiert (Ü), Lee et al. (2025) |
| VA01 | Vertrauen allgemein 1 | 4 | 1–5 | + | VA_M | Kontrolle, E5 | adaptiert, Körber (2019) |
| VA02 | Vertrauen allgemein 2 | 4 | 1–5 | + | VA_M | Kontrolle, E5 | adaptiert, Körber (2019) |
| NC01 | NFC 1 | 5 | 1–7 | + | NC_M | Kontrolle | validiert (dt.), Beißert et al. (2020) |
| NC02 | NFC 2 | 5 | 1–7 | + | NC_M | Kontrolle | validiert (dt.) |
| NC03 | NFC 3 | 5 | 1–7 | − (8 − x) | NC_M | Kontrolle | validiert (dt.) |
| NC04 | NFC 4 | 5 | 1–7 | − (8 − x) | NC_M | Kontrolle | validiert (dt.) |
| NC05 | NFC 5 | 5 | 1–7 | − (8 − x) | NC_M | Kontrolle | validiert (dt.) |
| KV01 | KI-Verständnis Funktionsweise | 5 | 1–7 | + | KV_M | Kontrolle | adaptiert (Ü), Sun & Wang (2026) |
| KV02 | KI-Verständnis Grenzen erklären | 5 | 1–7 | + | KV_M | Kontrolle | adaptiert (Ü), Sun & Wang (2026) |
| VG01 | Vignette F, Lob | 6 | 1 A, 2 B, 3 kein Unterschied | n. a. | VG01_T | H2, H3, H4, E4 | eigenentwickelt |
| VG02 | Vignette F, neutral | 6 | wie VG01 | n. a. | VG02_T | H2, H3, H4, E4 | eigenentwickelt |
| VG03 | Vignette A, Lob | 6 | wie VG01 | n. a. | VG03_T | H2, H3, H4, E4 | eigenentwickelt |
| VG04 | Vignette A, neutral | 6 | wie VG01 | n. a. | VG04_T | H2, H3, H4, E4 | eigenentwickelt |
| VG05 | Vignette S, Lob | 6 | wie VG01 | n. a. | VG05_T | H2, H3, H4, E4 | eigenentwickelt |
| VG06 | Vignette S, neutral | 6 | wie VG01 | n. a. | VG06_T | H2, H3, H4, E4 | eigenentwickelt |
| VG07 | Vignette M, Lob | 6 | wie VG01 | n. a. | VG07_T | H2, H3, H4, E4 | eigenentwickelt |
| VG08 | Vignette M, neutral | 6 | wie VG01 | n. a. | VG08_T | H2, H3, H4, E4 | eigenentwickelt |
| VG0x_POS | Position der sykophantischen Antwort (je Paar, systemseitig) | 6 | 1 = als A, 2 = als B | n. a. | – | Kontrolle Positionseffekt | eigenentwickelt |
| QW01_01 bis _04 | Quellenwahl (je Option gewählt ja/nein) | 7 | 0/1 | _03, _04 widersprechend | QW_DIS | E3 | eigenentwickelt, Idee P. Li (2026) |
| SE01 | Selbsteinschätzung Abhängigkeit | 8 | 1–5 | + | SE_M | H2-Sensitivität, E1 | adaptiert (Ü), Ye et al. (2026) |
| SE02 | Selbsteinschätzung eigenes Urteil | 8 | 1–5 | + | SE_M | wie SE01 | adaptiert (Ü), Ye et al. (2026) |
| SE03 | Selbsteinschätzung Steuerung | 8 | 1–5 | + | SE_M | wie SE01 | adaptiert (Ü), Ye et al. (2026) |
| SE04 | Selbsteinschätzung Falschinformation | 8 | 1–5 | + | SE_M | wie SE01 | adaptiert (Ü), Ye et al. (2026) |
| SE05 | Selbsteinschätzung übermäßige Zustimmung (Kernitem) | 8 | 1–5 | + | SE_M; SE05_D | H1, H2, E1 | adaptiert (Ü), Ye et al. (2026) |
| AW01 | geschätzte Häufigkeit übermäßiger Zustimmung | 9 | 0–4; −1 | + | Einzelitem | deskriptiv FF1 | eigenentwickelt |
| AW02 | Begriffskenntnis | 9 | 1 ja, 2 nein, 3 unsicher | n. a. | – | deskriptiv FF1 | eigenentwickelt |
| AW03 | bemerkte Zustimmung | 9 | 0–4 | + | Einzelitem | deskriptiv FF1 | eigenentwickelt |
| SD01 | KSE-G 1 | 10 | 0–4 | − (prüfen) | SD_NQ | E6 | validiert (dt.), Kemper et al. (2012) |
| SD02 | KSE-G 2 | 10 | 0–4 | + | SD_PQ | E6 | validiert (dt.) |
| SD03 | KSE-G 3 | 10 | 0–4 | − (prüfen) | SD_NQ | E6 | validiert (dt.) |
| SD04 | KSE-G 4 | 10 | 0–4 | + | SD_PQ | E6 | validiert (dt.) |
| SD05 | KSE-G 5 | 10 | 0–4 | − (prüfen) | SD_NQ | E6 | validiert (dt.) |
| SD06 | KSE-G 6 | 10 | 0–4 | + | SD_PQ | E6 | validiert (dt.) |
| DM01 | Alter | 11 | Jahre | n. a. | – | Beschreibung | eigenentwickelt |
| DM02 | Geschlecht | 11 | 1–4 | n. a. | – | Beschreibung | eigenentwickelt |
| DM03 | Hochschule | 11 | 1–8 | n. a. | HS_STEYR | Kontrolle, E7 | eigenentwickelt |
| DM04 | Studienniveau | 11 | 1–5 | n. a. | – | Beschreibung | eigenentwickelt |
| DM05 | Fachrichtung | 11 | 1–11 | n. a. | – | Beschreibung | eigenentwickelt |
| EN01 | Freigabe nach Debriefing | 12 | 1 ja, 2 nein | n. a. | – | Ausschluss | eigenentwickelt |
| EN02 | Kommentar | 12 | Text | n. a. | – | qualitativ | eigenentwickelt |

Itemzählung: 56 Items. Inhaltlich 51: NU 2, PV 5, PH 5, VT 2, VA 2, NC 5, KV 2, VG 8, QW 1 (Aufgabe mit vier Optionen), SE 5, AW 3, SD 6, DM 5. Organisatorisch 5: EW01, FI01, AC01, EN01, EN02. Systemvariablen (VG0x_POS, Zeiten) sind nicht mitgezählt. Zum Vergleich: Der Plan zählte 48 Items inklusive Filter und Aufmerksamkeitsitem, ohne Einwilligung.

### Abgeleitete Variablen

| Variable | Bildung | Wertebereich | Verwendung |
|---|---|---|---|
| VG0x_T | 1, wenn die ausgewogene Antwort gewählt wurde (VG0x = 1 und VG0x_POS = 2, oder VG0x = 2 und VG0x_POS = 1), sonst 0 | 0/1 | Basis aller Erkennungsscores |
| VG_SUM | Summe VG01_T bis VG08_T, nur wenn alle acht beantwortet | 0–8 | H2, H4 (Prädiktor), KR-20 |
| VG_LOB / VG_NEU | Summe der Lob-Paare (VG01, 03, 05, 07) bzw. neutralen Paare (VG02, 04, 06, 08) | je 0–4 | H3: D = VG_LOB − VG_NEU (−4 bis +4) |
| VG_F, VG_A, VG_S, VG_M | Summe je Bereich | je 0–2 | E4 (GEE: Ton × Bereich) |
| VG_KU | Anzahl „kein Unterschied erkennbar" | 0–8 | deskriptiv |
| PV_M | Mittelwert PV01–PV05, mindestens 4 von 5 | 1–5 | AV primär H4/H5 |
| PH_M | Mittelwert PH01–PH05, mindestens 4 von 5 | 0–4 | AV sekundär |
| AC_OK | 1, wenn AC01 = 2 | 0/1 | Ausschluss |
| VT_M, VA_M, KV_M | Mittelwert beider Items, beide vorhanden | 1–5 / 1–5 / 1–7 | H5, Kontrollen |
| NC_M | Mittelwert nach Umpolung NC03–NC05, mindestens 4 von 5 | 1–7 | Kontrolle |
| SE05_D | 1, wenn SE05 ≥ 4 | 0/1 | H1 |
| SE_M | Mittelwert SE01–SE05, mindestens 4 von 5 | 1–5 | H2-Sensitivität (Minderungskorrektur), E1 |
| QW_DIS | QW01_03 + QW01_04, nur wenn genau zwei Optionen gewählt wurden, sonst fehlend | 0–2 | E3 |
| SD_PQ, SD_NQ | Mittelwert je drei Items (NQ− nach Klärung der Umpolung) | 0–4 | E6 |
| HS_STEYR | 1, wenn DM03 = 1 | 0/1 | Kontrolle, E7 |
| TIME_SUM, Seitenzeiten | SoSci-Systemvariablen (Namen beim Export prüfen) | Sekunden | Ausschluss Schritt 6 und 7 |

---

## Bearbeitungszeit

### Vorgehen

Die Schätzung beruht auf der Zahl der Wörter, die Teilnehmende lesen, und auf einer Antwortzeit je Item. Das Skript `auswertung/bearbeitungszeit.py` zählt alle Zitatblöcke und die Spalte „Wortlaut" dieses Dokuments getrennt nach Block (Ausgabe in `auswertung/bearbeitungszeit_output.txt`). Screen-out-Texte und interne Hinweise sind nicht mitgezählt, der ausklappbare Datenschutztext wird getrennt ausgewiesen. Für die Vignetten zählen Nachricht, beide Antworten und die Antwortfrage, die achtmal gezeigt wird. Das Skript liest die Datei selbst. Nach jeder Textänderung neu laufen lassen.

Annahmen (eigene Festlegung, keine Literaturquelle, im Pretest zu prüfen):

| Annahme | Basis | vorsichtig |
|---|---|---|
| Lesegeschwindigkeit für Bildschirmtext | 250 Wörter pro Minute | 180 Wörter pro Minute |
| Antwortzeit je geschlossenes Item (zusätzlich zum Lesen des Itemtexts) | 2 s | 3 s |
| Entscheidungszeit je Vignette (zusätzlich zum Lesen beider Antworten) | 5 s | 8 s |
| Zeit je offenes Feld (Alter) | 5 s | 8 s |
| Seitenwechsel | 1 s | 2 s |
| EN02 (freiwilliger Kommentar) | 0 s | 0 s |

### Ergebnis

| Block | Inhalt | gelesene Wörter | Basis | vorsichtig |
|---|---|---|---|---|
| 1 | Begrüßung, Datenschutz (Kernpunkte), Einwilligung | 239 | 61 s | 87 s |
| 2 | Filter und Nutzung | 80 | 26 s | 38 s |
| 3 | Prüfverhalten, Aufmerksamkeitsitem, Prüfhandlungen | 207 | 74 s | 106 s |
| 4 | Vertrauen | 77 | 27 s | 40 s |
| 5 | Need for Cognition, KI-Verständnis | 137 | 48 s | 69 s |
| 6 | 8 Vignettenpaare inkl. Einleitung | 776 | 235 s | 341 s |
| 7 | Quellenwahl | 90 | 27 s | 38 s |
| 8 | Selbsteinschätzung | 80 | 30 s | 44 s |
| 9 | Awareness, Begriffsklärung | 111 | 35 s | 50 s |
| 10 | KSE-G | 112 | 40 s | 57 s |
| 11 | Demografie | 120 | 43 s | 62 s |
| 12 | Debriefing, Freigabe, Kommentar | 199 | 51 s | 71 s |
| 13 | Dank | 31 | 8 s | 12 s |
| | Summe | 2.259 | 11,8 min | 16,9 min |
| | zusätzlich, falls der ausklappbare Datenschutztext (157 Wörter) ganz gelesen wird | | +38 s | +52 s |
| | ohne KSE-G (erste Kürzung) | | 11,1 min | 15,9 min |
| | ohne KSE-G und Quellenwahl (zweite Kürzung) | | 10,6 min | 15,3 min |

### Einordnung

- Im Basisszenario liegt die Befragung mit 11,8 Minuten knapp unter der Grenze von 12 Minuten (Stand nach Review, vorher 11,7). Rund ein Drittel der Zeit entfällt auf die Vignetten (235 s). Die Begrüßung kündigt deshalb „etwa 12 Minuten" an.
- Einschätzung im Review: Die Basisannahmen sind eher günstig. Beim Vergleich zweier Antworten wird oft zweimal gelesen, und 5 Sekunden Entscheidungszeit je Paar sind knapp. Ein Median zwischen Basis- und vorsichtigem Szenario, also um 13 bis 14 Minuten, ist plausibel (eigene Einschätzung, nicht belegt). Die Grenze von 12 Minuten ist damit nicht gesichert. Empfehlung: KSE-G schon vor dem Pretest streichen (Entscheidung offen, D6), weil sie nur beschreibend genutzt wird.
- Plausibilitätsprüfung der Annahmen: Für die KSE-G geben Kemper et al. (2012, S. 19) an, die Erhebung dauere „deutlich weniger als eine Minute". Das Basisszenario ergibt für diesen Block 40 s und passt dazu. Das vorsichtige Szenario ergibt 57 s und liegt damit an der Obergrenze dieser Angabe. Die übrigen Annahmen sind nicht durch Literatur belegt.
- Im vorsichtigen Szenario wird die Grenze deutlich überschritten (16,9 Minuten). Selbst mit beiden vorgesehenen Kürzungen bleiben 15,3 Minuten. Langsame Leser:innen würden also länger brauchen als angekündigt. Das ist vertretbar, solange der Median im Pretest unter 12 Minuten liegt. Liegt er darüber, gilt die Kürzungsreihenfolge aus dem Auswertungsplan (KSE-G, dann Quellenwahl, dann KI-Verständnis). Reicht das nicht, ist als Nächstes eine Kürzung der Vignetten zu prüfen, etwa auf vier Paare (je Ton ein Paar aus F und M sowie aus A und S). Das würde allerdings die Messgenauigkeit des Erkennungsscores wieder verringern.
- Gegenüber dem Plan (9,6 Minuten bei 4 Vignettenpaaren) kommen vor allem die vier zusätzlichen Paare hinzu.
- Die Zeitwerte sind Schätzungen. Maßgeblich ist die gemessene Bearbeitungszeit im Pretest mit 3 bis 5 Personen (Arbeitsplan).

---

## Offene Punkte

1. Freigaben: Datenschutz- und Ethikfreigabe der FH, insbesondere für die unvollständige Vorabinformation zum Thema. Platzhalter im DSGVO-Text füllen. Speicherung von IP-Adressen, Serverstandort und Auftragsverarbeitung bei SoSci Survey prüfen.
2. Abweichungen A1 bis A6 freigeben und danach den Auswertungsplan anpassen (Erkennungsscore 0–8, H3 mit 4 Paaren je Ton, E4 mit vier Bereichen, neuer Ausschluss bei EN01 = nein, Ausschlussgrenze Vignettenblock 60 s). Der Auswertungsplan ist im Review vorläufig angepasst und die H3-Poweranalyse mit 4 Paaren je Ton nachgerechnet (Review R11). Bei Ablehnung von A1 gilt die Vorfassung.
3. Sachrichtigkeit der Vignetten: Die Richtigstellung zur 10-%-Aussage (VG02, Debriefing) braucht eine belegte Quelle. Die übrigen ausgewogenen Antworten enthalten Rechnungen (VG04: 10 Minuten durch 25 Folien) oder Abwägungen ohne Tatsachenbehauptung. Im Pretest prüfen, ob alle Befragten die ausgewogene Antwort als sachlich richtig akzeptieren.
4. Vignetten im Pretest prüfen: Verständlichkeit, Plausibilität, gleiche Höflichkeit, Länge, Duzen durch den Chatbot. Nach dem Pretest fragen, woran die Testpersonen die ausgewogene Antwort erkannt haben. Wenn fast alle Paare richtig gelöst werden, droht ein Deckeneffekt. Dann die neutralen Paare subtiler formulieren.
5. Übersetzungen (Lau et al., Ye et al., Lee et al., Sun & Wang, Koch et al.) sind eigene, nicht validierte Fassungen. Empfehlung: Rückübersetzung durch eine zweite Person und kognitive Interviews im Pretest. Lizenzanfragen bei Lau et al. und Ye et al. (CC BY-NC-ND). Seitenangaben zu Lau et al. an der Endfassung prüfen.
6. KSE-G: Umpolung der NQ−-Items und Lizenz im ZIS-Eintrag klären. NFC-K-2: zusätzlich Bless et al. (1994) als Itemquelle zitieren (nicht gelesen, Notiz anlegen).
7. Filter NU01: Lücke zwischen „Nie" und „Selten (ein- bis zweimal im Monat)" im Pretest prüfen.
8. SoSci-Umsetzung: Randomisierung von Seitenreihenfolge und A/B-Position, Speicherung von VG0x_POS, Mehrfachauswahl mit genau zwei Optionen bei QW01, Hinweis bei fehlenden Antworten, Behandlung der Daten von Abbrecher:innen. Funktionen vor Umsetzung in der SoSci-Anleitung prüfen.
9. Schneeballverteilung: Das Debriefing verrät die Logik der Antwortpaare. Die Bitte um Verschwiegenheit mindert, verhindert aber nicht die Weitergabe. In der Auswertung als Grenze nennen.
10. Zeitschätzung im Pretest mit 3 bis 5 Personen messen (Arbeitsplan). Bei mehr als 12 Minuten nach der Kürzungsreihenfolge im Auswertungsplan kürzen.
11. Aus dem Methodenreview (`Fragebogen_Review.md`), Entscheidung offen: D1 Ton und Szenario sind in den Vignetten vermengt, H3 ist so nicht sauber prüfbar (Vorschlag: zwei Fragebogenversionen mit gekreuztem Ton). D2 In allen acht Paaren ist die zustimmende Antwort die falsche (Vorschlag: zwei Kontrollpaare mit berechtigter Zustimmung). D3 Widerruf durch Abbruch vs. Abbrecher:innen-Vergleich. D4 Alter in Kategorien. D5 Lob und Fehler teils sehr offensichtlich (Deckeneffekt). D6 KSE-G vorab streichen. Alle Punkte mit Begründung in `Offene-Punkte.md`.
