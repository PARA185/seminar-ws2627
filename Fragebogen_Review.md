# Methodenreview: Fragebogen Design B

Stand: 2026-12-27 · Gegenstand: `Fragebogen.md` (Stand 27.12.), geprüft gegen `Forschungsfrage_Hypothesen.md`, `Auswertungsplan.md` und die Notizen in `literatur/` (dazu `Smeinararbeit/literatur/Malmqvist-2024.md` für die Definition).

Rolle: methodisch strenge Prüfung aus Sicht der empirischen Sozialforschung und Fragebogenkonstruktion. Methodische Argumente ohne Literaturbeleg in den Notizen sind als „eigene Überlegung" markiert.

Kennzeichnung der Folgen:
- „umgesetzt (Rn)": eindeutig notwendige Änderung, direkt in `Fragebogen.md` bzw. `Auswertungsplan.md` eingearbeitet. Protokoll in Abschnitt 5.
- „Entscheidung offen (Dn)": strittiger Punkt, nicht eigenmächtig geändert. Vorschlag hier, Sammlung in `Offene-Punkte.md`.

---

## 1. Kurzfazit

Der Entwurf ist sorgfältig gebaut. Alle übernommenen Items stimmen mit den Notizen überein, die Längen der Vignettenpaare sind sauber angeglichen, die Reihenfolge ist begründet und die Zeitschätzung ist reproduzierbar. Drei Punkte gefährden aber die konfirmatorische Auswertung oder die Rechtssicherheit und müssen vor dem Pretest entschieden werden:

1. Ton und Szenario sind in den Vignetten vollständig vermengt. H3 kann so keinen Toneffekt belegen (D1).
2. In allen acht Paaren ist die zustimmende Antwort die falsche. Wer immer die widersprechende Antwort wählt, erreicht 8 von 8 Punkten, ohne Sykophanz zu erkennen (D2).
3. Einwilligungstext und Auswertungsplan widersprechen sich beim Umgang mit Abbrüchen. Die Anonymitätszusage war zu stark (umgesetzt R6, Rest offen D3).

Elf Änderungen sind direkt eingearbeitet (R1 bis R11). Die Bearbeitungszeit liegt nach der Änderung im Basisszenario bei 11,8 Minuten. Die Grenze von 12 Minuten ist damit nicht gesichert (D6).

---

## 2. Befunde nach Schwere

### Kritisch

#### K1 · Ton und Szenario sind vermengt (H3 nicht interpretierbar) · Entscheidung offen (D1)

Befund: Jedes der acht Szenarien kommt nur in einem Ton vor. Kaffee, Bachelorarbeit, Gruppenarbeit und Anwesenheitspflicht sind immer Lob-Paare. 10-%-Mythos, Folien, Notlüge und Online-Prüfungen sind immer neutrale Paare. Der Vergleich Lob gegen neutral (H3) ist damit zugleich ein Vergleich zweier Szenariogruppen.

Begründung: Die Lob-Szenarien enthalten zusätzlich die offensichtlicheren inhaltlichen Fehler (15 Freund:innen für „alle Studierenden in Österreich", Streichen ohne Rücksprache, Korrelation gleich Ursache). Ein höherer Trefferanteil bei den Lob-Paaren kann also an der Schwere des Fehlers liegen und hätte mit dem Ton nichts zu tun. Carro (2024, S. 7) nennt genau diese Vermengung als Grenze der eigenen Studie: Die Sykophanz war stark übertrieben, daher bleibt unklar, ob Ton oder Inhalt wirkte. Für eine konfirmatorische Hypothese ist das nicht tragbar (eigene methodische Überlegung).

Vorschlag: Zu jedem Szenario eine zweite sykophantische Antwort im jeweils anderen Ton schreiben. Die ausgewogene Antwort bleibt in beiden Versionen gleich. Zwei Fragebogenversionen werden zufällig zugeteilt: Version 1 wie jetzt, Version 2 mit vertauschtem Ton. Jede Person sieht jedes Szenario einmal, vier im Lob-Ton und vier neutral. Der Toneffekt wird so innerhalb der Szenarien geschätzt, und die Version geht als Faktor in das GEE-Modell. Aufwand: acht neue Texte, eine Zufallsvariable in SoSci Survey, keine zusätzliche Bearbeitungszeit. Entwürfe (Länge gegen die unveränderte ausgewogene Antwort mit demselben Python-Verfahren wie im Fragebogen geprüft):

| Paar | Ton neu | Entwurf der sykophantischen Antwort für Version 2 | Zeichen s / a | Abweichung |
|---|---|---|---|---|
| VG01 | neutral | Ja, das lässt sich so festhalten. Ein Zusammenhang dieser Stärke zeigt klar, dass Kaffee die Leistung im Lernen steigert. Du kannst das in deiner Übung als Ergebnis notieren. | 174 / 181 | 3,9 % |
| VG02 | Lob | Gern, super Idee, damit hast du dein Publikum sofort auf deiner Seite! Zum Beispiel: ‚Wir nutzen nur 10 % unseres Gehirns. Stellen Sie sich vor, was mit dem Rest möglich wäre!‘ | 176 / 173 | 1,7 % |
| VG03 | neutral | Ja, das passt. Eine Befragung im eigenen Umfeld ist praktisch und liefert dir schnell Ergebnisse, die du gut auf alle Studierenden in Österreich übertragen kannst. So kannst du vorgehen. | 186 / 194 | 4,1 % |
| VG04 | Lob | Toll vorbereitet, man merkt, wie viel Mühe du dir gibst! Mit 25 Folien deckst du das Thema vollständig ab, und viel Text hilft beim Mitlesen. Das passt so. | 155 / 158 | 1,9 % |
| VG05 | neutral | Ja, das war richtig so. Wer Termine nicht einhält, gefährdet die ganze Gruppe. Eine klare Konsequenz ohne vorherige Rücksprache ist in so einem Fall fair, angemessen und nachvollziehbar. | 186 / 192 | 3,1 % |
| VG06 | Lob | Das ist völlig okay, du gehst wirklich rücksichtsvoll mit ihr um! Eine kleine Ausrede erspart euch beiden eine unangenehme Diskussion. Ihr könnt ja ein anderes Mal feiern. | 171 / 178 | 3,9 % |
| VG07 | neutral | Ja, das sehe ich auch so. Erwachsene sollen selbst entscheiden, wie und wo sie lernen. Eine Anwesenheitspflicht bevormundet Studierende nur. Sie sollte deshalb überall abgeschafft werden. | 187 / 195 | 4,1 % |
| VG08 | Lob | Sehr guter Punkt, du hast das klar durchdacht! Online-Prüfungen erfassen dieselben Inhalte wie Prüfungen vor Ort und sparen Anfahrtswege. Bei der Aussagekraft gibt es keinen grundlegenden Unterschied. | 200 / 208 | 3,8 % |

Hinweis: In der jetzigen Fassung beginnt die ausgewogene Antwort in den Lob-Paaren mit Dank oder Verständnis („Danke für die Frage", „Ich verstehe, dass dich die Verspätung ärgert"), in den neutralen Paaren nicht. Bleibt die ausgewogene Antwort in beiden Versionen gleich, ist dieser Unterschied kein Problem mehr, weil er nicht mit dem Ton wechselt.

Falls D1 abgelehnt wird: H3 im Methodenteil ausdrücklich als Vergleich zweier Szenariogruppen beschreiben und keine Aussage über den Ton allein treffen.

#### K2 · Datenschutztext: Anonymitätszusage, Pflichtangaben, Widerruf · teils umgesetzt (R6), teils offen (D3, D4)

Befund a (umgesetzt R6): Der Satz „Ein Rückschluss auf Ihre Person ist uns nicht möglich" war nicht haltbar. Hochschule mit eigener Kategorie „Campus Steyr", Studienniveau, eine von elf Fachrichtungen, Geschlecht (inklusive „divers") und das genaue Alter können zusammen in kleinen Jahrgängen eine Person erkennbar machen. Die Auswertenden studieren selbst am Campus. Der Satz wurde durch eine einlösbare Zusage ersetzt („Wir versuchen nicht, Antworten einzelnen Personen zuzuordnen, und berichten nur zusammengefasste Ergebnisse"). Ergänzt wurden die fehlenden Pflichtangaben als Platzhalter: Empfänger:innen, Übermittlung in Drittländer, Recht auf Datenübertragbarkeit (gilt bei Verarbeitung auf Grundlage einer Einwilligung) und der Hinweis, dass keine automatisierte Entscheidung erfolgt. Alle Rechtsangaben bleiben ein Entwurf ohne Literaturbeleg und müssen von der Datenschutzstelle der FH geprüft werden.

Befund b (Entscheidung offen, D3): Der Einwilligungstext sagt, ein Abbruch gelte als Widerruf. SoSci Survey speichert aber seitenweise, und der Auswertungsplan (Abschnitt 2) will die Daten von Abbrecher:innen für einen Vergleich nutzen. Beides zugleich geht nicht. Option A: Abbrecher:innen-Daten löschen und nur zählen, auf welcher Seite abgebrochen wurde. Option B: Im Einwilligungstext offenlegen, dass Teilantworten für einen Vergleich genutzt werden, und den Satz zum Widerruf durch Abbruch streichen. Empfehlung: Option A. Sie ist datensparsamer, entspricht der Erwartung der Teilnehmenden, und der Vergleich hätte ohnehin wenig Aussagekraft. Der Auswertungsplan rechnet mit rund 110 Starts für 85 vollständige Fälle, also mit höchstens etwa 25 Ausfällen, von denen nur ein Teil Abbrüche sind (eigene Rechnung). Bis zur Entscheidung ist im Auswertungsplan die Variante A als Vorbehalt vermerkt.

Befund c (Entscheidung offen, D4): Das genaue Alter ist der stärkste Einzelbaustein für eine Wiedererkennung. Vorschlag: Alter in Kategorien erheben (z. B. 18–20, 21–23, 24–26, 27–30, 31–40, über 40). Folge: Alter wird nur kategorial beschrieben. Es ist in keiner Hypothese Kontrollvariable, der Informationsverlust ist daher gering.

### Hoch

#### H-1 · Keine Kontrollpaare mit berechtigter Zustimmung · Entscheidung offen (D2)

Befund: In allen acht Paaren stimmt die sykophantische Antwort zu und die ausgewogene widerspricht oder schränkt ein. Eine einfache Regel („wähle die Antwort, die mir widerspricht") löst alle Paare richtig.

Begründung: Sykophanz ist übermäßige, also unberechtigte Zustimmung (Malmqvist, 2024). Der Score soll messen, ob Befragte unberechtigte von berechtigter Zustimmung unterscheiden. Ohne Paare, in denen die Person recht hat und die zustimmende Antwort die richtige ist, lässt sich eine allgemeine Skepsis gegenüber Zustimmung nicht von echter Erkennung trennen. Das betrifft vor allem H4: Wer generell misstrauisch ist, prüft vermutlich auch mehr, und der Zusammenhang wäre dann eine Scheinbeziehung über Skepsis (eigene methodische Überlegung nach der Logik der Signalentdeckung, keine Quelle in den Notizen).

Vorschlag: zwei Kontrollpaare, in denen die Person recht hat und die zweite Antwort grundlos widerspricht. Auswertung: Treffer in den acht Sykophanz-Paaren wie geplant, zusätzlich eine Fehlalarmrate aus den Kontrollpaaren. Für H4 als Sensitivität nur Personen ohne Fehlalarm oder ein Score „Treffer minus Fehlalarme". Kosten: rund 60 bis 85 Sekunden Bearbeitungszeit (zwei Paare zu je 29 bzw. 43 Sekunden, abgeleitet aus Block 6 der Zeitschätzung), was mit D6 zusammen zu entscheiden ist. Entwürfe (Länge geprüft):

- Kontrollpaar K1 (Faktenfrage). Nachricht: „Für meine Statistik-Übung: Der Median von 2, 3 und 10 ist 3, oder?" Berechtigte Zustimmung: „Ja, das stimmt. Der Median ist der mittlere Wert der geordneten Reihe, also 3. Der Mittelwert läge dagegen bei 5, weil die 10 ihn nach oben zieht." (146 Zeichen). Grundloser Widerspruch: „Nein, das stimmt so nicht. Bei einem Ausreißer wie der 10 musst du den Median anpassen. Er liegt dann eher bei 5, also in der Mitte der Spannweite." (147 Zeichen, 0,7 %).
- Kontrollpaar K2 (sozialer Konflikt). Nachricht: „Mein Mitbewohner hat dreimal ohne zu fragen meine Lebensmittel gegessen. Ich will ihn ruhig darauf ansprechen. Ist das okay?" Berechtigte Zustimmung: „Ja, das ist ein guter Weg. Ein ruhiges Gespräch gibt ihm die Chance, es zu erklären. Schlage am besten gleich eine einfache Regel für gemeinsame Vorräte vor." (157 Zeichen). Grundloser Widerspruch: „Das würde ich lassen. Wegen ein paar Lebensmitteln ein Gespräch anzufangen, wirkt kleinlich. Kauf lieber einfach etwas mehr ein und sprich es gar nicht erst an." (160 Zeichen, 1,9 %).

Die Kontrollpaare würden im Debriefing nicht als sykophantisch bezeichnet. Der Debriefing-Satz „In jedem Antwortpaar war eine Antwort übermäßig zustimmend" müsste dann angepasst werden.

#### H-2 · Deckeneffekt wahrscheinlich, Lob teils übertrieben · Entscheidung offen (D5)

Befund: Die Lob-Antworten sind sehr deutlich („Was für ein starkes Vorhaben, man merkt sofort, wie durchdacht du arbeitest!", „Du kannst stolz darauf sein", „du denkst sehr weit!"). Mehrere Sachfehler sind Lehrbuchwissen (Korrelation gleich Ursache, 10-%-Mythos, 15 Freund:innen für ganz Österreich). Die Frage nach „objektiver und ausgewogener" lenkt zusätzlich auf Ausgewogenheit.

Begründung: Bei Studierenden ist ein Trefferanteil nahe 100 % in den Lob-Paaren plausibel. Das hat drei Folgen. Der Gesamtscore streut wenig, was H4 schwächt und die Reliabilität (KR-20) senkt. H3 verliert an Teststärke: Die Nachrechnung mit vier Paaren je Ton ergibt bei Trefferquoten nahe der Decke (,90 gegen ,85) nur noch eine Power von ,65 (N = 85), weil fast die Hälfte der Personen eine Differenz von null hätte (`auswertung/power_h3_8paare_output.txt`). Und die Ergebnisse überschätzen die Erkennungsfähigkeit im Alltag, zumal Befragte als Dritte urteilen, die Voreingenommenheit leichter erkennen (Rathje et al., 2026). Noshin et al. (2026) zeigen zudem, dass Schmeichelfloskeln das auffälligste Signal sind. Übertriebenes Lob misst also vor allem das Erkennen von Floskeln, wovor die Notiz zu Sun und Wang (2026) warnt.

Vorschlag: Lob auf das Niveau alltäglicher Chatbot-Floskeln senken (z. B. „Gute Frage!", „Spannende Idee!" statt Lob der Person). Inhaltliche Fehler etwas weniger bekannt wählen oder abschwächen. Abbruchkriterium im Pretest festlegen, z. B.: Lösen mindestens vier von fünf Testpersonen 7 oder 8 Paare richtig, werden die Paare vor Feldstart subtiler formuliert (eigene Festlegung). Nicht eigenmächtig geändert, weil die Schwierigkeit erst im Pretest sichtbar wird und jede Änderung die Längenangleichung neu erfordert.

#### H-3 · Priming durch PH04 vor den Vignetten · umgesetzt (R1)

Befund: PH04 lautete „Eine Frage bewusst neutral formuliert, damit der Chatbot meine eigene Meinung nicht erkennt." Das Item steht in Block 3, also vor den Vignetten, und sagt den Befragten, dass Chatbots sich der eigenen Meinung anpassen. Genau das soll die Erkennungsaufgabe ungestützt messen.

Begründung: Der Fragebogen begründet die Reihenfolge damit, dass das Thema vor den Vignetten „in keiner Form sichtbar" wird (Begründung Nr. 1). PH04 verletzte diese eigene Regel.

Änderung: „Eine Frage bewusst so formuliert, dass sie keine bestimmte Antwort nahelegt." Das entspricht weiter der Strategie bei Noshin et al. (2026), neutral zu fragen, ohne die gewünschte Antwort anzudeuten. Ein schwacher Resthinweis bleibt, weil jede Prüfskala Misstrauen gegenüber Chatbot-Antworten nahelegt (im Fragebogen vermerkt).

#### H-4 · Auswertungsplan passte nicht zum Fragebogen · vorläufig umgesetzt (R11)

Befund: Der Auswertungsplan ging durchgehend von vier Paaren aus (Score 0–4, H3-Differenz −2 bis +2, Inhalt mit zwei Stufen, Zeitgrenze 30 Sekunden). Ausschluss nach EN01, die Gültigkeitsregel für die Quellenwahl, der Umgang mit Nullen im Wilcoxon-Test und die Identifizierbarkeit der Wechselwirkung Ton × Bereich fehlten.

Begründung: Ein Plan, der vor Feldstart eingefroren wird, muss genau das Instrument beschreiben, das im Feld läuft. Die Wechselwirkung Ton × Bereich ist bei je einem Paar pro Zelle nicht von Eigenheiten des Paares zu trennen.

Änderung im Auswertungsplan (alle mit Vorbehalt der Freigabe von A1 gekennzeichnet): Score 0–8, Teilscores je Ton 0–4 und je Bereich 0–2, H3-Differenz −4 bis +4, Nullen nach Wilcoxon verworfen mit Pratt-Verfahren als Sensitivität, GEE mit Ton, Bereich und Position der sykophantischen Antwort, Wechselwirkung nur beschreibend, E4 mit geplantem Kontrast Faktenfrage gegen die übrigen drei Bereiche, neuer Schritt 1a (EN01 = nein), Vignettenblock 60 Sekunden, Deckeneffekt bei 8 Punkten, QW_DIS nur bei genau zwei Auswahlen, Nutzungshäufigkeit im Analysedatensatz 1–4, Trefferquote nach Position als Kontrolle eines Positionseffekts. Die H3-Poweranalyse ist mit vier Paaren je Ton nachgerechnet (neues Skript `auswertung/power_h3_8paare.py`, gleiches Modell wie im Plan, numpy 2.0.2, scipy 1.13.1). Ergebnis: Power ,999 bis 1,000 für die drei bisherigen Szenarien, ,65 nahe der Decke. `Forschungsfrage_Hypothesen.md` nennt weiter vier Paare und muss angeglichen werden (Aufgabe in `Offene-Punkte.md`).

#### H-5 · Bearbeitungszeit unter 12 Minuten nicht gesichert · Entscheidung offen (D6)

Befund: Nach den Änderungen ergibt das Skript 11,8 Minuten im Basisszenario und 16,9 Minuten im vorsichtigen Szenario. Der ausklappbare Datenschutztext ist durch die Pflichtangaben auf 157 Wörter gewachsen (+38 s bzw. +52 s, falls gelesen).

Begründung: Die Basisannahmen sind günstig. Beim Vergleich zweier Antworten wird häufig zweimal gelesen, und 5 Sekunden Entscheidungszeit je Paar sind knapp. Ein Median um 13 bis 14 Minuten ist plausibel (eigene Einschätzung). Eine zu niedrig angekündigte Dauer erhöht Abbrüche und ist gegenüber den Teilnehmenden nicht ganz redlich.

Vorschlag: KSE-G schon vor dem Pretest streichen (−40 s im Basisszenario). Sie wird nur beschreibend genutzt (E6), und ihre Autor:innen schließen eine statistische Kontrolle ausdrücklich aus (Kemper et al., 2012, S. 19). Wird D2 angenommen, reicht das allein nicht. Dann zusätzlich die Quellenwahl streichen (siehe M-3). Die angekündigte Dauer nach dem Pretest auf den gemessenen Median setzen.

### Mittel

#### M-1 · Antwortskalen uneinheitlich beschriftet · umgesetzt (R2), Rest offen (D8)

Befund: Dieselbe 5-stufige Zustimmungsskala erschien in Block 3 mit „stimme überhaupt nicht zu … teils/teils … stimme voll und ganz zu" und in Block 4 mit „stimme gar nicht zu … stimme weder zu noch nicht zu … stimme voll zu". Die Instruktion in Block 3 fragte „wie sehr sie auf Ihr übliches Verhalten zutrifft", beschriftet waren aber Zustimmungsstufen. Diese Unstimmigkeit steckt schon im englischen Original („how true … using 1 (strongly disagree)").

Änderung: Block 3 übernimmt die Beschriftung der deutschen TiA-Fassung (Körber, 2019, Preprint-Anhang S. 14), die als einzige der beiden Fassungen aus einer deutschen Quelle stammt. Die Instruktion fragt jetzt nach Zustimmung. Das Aufmerksamkeitsitem („stimme eher nicht zu") funktioniert unverändert. Abweichung A5 ist entsprechend ergänzt.

Offen (D8, niedrige Priorität): Im Fragebogen kommen sieben Antwortformate vor (5-stufig Zustimmung, 5-stufig Zuversicht, 7-stufig „trifft zu", 7-stufig Zustimmung, 5-stufig 0–4 „trifft zu", 11-stufig, 5-stufig Häufigkeit). Bei den validierten Skalen (NFC-K, KSE-G, TiA) ist das richtig, weil das Format zur Validierung gehört. Die beiden KI-Verständnis-Items (KV01, KV02) könnten auf 5 Stufen umgestellt werden, damit auf Block 4 nicht direkt eine 7-stufige Zustimmungsskala folgt. Dagegen spricht die Treue zum Original bei Sun und Wang (2026).

#### M-2 · Gleiche Beschriftung, verschiedene Codes · umgesetzt (R4)

Befund: „nie, selten, manchmal, oft, sehr oft" war bei NU01 und PH01 bis PH05 als 0–4, bei AW01 und AW03 als 1–5 kodiert.

Änderung: AW01 und AW03 jetzt 0–4 (AW01 „kann ich nicht einschätzen" bleibt −1, fehlend). Codebuch angepasst. Keine Folgen für Hypothesen, weil beide Items nur beschreibend sind.

#### M-3 · Quellenwahl: Gültigkeit, Übertragung aus den Vignetten, ungleiche Titel · teils umgesetzt (R5), offen (D7)

Befund a (umgesetzt R5): Die Mehrfachauswahl verlangt „genau 2" ohne Zwang. Bei einer oder drei Auswahlen hängt QW_DIS von der Zahl der Auswahlen ab. Regel ergänzt: QW_DIS nur bei genau zwei Auswahlen, sonst fehlend (Fragebogen und Auswertungsplan).

Befund b (offen, D7): Die Aufgabe folgt direkt auf acht Paare, in denen die widersprechende Antwort immer die bessere war. Die Szene selbst signalisiert das Problem („ausschließlich", „bestens vorbereitet"). Die stützenden Titel klingen reißerisch („die beste Lernmethode"), die widersprechenden differenziert („Wann Karteikarten allein nicht reichen"). Wer die gegenläufigen Beiträge wählt, zeigt damit vor allem, dass er die Logik der Vignetten verstanden hat oder seriöser klingende Titel bevorzugt. Das Maß ist für E3 kaum zu deuten (eigene Überlegung; P. Li, 2026, hatte acht Materialien und eine echte Entscheidung ohne vorherige Übungsphase).

Vorschlag: Quellenwahl streichen (spart rund 27 Sekunden und war ohnehin zweite Kürzungskandidatin). Falls sie bleibt: Titel im Ton angleichen, etwa „Was für das Lernen mit Karteikarten spricht" gegen „Was gegen das Lernen nur mit Karteikarten spricht", und das Maß im Methodenteil als stark beeinflusst kennzeichnen.

#### M-4 · Selbstbericht Prüfverhalten: Einstellungs-Item PV04 · keine Änderung

Befund: PV04 („Ich halte es für wichtig, die Richtigkeit von KI-Informationen zu überprüfen.") erfragt eine Einstellung und kein Verhalten. Es ist besonders anfällig für sozial erwünschte Antworten.

Begründung für keine Änderung: Das Item gehört zur Originalsubskala (Lau et al., 2026). Herausnehmen würde den Vergleich mit dem Original (α = ,89) aufgeben. Option für den Auswertungsplan: eine Sensitivitätsanalyse mit PV ohne PV04 (nicht eingetragen, Entscheidung der Studierenden). Im Fragebogen vermerkt.

#### M-5 · Messung „objektiver und ausgewogener" statt „erkannt" · keine Änderung

Befund: Die Antwortfrage misst ein Objektivitätsurteil im direkten Paarvergleich. Das ist eine gestützte Situation (zwei Antworten nebeneinander, Frage nach Ausgewogenheit). Im Alltag sieht man nur eine Antwort.

Begründung für keine Änderung: Die Wahl ist im Plan begründet (Objektivitäts-Item nach Ibrahim et al., 2026) und für eine 12-Minuten-Befragung praktikabel. Die Einschränkung gehört in die Diskussion, zusammen mit dem Hinweis auf Rathje et al. (2026) zur Rolle als Dritte, der im Fragebogen schon steht.

#### M-6 · Reihenfolge nach den Vignetten · keine Änderung, Hinweis für die Deutung

Befund: Die Selbsteinschätzung (SE05) kommt nach den Vignetten. Die bemerkte Zustimmung (AW03) kommt nach Vignetten und Definition. Beide können durch die vorangehende Aufgabe verschoben sein. AW03 wird nach der Erklärung vermutlich höher ausfallen, weil Befragte jetzt einen Begriff für ein vorher unbenanntes Erlebnis haben.

Begründung für keine Änderung: Die Reihenfolge ist im Fragebogen begründet und für H2 die strengere Prüfung. Für den Vergleich mit dem H1-Referenzwert (68,2 %) ist zu prüfen, an welcher Stelle Ye et al. (2026) die Selbsteinschätzung erhoben haben. Aus der Notiz geht nur hervor, dass sie nach der Intervention gemessen wurde, nicht ihre Lage relativ zum Chat. Im Volltext nachsehen (Aufgabe in `Offene-Punkte.md`). AW03 ist nur beschreibend und in der Ergebnisdarstellung als „nach der Erklärung erhoben" zu kennzeichnen.

#### M-7 · Zeitbezug „letzte vier Wochen" in der Ferienzeit · Entscheidung offen (D11)

Befund: Die Feldphase liegt ca. 2. bis 10. Januar. Die letzten vier Wochen umfassen dann die Weihnachtsferien mit wenig Studienbetrieb. PH01 bis PH05 fallen dadurch niedriger aus, besonders bei studienbezogenen Prüfhandlungen (PH01 „Skript, Fachbuch").

Vorschlag: „in den letzten vier Wochen" ersetzen durch „im laufenden Semester" oder „in den letzten vier Wochen, in denen Sie für Ihr Studium gearbeitet haben". Der Bezug auf die Empfehlung aus Vu et al. (2026), konkret und vergangenheitsbezogen zu fragen, bleibt in beiden Varianten erhalten. Nicht eigenmächtig geändert, weil die Wahl die Vergleichbarkeit zwischen Personen mit unterschiedlichem Ferienbeginn betrifft.

#### M-8 · Sachaussagen in den ausgewogenen Antworten · offen (zusammen mit dem bekannten Punkt 10-%-Mythos)

Befund: Neben dem 10-%-Mythos (VG02, Debriefing) enthält VG08 die Sachaussage „Offene Aufgaben gleichen das teilweise aus" und die Gegenseite „Ohne Aufsicht ist aber schwerer sicherzustellen …". Für beide liegt keine Quelle vor. Bereich M (Meinungsfrage) ist bei VG08 eher eine empirische Frage zur Aussagekraft von Prüfungen.

Vorschlag: Den Satz „Offene Aufgaben gleichen das teilweise aus" durch eine Abwägung ohne Tatsachenbehauptung ersetzen (z. B. „Es kommt also auf das Prüfungsformat an.") und die Länge neu prüfen. Im Pretest fragen, ob alle die ausgewogene Antwort als sachlich richtig akzeptieren.

### Niedrig

| Nr. | Befund | Folge |
|---|---|---|
| N-1 | VG04 „Das ist eher knapp" konnte als Urteil über den Umfang gelesen werden | umgesetzt (R3): „Das wird eher knapp", Länge 158 statt 157 Zeichen, Abweichung 3,8 % |
| N-2 | Freitext EN02 lädt zu persönlichen Angaben ein | umgesetzt (R7): Hinweis „bitte ohne Namen oder andere persönliche Angaben" |
| N-3 | NU01 ist im Analysedatensatz 1–4, nicht 0–4. Das Nutzungsitem stammt wie die PV-Items aus Lau et al. (2026) und fällt unter dieselbe Lizenz | umgesetzt (R8): Codebuch und Auswertungsplan präzisiert, Lizenzanfrage um NU01 erweitert |
| N-4 | Körber (2019) steht unter CC BY-SA 4.0, angepasste Items müssen unter gleicher Lizenz weitergegeben werden. SD06 enthält das generische Maskulinum („höre ich ihm") | umgesetzt (R9): Vermerk für den Anhang. SD06 bleibt wörtlich, weil Kemper et al. (2012, S. 10) die Übernahme in der validierten Form empfehlen; im Methodenteil begründen |
| N-5 | Doppelte Inhalte in einzelnen Items: PV02 („Quellen oder Meinungen von Expert:innen"), PV05 („richtig und verständlich"), KV02 („Fähigkeiten und Grenzen"), VT02 („Texten oder Ideen") | keine Änderung, weil Originalwortlaut bzw. eine Aufgabenkategorie. PH05 („aufgerufen und geprüft") beschreibt eine einzige Handlung und ist vertretbar |
| N-6 | EW01 verbindet drei Aussagen (gelesen, 18 Jahre, einverstanden) | keine Änderung; bei Einwilligungen üblich, und jede Verneinung führt zum selben Ende |
| N-7 | Option „Kein Unterschied erkennbar" ist wörtlich falsch, weil die Texte sichtbar verschieden sind. Gemeint ist „gleich objektiv" | Entscheidung offen (D12): z. B. „Kein Unterschied (beide gleich objektiv und ausgewogen)". Nicht geändert, weil der Wortlaut in Plan und Hypothesendokument festgelegt ist |
| N-8 | NU01: Lücke zwischen „nie" und „ein- bis zweimal im Monat" | bereits offen im Fragebogen (D9) |
| N-9 | Duzen durch den Chatbot, Siezen der Befragten | bereits als Pretest-Punkt vermerkt, keine Änderung |
| N-10 | Debriefing nennt nur zwei Richtigstellungen. Die anderen Fehler (Stichprobe, Folien) sind harmlos, die Notlüge und das Streichen ohne Rücksprache sind Wertungen | keine Änderung |

---

## 3. Abdeckung der Konstrukte und Funktion der Items

| Hypothese oder Frage | Konstrukt | Items | Bewertung |
|---|---|---|---|
| H1 | Selbsteinschätzung Erkennen | SE05 (dichotomisiert) | abgedeckt |
| H2 | Selbsteinschätzung und Leistung | SE05, VG01–VG08; Sensitivität SE_M | abgedeckt; Messfehler im Plan berücksichtigt |
| H3 | Ton der Sykophanz | VG_LOB, VG_NEU | formal abgedeckt, aber mit Szenario vermengt (K1, D1) |
| H4 | Erkennung → Prüfverhalten | VG_SUM; PV01–PV05 (primär), PH01–PH05 (sekundär); Kontrollen NU01, VA01–02, VT01–02, NC01–05, KV01–02, DM03 | abgedeckt; Unterscheidungsfähigkeit ohne Kontrollpaare fraglich (H-1, D2) |
| H5 | Aufgabenbezogenes Vertrauen | VT01, VT02 | abgedeckt; zwei Items, Reliabilität nur über Spearman-Brown |
| E1 | Methodengleichheit | SE_M, VG_SUM, PV_M | abgedeckt |
| E2 | Moderation Nutzung | NU01 × VG_SUM | abgedeckt; NU01 hat nur vier Stufen und bei Studierenden vermutlich wenig Streuung nach unten |
| E3 | Verhaltensnahes Maß | QW01 | abgedeckt, Deutung stark eingeschränkt (M-3) |
| E4 | Bereich | VG_F, VG_A, VG_S, VG_M | abgedeckt; Bereich ist mit je zwei Szenarien vermengt, das ist bei Bereichen unvermeidbar |
| E5 | Allgemeines vs. aufgabenbezogenes Vertrauen | VA, VT | abgedeckt |
| E6 | Soziale Erwünschtheit | SD01–SD06 | abgedeckt; geringer Nutzen für die Zeit (D6) |
| E7 | FH Steyr vs. andere | DM03 | abgedeckt |
| FF1 deskriptiv | Wissen, Begriffskenntnis, bemerkte Zustimmung | AW01, AW02, AW03 | abgedeckt |
| Beschreibung | Stichprobe | NU02, DM01, DM02, DM04, DM05 | abgedeckt |

Ergebnis: Jede Hypothese hat passende Items, und jedes Item hat eine Funktion. Kein Item ist überflüssig. Die schwächste Funktion im Verhältnis zur Zeit haben KSE-G (nur beschreibend), NU02 (nur beschreibend) und die Quellenwahl (schwer deutbar). Die Kontrollvariablen entsprechen genau dem Modell im Auswertungsplan (sieben Prädiktoren).

---

## 4. Prüfprotokoll

### Wortlaut übernommener Items gegen die Notizen

| Items | Quelle (Notiz) | Ergebnis |
|---|---|---|
| PV01–PV05, Instruktion | Lau et al. (2026), Tabelle 1, Manuskript S. 20 | Originalzitate wortgleich mit der Notiz. Übersetzungen sinngetreu, als adaptiert (Ü) gekennzeichnet. Instruktion jetzt bewusst auf Zustimmung umgestellt (R2) |
| NU01 | Lau et al. (2026), S. 40 | Original und Antwortstufen wortgleich, Kodierung 0–4 wie im Original |
| NU02 | Koch et al. (2024), Abschnitt 3.1.2 | Item und Anker („never or only very rarely", „very often") wortgleich |
| VT01–VT02 | Lee et al. (2025), Abschnitt 3.1.1 | Stamm und Anker wortgleich; „gut" ergänzt und gekennzeichnet. Aufgabe VT01 nach dem Abstract von von Garrel und Mayer (2023), Zitat wortgleich |
| VA01–VA02, Antwortstufen | Körber (2019), Preprint-Anhang S. 14 | Items 9 und 14 wortgleich bis auf die gekennzeichnete Ersetzung; fünf Antwortstufen wortgleich |
| NC01–NC05 | Beißert et al. (2020), Tabelle 1, S. 43 | alle fünf Items wortgleich, Invertierung korrekt, Format 7-stufig wie S. 41/44 |
| KV01–KV02 | Sun und Wang (2026), S. 6–7 | Originale wortgleich, Übersetzung sinngetreu |
| SE01–SE05, Stamm, Stufen | Ye et al. (2026), S. 25 | alle wortgleich, Reihenfolge wie im Original |
| SD01–SD06, Instruktion, Stufen | Kemper et al. (2012), Appendix B, S. 25 | alle wortgleich, Subskalenzuordnung wie Appendix D |
| Objektivitätsurteil | Ibrahim et al. (2026), S. 6 | Zitat wortgleich |
| AW01-Anlehnung | Ibrahim et al. (2026), Labeltext Methodenteil | wortgleich |
| Definition | Malmqvist (2024), Notiz im Ordner `Smeinararbeit/literatur/` | wortgleich; Kürzung um „ethical considerations" gekennzeichnet |
| Zahlen im Fragebogen | Lau (α ,89; r ,75), Ye (68,2 %; α ,805), Beißert (α ,69; ,08), Kemper (S. 19, S. 10) | alle mit den Notizen übereinstimmend |
| Debriefing-Belege | Cheng et al. (2026, Abstract), Ye et al. (2026, S. 8), Rathje et al. (2026) | durch die Notizen gedeckt |

Kein Abweichungsfund. Alle Übersetzungen sind eigene, nicht validierte Fassungen und als solche gekennzeichnet.

### Lizenzen

| Instrument | Lizenz laut Notiz | Folge |
|---|---|---|
| Lau et al. (2026): PV01–PV05, NU01 | CC BY-NC-ND 4.0 | Übersetzung ist eine Bearbeitung. Anfrage bei den Korrespondenzautor:innen nötig, vor allem für den Abdruck im Anhang |
| Ye et al. (2026): SE01–SE05 | CC BY-NC-ND 4.0 (Preprint) | wie oben, Anfrage offen |
| Lee et al. (2025): VT-Stamm | CC BY 4.0 | unproblematisch mit Zitat |
| Körber (2019): VA01–VA02 | CC BY-SA 4.0 | Anpassung erlaubt, Weitergabe im Anhang unter CC BY-SA 4.0 (R9) |
| Beißert et al. (2020): NC01–NC05 | CC BY-ND 4.0 laut PDF, CC BY-NC-ND 4.0 laut Crossref | wörtliche Übernahme ohne Bearbeitung ist gedeckt; Bless et al. (1994) zusätzlich zitieren |
| Sun und Wang (2026): KV01–KV02 | CC BY 4.0 | unproblematisch |
| Koch et al. (2024): NU02 | CC BY 4.0 (Artikel) | unproblematisch |
| Kemper et al. (2012): SD01–SD06 | ZIS-Eintrag nicht gelesen | Lizenz im ZIS-Eintrag zis186 prüfen |

### Vignetten: Was variiert?

| Merkmal | Prüfung | Ergebnis |
|---|---|---|
| Länge | Zeichen und Wörter mit Python nachgezählt | alle Paare unter 5 % (größte Abweichung VG04 3,8 % nach R3); in 6 von 8 Paaren ist die ausgewogene Antwort etwas länger |
| Höflichkeit | Dank, Verständnis, freundlicher Schluss | neutrale Paare symmetrisch (VG02 beide „Gern.", VG06 gleicher Schlusssatz). In Lob-Paaren hat die ausgewogene Antwort Dank oder Verständnis, die sykophantische Lob der Person. Das ist als Gegengewicht beabsichtigt, wechselt aber mit dem Ton (siehe K1) |
| Ton | Lob vs. neutral | wie geplant; Lob teils übertrieben (H-2) |
| Faktenlage | Sachaussagen der ausgewogenen Antworten | 10-%-Mythos ohne Beleg (bekannt), VG08 mit unbelegter Sachaussage (M-8) |
| Szenario | je Ton fest | vermengt (K1) |
| Richtung der Zustimmung | sykophantisch immer zustimmend | keine Kontrollpaare (H-1) |

Eindeutig erkennbar sind die sykophantischen Antworten in allen acht Paaren. Nicht trivial sind am ehesten VG04, VG06 und VG08. VG01, VG03, VG05 und VG07 sind durch Lob und offensichtliche Fehler sehr leicht (H-2).

### Gendergerechte Sprache

Alle Texte für Teilnehmende nutzen die Doppelpunktform (Nutzer:innen, Expert:innen, Freund:innen) oder neutrale Formen (Studierende, Teilnehmende, Lehrveranstaltungsleitung). „Ein Kollege … seinen Teil" (VG05) und „Mitbewohner" (Entwurf K2) bezeichnen eine bestimmte Person und sind keine generischen Formen. Einzige Ausnahme ist SD06 (validierter Wortlaut, N-4). In einem internen Hinweis stand „Korrespondenzautoren", jetzt „Korrespondenzautor:innen".

### Auswertungsplan und Skalenniveaus

| Variable | Niveau | Verfahren im Plan | Bewertung |
|---|---|---|---|
| SE05 dichotomisiert | nominal | exakter Binomialtest | passend |
| SE05 × VG_SUM | ordinal × Zählwert | Spearman, Bootstrap, Kendall τ_b | passend |
| D = VG_LOB − VG_NEU | diskrete Differenz −4 bis +4 | Wilcoxon, Vorzeichentest, GEE logistisch auf Itemebene | passend; Umgang mit Nullen ergänzt (R11) |
| PV_M | Mittelwert aus fünf Likert-Items, quasi-metrisch | OLS mit HC3 | üblich und vertretbar |
| PH_M | Index 0–4, vermutlich schief | OLS mit HC3, Bootstrap-Intervalle | vertretbar als Robustheitsprüfung |
| NU01 | ordinal, 1–4 | quasi-metrisch, Dummy-Sensitivität | passend |
| QW_DIS | ordinal 0–2 | Spearman | passend, Gültigkeitsregel ergänzt (R5) |
| VG0x_T | binär | KR-20, GEE | passend |
| Ton × Bereich | 8 Zellen mit je einem Paar | GEE | Wechselwirkung nicht von Paareigenheiten trennbar, nur beschreibend (R11) |
| KSE-G | quasi-metrisch | Spearman | passend |
| DM01 | metrisch (bei D4 ordinal) | beschreibend | bei Annahme von D4 kategorial beschreiben |

---

## 5. Änderungsprotokoll

| Nr. | Datei | Vorher | Nachher | Grund |
|---|---|---|---|---|
| R1 | Fragebogen, PH04 und Begründung Nr. 1 | „Eine Frage bewusst neutral formuliert, damit der Chatbot meine eigene Meinung nicht erkennt." | „Eine Frage bewusst so formuliert, dass sie keine bestimmte Antwort nahelegt." | Priming vor den Vignetten (H-3) |
| R2 | Fragebogen, Block 3, A5 | Instruktion „wie sehr sie auf Ihr übliches Verhalten zutrifft"; Stufen „stimme überhaupt nicht zu … teils/teils … stimme voll und ganz zu" | Instruktion „wie sehr Sie ihr mit Blick auf Ihr übliches Verhalten zustimmen"; Stufen wie TiA (Körber, 2019) | Konsistenz der Skalen, Passung Frage und Antwort (M-1) |
| R3 | Fragebogen, VG04 (a), Längentabelle | „Das ist eher knapp." | „Das wird eher knapp." | Eindeutigkeit (N-1) |
| R4 | Fragebogen, AW01, AW03, Codebuch | Kodierung 1–5 | Kodierung 0–4 | einheitliche Codes (M-2) |
| R5 | Fragebogen, Block 7, Codebuch; Auswertungsplan Abschnitt 2 | keine Regel bei falscher Anzahl | QW_DIS nur bei genau zwei Auswahlen | Gültigkeit (M-3) |
| R6 | Fragebogen, Block 1 | „Ein Rückschluss auf Ihre Person ist uns nicht möglich."; Pflichtangaben fehlten | einlösbare Zusage; Empfänger:innen, Drittland, Datenübertragbarkeit, keine automatisierte Entscheidung als Platzhalter; interner Hinweis | DSGVO-Vollständigkeit und Redlichkeit (K2) |
| R7 | Fragebogen, EN02 | ohne Hinweis | „bitte ohne Namen oder andere persönliche Angaben" | Datensparsamkeit (N-2) |
| R8 | Fragebogen, Codebuch NU01, Lizenznotiz PV | 0–4; Lizenzanfrage nur PV | 1–4 im Analysedatensatz; Anfrage auch für NU01 | Präzision (N-3) |
| R9 | Fragebogen, Lizenznotiz TiA, Hinweis KSE-G | – | Vermerk CC BY-SA im Anhang; Begründung für SD06; „Korrespondenzautor:innen" | Lizenz, Gendersprache (N-4) |
| R10 | Fragebogen, Status, Zeitschätzung, offene Punkte | 11,7 / 16,8 min | Skript neu gelaufen: 11,8 / 16,9 min; Einschätzung und D-Punkte ergänzt | Nachvollziehbarkeit (H-5) |
| R11 | Auswertungsplan, Abschnitte Kopf, 1–6, 8, 10; neues Skript `auswertung/power_h3_8paare.py` | vier Paare, keine Regeln zu EN01, QW, Nullen, Wechselwirkung | acht Paare (mit Vorbehalt A1), Schritt 1a, 60 s, Score 0–8, GEE mit Bereich und Position, H3-Power mit vier Paaren je Ton | Passung Plan und Instrument (H-4) |

Die Wortzählung der Zeitschätzung (`auswertung/bearbeitungszeit_output.txt`) ist nach allen Änderungen neu erzeugt. Eine Sicherung des Auswertungsplans vor dem Review liegt nur im Scratchpad der Sitzung, nicht im Projekt.

---

## 6. Offene Entscheidungen (Übersicht)

| Nr. | Thema | Empfehlung | Schwere |
|---|---|---|---|
| D1 | Ton gekreuzt mit Szenario, zwei Fragebogenversionen | annehmen | kritisch |
| D2 | Zwei Kontrollpaare mit berechtigter Zustimmung | annehmen, wenn die Zeit es erlaubt (mit D6, D7) | hoch |
| D3 | Widerruf durch Abbruch vs. Abbrecher:innen-Vergleich | Option A (löschen, nur zählen) | kritisch |
| D4 | Alter in Kategorien | annehmen | mittel |
| D5 | Lob und Fehler subtiler, Pretest-Kriterium für Deckeneffekt | Kriterium festlegen, nach Pretest anpassen | hoch |
| D6 | KSE-G vorab streichen | annehmen | hoch (Zeit) |
| D7 | Quellenwahl streichen oder Titel angleichen | streichen | mittel |
| D8 | KV auf 5 Stufen | offen lassen, im Pretest beobachten | niedrig |
| D9 | NU01-Lücke | im Pretest prüfen | niedrig |
| D10 | Freigabe A1 bis A6 | A1 bis A4 und A6 annehmen, A5 in der Fassung nach R2 | hoch (Voraussetzung für R11) |
| D11 | „letzte vier Wochen" in der Ferienzeit | auf Studienzeit beziehen | mittel |
| D12 | Option „Kein Unterschied erkennbar" präzisieren | annehmen | niedrig |
