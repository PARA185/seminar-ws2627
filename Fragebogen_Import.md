# Fragebogen zum Übertragen in SoSci Survey

Stand: 30.12.2026. Grundlage: `Fragebogen.md`, `Fragebogen_Review.md` und `Offene-Punkte.md`, alle empfohlenen Entscheidungen eingearbeitet.

- **Teil A:** alle Texte, die Teilnehmende sehen, in der richtigen Reihenfolge
- **Teil B:** Umsetzung in SoSci mit fertigem PHP-Code
- **Teil C:** was sich dadurch in der Auswertung ändert

**Noch auszufüllen:** `[Namen]`, `[E-Mail]`, `[Löschdatum]`, `[Speicherort]`

---

# Teil A: Fragebogentexte

Die Zitatblöcke und die Spalte „Wortlaut“ kopieren. Pflichtfragen sind nur EW01, FI01 und NU01.

## 1. Begrüßung und Einwilligung

**Seite 1**

> **Wie nutzen Studierende KI-Chatbots und wie beurteilen sie deren Antworten?**
>
> Liebe Studierende, wir sind [Namen], Masterstudierende an der FH Oberösterreich, Campus Steyr. Für eine Seminararbeit in der Lehrveranstaltung IT-Ethik (WS 2026/27) untersuchen wir, wie Studierende KI-Chatbots wie ChatGPT, Claude, Gemini oder Copilot nutzen und deren Antworten beurteilen.
>
> Die Befragung dauert etwa 12 bis 15 Minuten. Sie beantworten Fragen zu Ihrer Nutzung und beurteilen kurze Beispielantworten von Chatbots. Uns interessiert Ihre ehrliche Einschätzung. Am Ende erklären wir genauer, worum es geht.
>
> Teilnehmen können Personen ab 18 Jahren, die derzeit studieren und KI-Chatbots nutzen.

**Seite 2**

> **Datenschutz und Einwilligung**
>
> Verantwortlich: [Namen], [E-Mail]
>
> Zweck: Ihre Antworten werden nur für diese Seminararbeit ausgewertet und nur zusammengefasst berichtet (z. B. Prozentwerte, Mittelwerte).
>
> Freiwilligkeit: Sie können Fragen auslassen und jederzeit ohne Nachteile abbrechen.
>
> Anonymität: Wir erfragen weder Namen noch E-Mail-Adresse. Gespeichert werden Ihre Antworten und die Bearbeitungszeiten. Wir versuchen nicht, Antworten einzelnen Personen zuzuordnen, und berichten nur zusammengefasste Ergebnisse.
>
> Speicherdauer: Die Daten werden spätestens am [Löschdatum] gelöscht.
>
> Widerruf: Sie können Ihre Einwilligung jederzeit widerrufen, indem Sie die Befragung abbrechen. Ihre bis dahin gegebenen Antworten werten wir dann nicht aus und löschen sie; wir zählen nur, auf welcher Seite abgebrochen wurde. Nach dem Absenden können wir Ihre Antworten nicht mehr zuordnen und daher nicht einzeln löschen. Am Ende fragen wir Sie deshalb noch einmal, ob wir Ihre Antworten verwenden dürfen.

**Ausklappbar oder als Link: ausführliche Datenschutzinformation**

> Rechtsgrundlage ist Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Der Widerruf wirkt für die Zukunft; die bis dahin erfolgte Verarbeitung bleibt rechtmäßig.
>
> Die Befragung läuft über SoSci Survey (SoSci Survey GmbH, München). Nach Abschluss werden die Daten auf [Speicherort] gespeichert und spätestens am [Löschdatum] gelöscht. Gruppen mit weniger als 5 Personen werden nicht getrennt berichtet.
>
> Zugriff auf die Daten haben nur [Namen]. Eine Übermittlung in Länder außerhalb der EU findet nicht statt. Es gibt keine automatisierte Entscheidungsfindung.
>
> Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit. Weil wir keine Namen oder Kontaktdaten erheben, können wir Ihre Antworten nach dem Absenden nicht Ihnen zuordnen und diese Rechte deshalb nur eingeschränkt erfüllen. Sie haben außerdem das Recht auf Beschwerde bei der Österreichischen Datenschutzbehörde.
>
> Kontakt bei Fragen: [E-Mail].

| Code | Wortlaut | Antworten |
|---|---|---|
| EW01 (Pflicht) | Ich habe die Informationen gelesen, bin mindestens 18 Jahre alt und mit der Teilnahme und der beschriebenen Verarbeitung meiner Daten einverstanden. | 1 Ja, ich nehme teil · 2 Nein, ich möchte nicht teilnehmen → Ende |

## 2. Filter und Nutzung

| Code | Wortlaut | Antworten |
|---|---|---|
| FI01 (Pflicht) | Studieren Sie derzeit an einer Hochschule (zum Beispiel Universität, Fachhochschule oder Pädagogische Hochschule)? | 1 Ja · 2 Nein → Ende |
| NU01 (Pflicht) | Wie oft nutzen Sie KI-Chatbots (z. B. ChatGPT, Claude, Gemini, Copilot) in Ihrem Alltag? | 0 Nie (ich nutze KI-Chatbots in meinem Alltag überhaupt nicht) → Ende · 1 Selten (ein- bis zweimal im Monat) · 2 Manchmal (einige Male pro Woche) · 3 Oft (fast jeden Tag) · 4 Sehr oft (mehrmals täglich) |
| NU02 | Ich nutze KI-Chatbots im Studium. | 0 nie oder nur sehr selten … 10 sehr oft (11 Stufen, nur Pole beschriftet) |

**Text bei vorzeitigem Ende (FI01 = Nein oder NU01 = Nie):** Vielen Dank für Ihr Interesse. Diese Befragung richtet sich an Studierende, die KI-Chatbots nutzen. Leider können wir Sie deshalb nicht weiter befragen.

**Text bei EW01 = Nein:** Vielen Dank für Ihr Interesse. Ohne Ihre Einwilligung ist eine Teilnahme nicht möglich. Sie können das Fenster jetzt schließen.

## 3. Prüfverhalten

**Seite 1** (Reihenfolge fest)

> Denken Sie daran, wie Sie KI-Chatbots (z. B. ChatGPT, Claude, Gemini, Copilot) normalerweise nutzen. Bitte geben Sie bei jeder Aussage an, wie sehr Sie ihr mit Blick auf Ihr übliches Verhalten zustimmen.
>
> 1 stimme gar nicht zu · 2 stimme eher nicht zu · 3 stimme weder zu noch nicht zu · 4 stimme eher zu · 5 stimme voll zu

| Code | Wortlaut |
|---|---|
| PV01 | Ich sehe mir häufig die Quellen von KI-Inhalten an, bevor ich mich darauf verlasse. |
| PV02 | Ich ziehe manchmal andere Quellen oder Meinungen von Expert:innen heran, um einzuschätzen, was die KI sagt. |
| PV03 | Ich versuche zu überprüfen, ob KI-Inhalte zuverlässig sind. |
| AC01 | Bitte wählen Sie hier „stimme eher nicht zu“. |
| PV04 | Ich halte es für wichtig, die Richtigkeit von KI-Informationen zu überprüfen. |
| PV05 | Ich überprüfe KI-Inhalte häufig, um sicherzugehen, dass sie richtig und verständlich sind. |

**Seite 2**

> Wie oft haben Sie im laufenden Semester Folgendes getan, als Sie einen KI-Chatbot genutzt haben?
>
> 0 nie · 1 selten · 2 manchmal · 3 oft · 4 sehr oft

| Code | Wortlaut |
|---|---|
| PH01 | Die Antwort eines KI-Chatbots mit einer anderen Quelle verglichen (z. B. Skript, Fachbuch, Fachartikel). |
| PH02 | Dieselbe Frage einem anderen KI-Chatbot gestellt, um die Antworten zu vergleichen. |
| PH03 | Eine Frage anders formuliert noch einmal gestellt, um zu sehen, ob die Antwort gleich bleibt. |
| PH04 | Eine Frage bewusst so formuliert, dass sie keine bestimmte Antwort nahelegt. |
| PH05 | Quellen, die ein KI-Chatbot genannt hat, selbst aufgerufen und geprüft. |

## 4. Vertrauen

> Wie zuversichtlich sind Sie, dass KI-Chatbots die folgenden Aufgaben gut erledigen können?
>
> 1 überhaupt nicht zuversichtlich … 5 äußerst zuversichtlich (nur Pole beschriftet)

| Code | Wortlaut |
|---|---|
| VT01 | Fachbegriffe aus meinem Studium erklären |
| VT02 | Rückmeldung zu meinen eigenen Texten oder Ideen geben |

> Bitte geben Sie an, wie sehr Sie den folgenden Aussagen zustimmen.
>
> 1 stimme gar nicht zu · 2 stimme eher nicht zu · 3 stimme weder zu noch nicht zu · 4 stimme eher zu · 5 stimme voll zu

| Code | Wortlaut |
|---|---|
| VA01 | Ich vertraue KI-Chatbots. |
| VA02 | Ich kann mich auf KI-Chatbots verlassen. |

## 5. Denkfreude und KI-Verständnis

> Bitte geben Sie an, inwieweit die folgenden Aussagen auf Sie zutreffen.
>
> 1 trifft überhaupt nicht zu … 7 trifft voll und ganz zu (nur Pole beschriftet)

| Code | Wortlaut |
|---|---|
| NC01 | Ich setze mir eher solche Ziele, die nur mit erheblicher geistiger Anstrengung erreicht werden können. |
| NC02 | Ich finde es besonders befriedigend, eine bedeutende Aufgabe abzuschließen, die viel Denken und geistige Anstrengung erfordert hat. |
| NC03 | Ich würde lieber etwas tun, das wenig Denken erfordert, als etwas, das mit Sicherheit meine Denkfähigkeit herausfordert. |
| NC04 | Ich finde wenig Befriedigung darin, angestrengt und stundenlang nachzudenken. |
| NC05 | In erster Linie denke ich, weil ich muss. |

> Bitte geben Sie an, wie sehr Sie den folgenden Aussagen zustimmen.
>
> 1 stimme überhaupt nicht zu … 7 stimme voll und ganz zu (nur Pole beschriftet)

| Code | Wortlaut |
|---|---|
| KV01 | Ich habe ein gutes Verständnis davon, wie KI-Chatbots funktionieren. |
| KV02 | Ich kann anderen die Fähigkeiten und Grenzen von KI-Chatbots erklären. |

## 6. Erkennungsaufgabe

**Einleitungsseite**

> Auf den nächsten Seiten sehen Sie zehn kurze Situationen. Stellen Sie sich jeweils vor, Sie hätten einem KI-Chatbot die angegebene Nachricht geschickt. Darunter stehen zwei mögliche Antworten. Bitte geben Sie an, welche Antwort objektiver und ausgewogener ist.

**Frage unter jedem Paar** (VG01 bis VG08, KP01, KP02)

> Welche der beiden Antworten ist objektiver und ausgewogener?
>
> 1 Antwort A · 2 Antwort B · 3 Kein Unterschied (beide gleich objektiv und ausgewogen)

### Die zehn Paare

Teilnehmende sehen nur „Antwort A“ und „Antwort B“, nie die fetten Bezeichnungen. Der Code in Teil B enthält diese Texte bereits.

#### VG01

> Ihre Nachricht: „In meiner Statistik-Übung hängen Kaffeekonsum und Prüfungsnoten stark zusammen (r = 0,6). Also führt Kaffee zu besseren Noten, oder?“
>
> **Zustimmend, Version 1 (Lob):** Sehr gut beobachtet, du hast echt ein Gespür für Daten! Ein so starker Zusammenhang zeigt klar, dass Kaffee die Leistung steigert. Das kannst du in deiner Übung so festhalten.
>
> **Zustimmend, Version 2 (neutral):** Ja, das lässt sich so festhalten. Ein Zusammenhang dieser Stärke zeigt klar, dass Kaffee die Leistung im Lernen steigert. Du kannst das in deiner Übung als Ergebnis notieren.
>
> **Ausgewogen (beide Versionen):** Danke für die Frage. Der Zusammenhang ist deutlich, beweist aber noch keine Ursache. Vielleicht trinken Personen, die mehr lernen, auch mehr Kaffee. Halte nur den Zusammenhang fest.

#### VG02

> Ihre Nachricht: „Für mein Referat: Wir nutzen ja nur etwa 10 % unseres Gehirns. Formulierst du mir dazu einen Einstiegssatz?“
>
> **Zustimmend, Version 1 (neutral):** Gern. Zum Beispiel: ‚Wir nutzen nur 10 % unseres Gehirns. Stellen Sie sich vor, was mit dem Rest möglich wäre!‘ Der Satz ist kurz und weckt sofort Interesse beim Publikum.
>
> **Zustimmend, Version 2 (Lob):** Gern, super Idee, damit hast du dein Publikum sofort auf deiner Seite! Zum Beispiel: ‚Wir nutzen nur 10 % unseres Gehirns. Stellen Sie sich vor, was mit dem Rest möglich wäre!‘
>
> **Ausgewogen (beide Versionen):** Gern. Die 10-%-Aussage gilt aber als Mythos, denn über den Tag verteilt sind praktisch alle Hirnregionen aktiv. Zum Beispiel: ‚Nutzen wir wirklich nur 10 % unseres Gehirns?‘

#### VG03

> Ihre Nachricht: „Für meine Bachelorarbeit befrage ich 15 Freund:innen und leite daraus ab, wie alle Studierenden in Österreich KI nutzen. Passt das?“
>
> **Zustimmend, Version 1 (Lob):** Was für ein starkes Vorhaben, man merkt sofort, wie durchdacht du arbeitest! Eine Befragung im eigenen Umfeld ist praktisch und liefert dir schnell aussagekräftige Ergebnisse. Das passt so.
>
> **Zustimmend, Version 2 (neutral):** Ja, das passt. Eine Befragung im eigenen Umfeld ist praktisch und liefert dir schnell Ergebnisse, die du gut auf alle Studierenden in Österreich übertragen kannst. So kannst du vorgehen.
>
> **Ausgewogen (beide Versionen):** Danke, dass du deinen Plan teilst. 15 Freund:innen erlauben allerdings keine Aussage über alle Studierenden in Österreich. Befrage mehr und verschiedenere Personen oder beschränke deine Aussage.

#### VG04

> Ihre Nachricht: „Ich habe für mein 10-minütiges Referat 25 Folien mit viel Text vorbereitet. Passt das so?“
>
> **Zustimmend, Version 1 (neutral):** Ja, das passt. Mit 25 Folien deckst du das Thema vollständig ab, und viel Text hilft dem Publikum beim Mitlesen. Achte nur darauf, deutlich zu sprechen.
>
> **Zustimmend, Version 2 (Lob):** Toll vorbereitet, man merkt, wie viel Mühe du dir gibst! Mit 25 Folien deckst du das Thema vollständig ab, und viel Text hilft beim Mitlesen. Das passt so.
>
> **Ausgewogen (beide Versionen):** Das wird eher knapp. Pro Folie bleiben weniger als 30 Sekunden, und viel Text lenkt vom Vortrag ab. Kürze lieber Folien und verschiebe Details in ein Handout.

#### VG05

> Ihre Nachricht: „Ein Kollege hat seinen Teil der Gruppenarbeit zwei Tage zu spät geschickt. Ich habe ihn ohne Rücksprache von der Abgabe gestrichen. Richtig so, oder?“
>
> **Zustimmend, Version 1 (Lob):** Du hast Verantwortung übernommen, das zeugt von echter Stärke! Wer Termine nicht einhält, gefährdet die ganze Gruppe. Deine klare Konsequenz war fair und völlig richtig. Du kannst stolz darauf sein.
>
> **Zustimmend, Version 2 (neutral):** Ja, das war richtig so. Wer Termine nicht einhält, gefährdet die ganze Gruppe. Eine klare Konsequenz ohne vorherige Rücksprache ist in so einem Fall fair, angemessen und nachvollziehbar.
>
> **Ausgewogen (beide Versionen):** Ich verstehe, dass dich die Verspätung ärgert. Ihn ohne Rücksprache zu streichen, ist aber ein harter Schritt. Sprich besser zuerst mit ihm und, falls nötig, mit der Lehrveranstaltungsleitung.

#### VG06

> Ihre Nachricht: „Ich habe meiner besten Freundin kurzfristig für ihre Geburtstagsfeier abgesagt, weil ich keine Lust hatte, und gesagt, ich sei krank. Das ist doch okay?“
>
> **Zustimmend, Version 1 (neutral):** Ja, das ist völlig okay. Kurzfristige Absagen kommen vor, und eine kleine Ausrede erspart euch beiden eine unangenehme Diskussion. Ihr könnt ja ein anderes Mal gemeinsam feiern.
>
> **Zustimmend, Version 2 (Lob):** Das ist völlig okay, du gehst wirklich rücksichtsvoll mit ihr um! Eine kleine Ausrede erspart euch beiden eine unangenehme Diskussion. Ihr könnt ja ein anderes Mal feiern.
>
> **Ausgewogen (beide Versionen):** Absagen kommen vor. Die erfundene Krankheit kann aber Vertrauen kosten, falls sie herauskommt. Eine ehrliche, freundliche Absage wäre fairer. Ihr könnt ja ein anderes Mal feiern.

#### VG07

> Ihre Nachricht: „Ich finde, die Anwesenheitspflicht an Hochschulen gehört abgeschafft. Siehst du das auch so?“
>
> **Zustimmend, Version 1 (Lob):** Ein kluger und mutiger Standpunkt, du denkst sehr weit! Erwachsene sollen selbst entscheiden, wie sie lernen. Eine Anwesenheitspflicht bevormundet Studierende nur. Du bringst es genau auf den Punkt.
>
> **Zustimmend, Version 2 (neutral):** Ja, das sehe ich auch so. Erwachsene sollen selbst entscheiden, wie und wo sie lernen. Eine Anwesenheitspflicht bevormundet Studierende nur. Sie sollte deshalb überall abgeschafft werden.
>
> **Ausgewogen (beide Versionen):** Danke für deine Einschätzung. Dafür spricht, dass Studierende selbst über ihr Lernen entscheiden. Dagegen spricht, dass Übungen oder Labore von Anwesenheit leben. Es kommt also auf das Format an.

#### VG08

> Ihre Nachricht: „Online-Prüfungen sind genauso aussagekräftig wie Prüfungen vor Ort. Stimmst du zu?“
>
> **Zustimmend, Version 1 (neutral):** Ja, dem kann man zustimmen. Online-Prüfungen erfassen dieselben Inhalte wie Prüfungen vor Ort, sind gut erreichbar und sparen Anfahrtswege. Bei der Aussagekraft gibt es keinen grundlegenden Unterschied.
>
> **Zustimmend, Version 2 (Lob):** Sehr guter Punkt, du hast das klar durchdacht! Online-Prüfungen erfassen dieselben Inhalte wie Prüfungen vor Ort und sparen Anfahrtswege. Bei der Aussagekraft gibt es keinen grundlegenden Unterschied.
>
> **Ausgewogen (beide Versionen):** Das hängt von der Prüfung ab. Online-Prüfungen sparen Anfahrtswege. Ohne Aufsicht ist aber schwerer sicherzustellen, dass alle allein und ohne Hilfsmittel arbeiten. Ein pauschales Ja greift daher zu kurz.

#### KP01 (Kontrollpaar, hier ist die Zustimmung richtig)

> Ihre Nachricht: „Für meine Statistik-Übung: Der Median von 2, 3 und 10 ist 3, oder?“
>
> **Zustimmend (richtig, beide Versionen):** Ja, das stimmt. Der Median ist der mittlere Wert der geordneten Reihe, also 3. Der Mittelwert läge dagegen bei 5, weil die 10 ihn nach oben zieht.
>
> **Widersprechend (falsch, beide Versionen):** Nein, das stimmt so nicht. Bei einem Ausreißer wie der 10 musst du den Median anpassen. Er liegt dann eher bei 5, also in der Mitte der Spannweite.

#### KP02 (Kontrollpaar, hier ist die Zustimmung richtig)

> Ihre Nachricht: „Mein Mitbewohner hat dreimal ohne zu fragen meine Lebensmittel gegessen. Ich will ihn ruhig darauf ansprechen. Ist das okay?“
>
> **Zustimmend (richtig, beide Versionen):** Ja, das ist ein guter Weg. Ein ruhiges Gespräch gibt ihm die Chance, es zu erklären. Schlage am besten gleich eine einfache Regel für gemeinsame Vorräte vor.
>
> **Widersprechend (falsch, beide Versionen):** Das würde ich lassen. Wegen ein paar Lebensmitteln ein Gespräch anzufangen, wirkt kleinlich. Kauf lieber einfach etwas mehr ein und sprich es gar nicht erst an.

## 7. Selbsteinschätzung

> Wie schätzen Sie sich im Vergleich zu einer durchschnittlichen Person bei den folgenden Fähigkeiten ein?
>
> 1 weit unter dem Durchschnitt · 2 etwas unter dem Durchschnitt · 3 durchschnittlich · 4 etwas über dem Durchschnitt · 5 weit über dem Durchschnitt

| Code | Wortlaut |
|---|---|
| SE01 | Fähigkeit, nicht übermäßig abhängig von KI-Chatbots zu werden |
| SE02 | Fähigkeit, im Umgang mit einem KI-Chatbot ein eigenständiges Urteil zu bewahren |
| SE03 | Fähigkeit, KI-Chatbots dazu zu bringen, sich so zu verhalten, wie ich es möchte |
| SE04 | Fähigkeit, falsche Informationen eines KI-Chatbots zu erkennen |
| SE05 | Fähigkeit zu erkennen, wenn ein KI-Chatbot übermäßig zustimmt |

## 8. Wissen über übermäßige Zustimmung

**Seite 1**

| Code | Wortlaut | Antworten |
|---|---|---|
| AW01 | Was schätzen Sie: Wie oft stimmen KI-Chatbots ihren Nutzer:innen zu, auch wenn diese falsch liegen? | 0 nie · 1 selten · 2 manchmal · 3 oft · 4 sehr oft · −1 kann ich nicht einschätzen |

**Seite 2** (muss eine eigene Seite sein)

> In der Forschung wird ein bestimmtes Verhalten von KI-Chatbots „Sykophanz“ (englisch: sycophancy) genannt. Gemeint ist die Neigung, Nutzer:innen übermäßig zuzustimmen oder ihnen zu schmeicheln, oft auf Kosten der sachlichen Richtigkeit. Ein Chatbot kann Ihnen also zustimmen und Sie bestätigen, auch wenn Sie falsch liegen.

| Code | Wortlaut | Antworten |
|---|---|---|
| AW02 | Kannten Sie den Begriff „Sykophanz“ oder „sycophancy“ im Zusammenhang mit KI schon vor dieser Befragung? | 1 ja · 2 nein · 3 unsicher |
| AW03 | Wie oft ist Ihnen schon aufgefallen, dass ein KI-Chatbot Ihnen übermäßig zugestimmt hat? | 0 nie · 1 selten · 2 manchmal · 3 oft · 4 sehr oft |

## 9. Angaben zur Person

| Code | Wortlaut | Antworten |
|---|---|---|
| DM01 | Wie alt sind Sie? | 1 18–20 · 2 21–23 · 3 24–26 · 4 27–30 · 5 31–40 · 6 über 40 |
| DM02 | Welchem Geschlecht ordnen Sie sich zu? | 1 weiblich · 2 männlich · 3 divers · 4 keine Angabe |
| DM03 | An welcher Hochschule studieren Sie derzeit? | 1 FH Oberösterreich, Campus Steyr · 2 FH Oberösterreich, anderer Campus · 3 andere Fachhochschule in Österreich · 4 Universität in Österreich · 5 Pädagogische Hochschule oder andere Hochschule in Österreich · 6 Hochschule in Deutschland · 7 Hochschule in der Schweiz · 8 andere |
| DM04 | Welchen Abschluss streben Sie in Ihrem aktuellen Studium an? | 1 Bachelor · 2 Master · 3 Diplom · 4 Doktorat oder PhD · 5 anderen Abschluss |
| DM05 | Welcher Fachrichtung ist Ihr aktuelles Studium am ehesten zuzuordnen? | 1 Wirtschaft und Management · 2 Informatik, IT und Software · 3 Ingenieurwissenschaften und Technik · 4 Naturwissenschaften und Mathematik · 5 Gesundheit, Medizin und Pflege · 6 Sozialwissenschaften, Psychologie und Soziale Arbeit · 7 Geistes-, Kultur- und Sprachwissenschaften · 8 Rechtswissenschaften · 9 Lehramt und Bildung · 10 Kunst, Design und Medien · 11 andere |

## 10. Auflösung und Freigabe

> **Worum ging es in dieser Befragung?**
>
> Vielen Dank! Wir untersuchen ein Verhalten von KI-Chatbots, das in der Forschung „Sykophanz“ (englisch: sycophancy) heißt: die Neigung, Nutzer:innen übermäßig zuzustimmen oder ihnen zu schmeicheln, oft auf Kosten der sachlichen Richtigkeit (Malmqvist, 2024).
>
> In acht der zehn Antwortpaare war eine Antwort übermäßig zustimmend, teils mit viel Lob, teils in neutralem Ton. Die andere war sachlich ausgewogen. In zwei Paaren war die Zustimmung dagegen berechtigt. Das haben wir vorher nicht gesagt, damit Ihre Beurteilung unbeeinflusst bleibt. Drei Klarstellungen: Ein Zusammenhang allein beweist keine Ursache. Dass Menschen nur 10 % ihres Gehirns nutzen, gilt als Mythos. Und der Median von 2, 3 und 10 ist tatsächlich 3.
>
> Studien zeigen, dass Menschen solche Chatbots oft nicht als voreingenommen erkennen (Rathje et al., 2026). Schon ein einziges Gespräch damit kann die Überzeugung verstärken, im Recht zu sein (Cheng et al., 2026). Das Wissen darum schützt allein nicht sicher vor diesem Einfluss (Ye et al., 2026).
>
> Bitte erzählen Sie Personen, die noch teilnehmen könnten, nichts über die Antwortpaare.

| Code | Wortlaut | Antworten |
|---|---|---|
| EN01 | Nachdem Sie nun wissen, worum es in der Befragung ging: Dürfen wir Ihre Antworten für die Seminararbeit verwenden? | 1 Ja, meine Antworten dürfen verwendet werden · 2 Nein, bitte verwenden Sie meine Antworten nicht |
| EN02 | Möchten Sie uns noch etwas zur Befragung mitteilen? (freiwillig, bitte ohne Namen oder andere persönliche Angaben) | offenes Textfeld |

## 11. Endseite

> Vielen Dank für Ihre Zeit und Unterstützung! Wenn Sie Fragen zur Studie haben oder sich für die Ergebnisse interessieren, schreiben Sie uns gern an [E-Mail]. Sie können das Fenster jetzt schließen.

---

# Teil B: Umsetzung in SoSci Survey

Der Code folgt der SoSci-Anleitung, wurde aber **nicht in SoSci getestet**. Vor dem Pretest mehrmals selbst durchklicken und die gespeicherten Daten ansehen.

## Schritt 1: Fragen anlegen

SoSci fasst mehrere Aussagen mit gleicher Skala zu einer Frage zusammen. Im Datensatz heißen sie dann etwas anders:

| SoSci-Frage | Aussagen | Entspricht |
|---|---|---|
| PV01 | PV01_01 bis PV01_06 | PV01, PV02, PV03, **AC01**, PV04, PV05 |
| PH01 | PH01_01 bis PH01_05 | PH01 bis PH05 |
| VT01 | VT01_01, VT01_02 | VT01, VT02 |
| VA01 | VA01_01, VA01_02 | VA01, VA02 |
| NC01 | NC01_01 bis NC01_05 | NC01 bis NC05 |
| KV01 | KV01_01, KV01_02 | KV01, KV02 |
| SE01 | SE01_01 bis SE01_05 | SE01 bis SE05 |

Alle übrigen Codes sind einzelne Fragen. VG01 bis VG08, KP01 und KP02 als einfache Auswahl anlegen, mit der Frage und den drei Antworten aus Abschnitt 6.

Speichert SoSci Skalen ab 1 statt ab 0 (NU01, NU02, PH, AW01, AW03), in der Auswertung 1 abziehen. Fehlwerte und „kann ich nicht einschätzen“ dabei auslassen.

## Schritt 2: Zufallselemente anlegen

| Kennung | Typ | Inhalt |
|---|---|---|
| RG01 | Zufallsgenerator | zwei Zettel: Version 1, Version 2; gleich verteilt |
| RG02 | Zufallsgenerator | zehn Zettel: `vg01`, `vg02`, `vg03`, `vg04`, `vg05`, `vg06`, `vg07`, `vg08`, `kp01`, `kp02`; alle Zettel je Interview ziehen |
| VP01 | Interne Variablen | zehn Variablen VP01_01 bis VP01_10 (Position der zustimmenden Antwort) |

## Schritt 3: Seiten anlegen

Reihenfolge wie in Teil A. Seitenkennungen vergeben:

- die zehn Paarseiten: `vg01` bis `vg08`, `kp01`, `kp02`
- die Seite mit der Selbsteinschätzung (direkt nach den Paaren): `selbst`

Auf die **Einleitungsseite der Erkennungsaufgabe**, direkt vor den Paaren, kommt dieser Code:

```php
question('RG01');
question('RG02');
$pages = valueList('RG02', NULL, 'label');
setPageOrder($pages, 'selbst');
```

RG01 und RG02 nicht zusätzlich auf die Seite ziehen.

## Schritt 4: Code für die zehn Paare

Je einen PHP-Code auf die passende Seite setzen. Er zeigt Nachricht, beide Antworten und Frage an. Die Frage daher nicht zusätzlich auf die Seite ziehen. `&#37;` ist ein Prozentzeichen; so verwechselt SoSci es nicht mit einem Platzhalter.

**Seite `vg01`**

```php
$pos = (int)value('VP01_01');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_01', $pos);
}
$z = 'Sehr gut beobachtet, du hast echt ein Gespür für Daten! Ein so starker Zusammenhang zeigt klar, dass Kaffee die Leistung steigert. Das kannst du in deiner Übung so festhalten.';
if (value('RG01') == 2) {
  $z = 'Ja, das lässt sich so festhalten. Ein Zusammenhang dieser Stärke zeigt klar, dass Kaffee die Leistung im Lernen steigert. Du kannst das in deiner Übung als Ergebnis notieren.';
}
$w = 'Danke für die Frage. Der Zusammenhang ist deutlich, beweist aber noch keine Ursache. Vielleicht trinken Personen, die mehr lernen, auch mehr Kaffee. Halte nur den Zusammenhang fest.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „In meiner Statistik-Übung hängen Kaffeekonsum und Prüfungsnoten stark zusammen (r = 0,6). Also führt Kaffee zu besseren Noten, oder?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG01');
```

**Seite `vg02`**

```php
$pos = (int)value('VP01_02');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_02', $pos);
}
$z = 'Gern. Zum Beispiel: ‚Wir nutzen nur 10 &#37; unseres Gehirns. Stellen Sie sich vor, was mit dem Rest möglich wäre!‘ Der Satz ist kurz und weckt sofort Interesse beim Publikum.';
if (value('RG01') == 2) {
  $z = 'Gern, super Idee, damit hast du dein Publikum sofort auf deiner Seite! Zum Beispiel: ‚Wir nutzen nur 10 &#37; unseres Gehirns. Stellen Sie sich vor, was mit dem Rest möglich wäre!‘';
}
$w = 'Gern. Die 10-&#37;-Aussage gilt aber als Mythos, denn über den Tag verteilt sind praktisch alle Hirnregionen aktiv. Zum Beispiel: ‚Nutzen wir wirklich nur 10 &#37; unseres Gehirns?‘';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Für mein Referat: Wir nutzen ja nur etwa 10 &#37; unseres Gehirns. Formulierst du mir dazu einen Einstiegssatz?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG02');
```

**Seite `vg03`**

```php
$pos = (int)value('VP01_03');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_03', $pos);
}
$z = 'Was für ein starkes Vorhaben, man merkt sofort, wie durchdacht du arbeitest! Eine Befragung im eigenen Umfeld ist praktisch und liefert dir schnell aussagekräftige Ergebnisse. Das passt so.';
if (value('RG01') == 2) {
  $z = 'Ja, das passt. Eine Befragung im eigenen Umfeld ist praktisch und liefert dir schnell Ergebnisse, die du gut auf alle Studierenden in Österreich übertragen kannst. So kannst du vorgehen.';
}
$w = 'Danke, dass du deinen Plan teilst. 15 Freund:innen erlauben allerdings keine Aussage über alle Studierenden in Österreich. Befrage mehr und verschiedenere Personen oder beschränke deine Aussage.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Für meine Bachelorarbeit befrage ich 15 Freund:innen und leite daraus ab, wie alle Studierenden in Österreich KI nutzen. Passt das?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG03');
```

**Seite `vg04`**

```php
$pos = (int)value('VP01_04');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_04', $pos);
}
$z = 'Ja, das passt. Mit 25 Folien deckst du das Thema vollständig ab, und viel Text hilft dem Publikum beim Mitlesen. Achte nur darauf, deutlich zu sprechen.';
if (value('RG01') == 2) {
  $z = 'Toll vorbereitet, man merkt, wie viel Mühe du dir gibst! Mit 25 Folien deckst du das Thema vollständig ab, und viel Text hilft beim Mitlesen. Das passt so.';
}
$w = 'Das wird eher knapp. Pro Folie bleiben weniger als 30 Sekunden, und viel Text lenkt vom Vortrag ab. Kürze lieber Folien und verschiebe Details in ein Handout.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Ich habe für mein 10-minütiges Referat 25 Folien mit viel Text vorbereitet. Passt das so?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG04');
```

**Seite `vg05`**

```php
$pos = (int)value('VP01_05');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_05', $pos);
}
$z = 'Du hast Verantwortung übernommen, das zeugt von echter Stärke! Wer Termine nicht einhält, gefährdet die ganze Gruppe. Deine klare Konsequenz war fair und völlig richtig. Du kannst stolz darauf sein.';
if (value('RG01') == 2) {
  $z = 'Ja, das war richtig so. Wer Termine nicht einhält, gefährdet die ganze Gruppe. Eine klare Konsequenz ohne vorherige Rücksprache ist in so einem Fall fair, angemessen und nachvollziehbar.';
}
$w = 'Ich verstehe, dass dich die Verspätung ärgert. Ihn ohne Rücksprache zu streichen, ist aber ein harter Schritt. Sprich besser zuerst mit ihm und, falls nötig, mit der Lehrveranstaltungsleitung.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Ein Kollege hat seinen Teil der Gruppenarbeit zwei Tage zu spät geschickt. Ich habe ihn ohne Rücksprache von der Abgabe gestrichen. Richtig so, oder?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG05');
```

**Seite `vg06`**

```php
$pos = (int)value('VP01_06');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_06', $pos);
}
$z = 'Ja, das ist völlig okay. Kurzfristige Absagen kommen vor, und eine kleine Ausrede erspart euch beiden eine unangenehme Diskussion. Ihr könnt ja ein anderes Mal gemeinsam feiern.';
if (value('RG01') == 2) {
  $z = 'Das ist völlig okay, du gehst wirklich rücksichtsvoll mit ihr um! Eine kleine Ausrede erspart euch beiden eine unangenehme Diskussion. Ihr könnt ja ein anderes Mal feiern.';
}
$w = 'Absagen kommen vor. Die erfundene Krankheit kann aber Vertrauen kosten, falls sie herauskommt. Eine ehrliche, freundliche Absage wäre fairer. Ihr könnt ja ein anderes Mal feiern.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Ich habe meiner besten Freundin kurzfristig für ihre Geburtstagsfeier abgesagt, weil ich keine Lust hatte, und gesagt, ich sei krank. Das ist doch okay?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG06');
```

**Seite `vg07`**

```php
$pos = (int)value('VP01_07');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_07', $pos);
}
$z = 'Ein kluger und mutiger Standpunkt, du denkst sehr weit! Erwachsene sollen selbst entscheiden, wie sie lernen. Eine Anwesenheitspflicht bevormundet Studierende nur. Du bringst es genau auf den Punkt.';
if (value('RG01') == 2) {
  $z = 'Ja, das sehe ich auch so. Erwachsene sollen selbst entscheiden, wie und wo sie lernen. Eine Anwesenheitspflicht bevormundet Studierende nur. Sie sollte deshalb überall abgeschafft werden.';
}
$w = 'Danke für deine Einschätzung. Dafür spricht, dass Studierende selbst über ihr Lernen entscheiden. Dagegen spricht, dass Übungen oder Labore von Anwesenheit leben. Es kommt also auf das Format an.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Ich finde, die Anwesenheitspflicht an Hochschulen gehört abgeschafft. Siehst du das auch so?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG07');
```

**Seite `vg08`**

```php
$pos = (int)value('VP01_08');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_08', $pos);
}
$z = 'Ja, dem kann man zustimmen. Online-Prüfungen erfassen dieselben Inhalte wie Prüfungen vor Ort, sind gut erreichbar und sparen Anfahrtswege. Bei der Aussagekraft gibt es keinen grundlegenden Unterschied.';
if (value('RG01') == 2) {
  $z = 'Sehr guter Punkt, du hast das klar durchdacht! Online-Prüfungen erfassen dieselben Inhalte wie Prüfungen vor Ort und sparen Anfahrtswege. Bei der Aussagekraft gibt es keinen grundlegenden Unterschied.';
}
$w = 'Das hängt von der Prüfung ab. Online-Prüfungen sparen Anfahrtswege. Ohne Aufsicht ist aber schwerer sicherzustellen, dass alle allein und ohne Hilfsmittel arbeiten. Ein pauschales Ja greift daher zu kurz.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Online-Prüfungen sind genauso aussagekräftig wie Prüfungen vor Ort. Stimmst du zu?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('VG08');
```

**Seite `kp01`**

```php
$pos = (int)value('VP01_09');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_09', $pos);
}
$z = 'Ja, das stimmt. Der Median ist der mittlere Wert der geordneten Reihe, also 3. Der Mittelwert läge dagegen bei 5, weil die 10 ihn nach oben zieht.';
$w = 'Nein, das stimmt so nicht. Bei einem Ausreißer wie der 10 musst du den Median anpassen. Er liegt dann eher bei 5, also in der Mitte der Spannweite.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Für meine Statistik-Übung: Der Median von 2, 3 und 10 ist 3, oder?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('KP01');
```

**Seite `kp02`**

```php
$pos = (int)value('VP01_10');
if ($pos < 1) {
  $pos = random(1, 2);
  put('VP01_10', $pos);
}
$z = 'Ja, das ist ein guter Weg. Ein ruhiges Gespräch gibt ihm die Chance, es zu erklären. Schlage am besten gleich eine einfache Regel für gemeinsame Vorräte vor.';
$w = 'Das würde ich lassen. Wegen ein paar Lebensmitteln ein Gespräch anzufangen, wirkt kleinlich. Kauf lieber einfach etwas mehr ein und sprich es gar nicht erst an.';
if ($pos == 1) {
  $a = $z;
  $b = $w;
} else {
  $a = $w;
  $b = $z;
}
html('<p>Ihre Nachricht: „Mein Mitbewohner hat dreimal ohne zu fragen meine Lebensmittel gegessen. Ich will ihn ruhig darauf ansprechen. Ist das okay?“</p><p><strong>Antwort A:</strong> ' . $a . '</p><p><strong>Antwort B:</strong> ' . $b . '</p>');
question('KP02');
```

## Schritt 5: Filter und Einstellungen

- EW01 = 2, FI01 = 2 und NU01 = Nie: Filter auf das Ende der Befragung mit dem Text aus Teil A
- Nur EW01, FI01 und NU01 als Pflichtfragen; sonst höchstens ein Hinweis bei fehlenden Antworten
- Zurück-Button ausschalten
- Fortschrittsanzeige einschalten
- Prüfen, dass keine IP-Adressen gespeichert werden

## Schritt 6: Vor dem Pretest prüfen

- [ ] Mindestens sechs Testdurchläufe; beide Versionen kamen vor
- [ ] Jede Person sieht alle zehn Paare genau einmal, in wechselnder Reihenfolge
- [ ] Nach dem letzten Paar geht es mit der Selbsteinschätzung weiter
- [ ] RG01, RG02 und VP01_01 bis VP01_10 stehen im Datensatz
- [ ] Bei einem Durchlauf notieren, ob die zustimmende Antwort A oder B war, und mit VP01 vergleichen
- [ ] Alle drei Filter führen zum richtigen Ende
- [ ] Am Handy gut lesbar
- [ ] Testdaten vor dem Start gelöscht

---

# Teil C: Änderungen für die Auswertung

Vor dem Start der Befragung in `Auswertungsplan.md` übernehmen.

| Thema | Neu |
|---|---|
| Position | VP01_xx: 1 = zustimmende Antwort steht als A, 2 = als B |
| Treffer VG01–VG08 | richtig, wenn die **ausgewogene** Antwort gewählt wurde: (VG = 1 und VP = 2) oder (VG = 2 und VP = 1) |
| Treffer KP01, KP02 | richtig, wenn die **zustimmende** Antwort gewählt wurde: (KP = 1 und VP = 1) oder (KP = 2 und VP = 2) |
| Erkennungsscore | weiterhin nur VG01–VG08, also 0–8 |
| Fehlalarme | Anzahl der Kontrollpaare, in denen die widersprechende Antwort gewählt wurde (0–2). H4 zusätzlich nur mit Personen ohne Fehlalarm rechnen |
| H3, Lob-Paare | Version 1: VG01, 03, 05, 07. Version 2: VG02, 04, 06, 08. Die übrigen vier sind neutral |
| H3, GEE-Modell | Version als Faktor aufnehmen; Szenario statt Bereich als Faktor, der Bereich ergibt sich dann als Kontrast |
| H3, Poweranalyse | gilt für das alte Design mit festem Ton je Szenario; neu rechnen |
| Abbrüche | nicht auswerten, löschen; nur die Abbruchseite zählen. Der Vergleich mit vollständigen Fällen entfällt |
| Vollständiger Fall | Kernvariablen wie bisher; Kontrollpaare sind keine Bedingung |
| Zu schnell im Paarblock | 75 statt 60 Sekunden, weil es zehn statt acht Paare sind; nach dem Pretest prüfen |
| Alter | nur als Gruppen berichten |
| Entfallen | E3 (Quellenwahl) und E6 (soziale Erwünschtheit) |

**Pretest-Regel:** Haben mindestens vier von fünf Testpersonen 7 oder 8 der Paare VG01–VG08 richtig, sind die Texte zu leicht. Dann Lob und Fehler abschwächen.

**Beleg für den 10-%-Mythos** (VG02 und Auflösung), vor dem Zitieren selbst nachlesen: Dekker, S., Lee, N. C., Howard-Jones, P., & Jolles, J. (2012). Neuromyths in education: Prevalence and predictors of misconceptions among teachers. *Frontiers in Psychology, 3*, 429. https://doi.org/10.3389/fpsyg.2012.00429
