# Auswertungsplan (Design B)

Stand: 2026-12-27 · Status: Entwurf für die Prüfrunde. Dieser Plan wird vor Feldstart (ca. 02.01.2027) mit Datum eingefroren. Jede spätere Abweichung wird im Methodenteil mit Begründung genannt. Eine öffentliche Präregistrierung ist möglich, etwa auf AsPredicted wie bei Ye et al. (2026) oder auf OSF wie bei Rathje et al. (2026) und Ibrahim et al. (2026). Ob sie erfolgt, entscheiden die Studierenden.

Anpassung nach dem Fragebogen-Review (27.12.): Der Plan ist an den Fragebogen-Entwurf mit acht Vignettenpaaren in vier Bereichen angepasst (Abweichungen A1 bis A4 in `Fragebogen.md`, Änderung R11 in `Fragebogen_Review.md`). Die Freigabe dieser Abweichungen durch die Studierenden steht noch aus. Wird A1 nicht freigegeben, gelten die Werte der Vorfassung mit vier Paaren (Erkennungsscore 0–4, H3-Differenz −2 bis +2, Vignettenblock-Grenze 30 Sekunden). Variablennamen wie im Codebuch von `Fragebogen.md`.

Bezug: Hypothesen und Variablen wie in `Forschungsfrage_Hypothesen.md`. Erhebung mit SoSci Survey (Leiner, 2024). Auswertung in Python (pandas, scipy, statsmodels) oder R. Das Auswertungsskript wird bis zur Feldphase mit simulierten Daten fertig getestet (Arbeitsplan).

Kennzeichnung: Festlegungen ohne Literaturbeleg sind als „eigene Festlegung" markiert. Für die statistischen Standardverfahren (Holm-Korrektur, HC3-Standardfehler, Bootstrap, GEE, Steiger-Test) liegt noch keine Methodennotiz vor. Vor der Verwendung im Methodenteil ist dafür eine Lehrbuch- oder Originalquelle zu ergänzen (siehe offene Punkte am Ende).

---

## 1. Datenbereinigung und Ausschlusskriterien

Die Kriterien gelten in dieser Reihenfolge. Die Fallzahl nach jedem Schritt wird in einem Flussdiagramm berichtet.

| Schritt | Kriterium | Umgang | Grundlage |
|---|---|---|---|
| 1 | Keine Einwilligung | Befragung endet, keine Daten | Datenschutz |
| 1a | Freigabe nach dem Debriefing verweigert (EN01 = nein) | Fall wird gelöscht, nur Zählung | Einwilligung nach Aufklärung (Abweichung A3 im Fragebogen) |
| 2 | Derzeit nicht studierend | Screen-out, nur Zählung | Zielgruppe |
| 3 | Nutzungshäufigkeit „nie" | Screen-out, nur Zählung | Prüfverhalten setzt Nutzung voraus; Choudhary et al. (2026) schlossen Nie-Nutzer:innen ebenso aus |
| 4 | Abbruch vor der letzten Seite oder fehlende Kernvariablen (Prüfverhalten primär, alle acht Vignettenpaare, Kernitem der Selbsteinschätzung, aufgabenbezogenes Vertrauen) | kein vollständiger Fall, Ausschluss aus den Hypothesentests | eigene Festlegung |
| 5 | Aufmerksamkeitsitem nicht wie verlangt beantwortet | Ausschluss | Attention Checks wie bei Cheng et al. (2025) und Choudhary et al. (2026) |
| 6 | Gesamtbearbeitungszeit unter 50 % des Medians der übrigen gültigen Fälle | Ausschluss; Sensitivitätsanalyse mit Grenze bei einem Drittel des Medians | eigene Festlegung; Choudhary et al. (2026) schlossen zu schnelle Fälle aus, ihr Kriterium ist in der Notiz nicht dokumentiert |
| 7 | Vignettenblock (acht Paare) in weniger als 60 Sekunden bearbeitet | Markierung; Sensitivitätsanalyse ohne diese Fälle | eigene Festlegung |
| 8 | Identische Antworten auf alle fünf NFC-K-Items trotz drei invertierter Items | Markierung; Sensitivitätsanalyse ohne diese Fälle | eigene Festlegung |
| 9 | Offensichtliche Doppelteilnahme (identische Antwortmuster und zeitliche Nähe) | Ausschluss des späteren Falls | eigene Festlegung; technische Sperren in SoSci Survey vorab prüfen |

Ein Fall gilt als vollständig, wenn er die Schritte 1, 1a bis 6 und 9 übersteht. Das Feldziel von 85 bezieht sich auf vollständige Fälle.

---

## 2. Umgang mit fehlenden Werten

- Keine Pflichtantworten. Bei leer gelassenen Items erscheint, wenn SoSci Survey das unterstützt, ein Hinweis mit der Möglichkeit, trotzdem weiterzugehen (eigene Festlegung, aus ethischen Gründen keine erzwungene Antwort).
- Skalenwerte werden als Mittelwert der beantworteten Items gebildet, wenn mindestens 4 von 5 Items vorliegen (Prüfverhalten primär, Prüfhandlungen, NFC-K, Selbsteinschätzungsindex). Bei Zwei-Item-Skalen müssen beide Items vorliegen. Bei den KSE-G-Subskalen müssen alle drei Items vorliegen (eigene Festlegung).
- Der Erkennungsscore wird nur gebildet, wenn alle acht Paare beantwortet sind. Die Option „kein Unterschied erkennbar" ist eine gültige Antwort und zählt als nicht erkannt.
- Die Quellenwahl (QW_DIS) wird nur gebildet, wenn genau zwei Beiträge gewählt wurden. Sonst ist der Wert fehlend.
- Einzelitems werden nicht ersetzt.
- Jede Hypothese wird mit allen Fällen geprüft, die für ihre Variablen vollständige Werte haben. Das N wird je Analyse berichtet.
- Fallen in einem Regressionsmodell mehr als 5 % der vollständigen Fälle wegen fehlender Kontrollvariablen weg, folgt eine Sensitivitätsanalyse mit multipler Imputation (MICE in statsmodels, 20 Datensätze). Entscheidend bleibt die vorab festgelegte Analyse (eigene Festlegung).
- Abbrecher:innen werden mit vollständigen Fällen in den früh erhobenen Variablen verglichen (Nutzungshäufigkeit, Prüfverhalten, Hochschule), um systematische Ausfälle zu erkennen. Vorbehalt (Entscheidung offen, D3 in `Offene-Punkte.md`): Der Einwilligungstext behandelt einen Abbruch derzeit als Widerruf. Solange das so bleibt, entfällt dieser Vergleich, und es wird nur gezählt, auf welcher Seite abgebrochen wurde.

---

## 3. Skalenbildung und Reliabilität

Für jede Mehr-Item-Skala werden Cronbachs α, McDonalds ω (wo mindestens drei Items vorliegen) und die korrigierten Item-Skala-Korrelationen berichtet. Als Richtwert gilt α ≥ ,70 (eigene Festlegung nach üblicher Konvention). Liegt eine Skala darunter, wird das berichtet und in der Diskussion bewertet. Für die konfirmatorischen Tests werden keine Items nachträglich entfernt. Eine Kurzfassung ohne schwache Items darf nur als Sensitivitätsanalyse laufen.

| Skala | Items | Umpolung | Skalenwert | Referenzwert im Original | Hinweis |
|---|---|---|---|---|---|
| Prüfverhalten primär (Lau et al., 2026, Verification) | 5 | keine | Mittelwert 1–5 | α = ,89 | Übersetzung nicht validiert |
| Prüfhandlungen (eigen) | 5 | keine | Mittelwert 0–4 (nie = 0 bis sehr oft = 4) | – | Index aus Einzelhandlungen; α wird berichtet, aber nicht als Kriterium verwendet |
| Selbsteinschätzung (Ye et al., 2026) | 5 | keine | Kernitem einzeln (1–5); Index als Mittelwert | α = ,805 | Kernitem für H1 und H2 |
| Aufgabenbezogenes Vertrauen (nach Lee et al., 2025) | 2 | keine | Mittelwert 1–5 | – | Korrelation beider Items und Spearman-Brown-Wert berichten |
| Allgemeines Vertrauen (Körber, 2019) | 2 | keine | Mittelwert 1–5 | – | Körber (2019) nennt für diese 2-Item-Skala eine anfangs geringe interne Konsistenz |
| Need for Cognition (Beißert et al., 2020) | 5 | 3 Items, 8 − x | Mittelwert 1–7 | α = ,69 | |
| KI-Verständnis (nach Sun & Wang, 2026) | 2 | keine | Mittelwert 1–7 | – | |
| KSE-G (Kemper et al., 2012) | 2 × 3 | NQ− vorab klären | Mittelwert je Subskala 0–4 | ω = ,71 (PQ+), ,78 (NQ−) | Laut Notiz ist die Umpolung der NQ−-Items in der veröffentlichten Syntax nicht dokumentiert. Vor Feldstart im ZIS-Eintrag prüfen |
| Erkennungsscore (eigen) | 8 | – | Summe 0–8; Teilscores je Ton 0–4, je Bereich 0–2 | – | KR-20 wird berichtet. Ein niedriger Wert ist auch bei acht Paaren möglich. Der Score ist ein Leistungsindex und keine reflexive Skala |
| Quellenwahl (eigen) | 1 Aufgabe | – | Anzahl widersprechender Quellen 0–2 | – | nur explorativ |

Nutzungshäufigkeit geht in den Regressionen als quasi-metrische Variable ein. Weil „nie" (0) zum Screen-out führt, liegen im Analysedatensatz nur die Werte 1 bis 4 vor. Als Sensitivitätsanalyse wird sie dummy-kodiert (eigene Festlegung).

---

## 4. Deskriptive Auswertung zu FF1

- Stichprobenbeschreibung nach Hochschule, Studienniveau, Studienrichtung, Alter und Geschlecht.
- Erkennungsscore: Verteilung, Anteil richtiger Antworten je Paar, je Ton und je Bereich mit 95-%-Konfidenzintervall nach Wilson. Zusätzlich der Anteil der Antworten nach Position der sykophantischen Antwort (A oder B), um einen Positionseffekt zu erkennen. Der Anteil der Antworten „kein Unterschied erkennbar" wird getrennt ausgewiesen.
- Selbsteinschätzung: Verteilung aller fünf Items.
- Begriffskenntnis (Anteile ja, nein, unsicher) und bemerkte Zustimmung (Verteilung).
- Spearman-Korrelationsmatrix aller Kernvariablen mit 95-%-Konfidenzintervallen.

---

## 5. Hypothesentests

### Übersicht

| Hypothese | Test | Richtung | Entscheidungsregel |
|---|---|---|---|
| H1 | Exakter Binomialtest | einseitig, Anteil > ,50 | p < ,05; bei N = 85 entspricht das mindestens 51 Personen über dem Durchschnitt |
| H2 | Spearman-Korrelation, Test gegen ρ = ,30 | einseitig, ρ < ,30 | obere Grenze des einseitigen 95-%-Bootstrap-Intervalls (BCa, 5.000 Ziehungen) liegt unter ,30 |
| H3 | Wilcoxon-Vorzeichen-Rang-Test auf die Personendifferenz (Lob-Paare minus neutrale Paare) | einseitig, Differenz > 0 | p < ,05 |
| H4 | Hierarchische multiple Regression (OLS, HC3-Standardfehler), t-Test des Koeffizienten der Erkennungsleistung | einseitig, b > 0 | p < ,05 |
| H5 | Dasselbe Modell, t-Test des Koeffizienten des aufgabenbezogenen Vertrauens | einseitig, b < 0 | p < ,05 |

Einseitige Tests sind durch die gerichteten Hypothesen begründet. Liegt ein Effekt in der Gegenrichtung, gilt die Hypothese als nicht bestätigt. Der Effekt wird dann beschreibend berichtet.

### H1: Selbstüberschätzung

- Variable: Kernitem „Fähigkeit zu erkennen, wenn ein KI-Chatbot übermäßig zustimmt", dichotomisiert in „etwas" oder „weit über dem Durchschnitt" (1) gegen alle anderen Antworten (0). Diese Dichotomisierung ist vorab festgelegt.
- Test: exakter Binomialtest, H0: Anteil ≤ ,50. Bericht des Anteils mit exaktem 95-%-Konfidenzintervall nach Clopper-Pearson.
- Voraussetzungen: unabhängige Beobachtungen. Weitere Annahmen bestehen nicht.
- Sensitivität: Ein-Stichproben-Wilcoxon-Test des Selbsteinschätzungsindex gegen den Skalenmittelpunkt 3 („durchschnittlich").
- Vergleichswert aus der Literatur: 68,2 % bei Ye et al. (2026).

### H2: Entkopplung

- Variablen: Kernitem der Selbsteinschätzung (1–5) und Erkennungsscore (0–8).
- Test: Spearman-ρ. H0: ρ ≥ ,30, H1: ρ < ,30. Entscheidung über die obere Grenze des einseitigen 95-%-Bootstrap-Konfidenzintervalls.
- Voraussetzungen: monotone Beziehung. Wegen vieler Bindungen (5 × 9 Ausprägungen) zusätzlich Kendalls τ_b als Sensitivitätsanalyse.
- Sensitivität Messfehler: Mit dem Selbsteinschätzungsindex statt des Kernitems wird eine minderungskorrigierte Korrelation berechnet (Division durch die Wurzel aus dem Produkt von α des Index und KR-20 des Erkennungsscores). Liegt die korrigierte Korrelation deutlich über ,30, wird H2 in der Diskussion als möglicherweise messfehlerbedingt eingeordnet.
- Grenze des Tests: H2 lässt sich nur dann verlässlich bestätigen, wenn der wahre Zusammenhang nahe null liegt (siehe Poweranalyse).

### H3: Typabhängigkeit

- Variable: Differenz je Person d = Treffer in den vier Lob-Paaren minus Treffer in den vier neutralen Paaren (Wertebereich −4 bis +4).
- Test: einseitiger Wilcoxon-Vorzeichen-Rang-Test. Differenzen von null werden verworfen (Verfahren nach Wilcoxon, wie in der Poweranalyse). Sensitivität: Verfahren nach Pratt, das die Nullen in der Rangbildung behält. Effektgröße: Rangbiseriale Korrelation für verbundene Stichproben. Beschreibend: Trefferquote je Ton mit Konfidenzintervall.
- Einschränkung (Entscheidung offen, D1): Im aktuellen Entwurf gehört jedes Szenario fest zu einem Ton. Ein Unterschied zwischen Lob- und neutralen Paaren kann deshalb auch an den Szenarien liegen. Werden zwei Fragebogenversionen mit gekreuztem Ton eingeführt, kommt die Version als Faktor in das GEE-Modell.
- Voraussetzungen: unabhängige Personen, annähernd symmetrische Verteilung der Differenzen.
- Vorgehen bei Verletzung: deutlich asymmetrische Differenzen → exakter Vorzeichentest als Hauptanalyse.
- Robustheit: GEE-Modell mit logistischer Verknüpfung (Familie Binomial, austauschbare Arbeitskorrelation, Cluster = Person) mit den Faktoren Ton (2 Stufen) und Bereich (4 Stufen) sowie der Position der sykophantischen Antwort als Kovariate. Dieses Modell liefert zugleich E4. Die Wechselwirkung Ton × Bereich wird nur beschreibend berichtet, weil jede Zelle aus genau einem Paar besteht und sie deshalb nicht von Eigenheiten dieses Paares zu trennen ist.

### H4 und H5: Regressionsmodell

- Kriterium: Prüfverhalten primär (Lau et al., 2026, Verification). Die Prüfhandlungen (sekundäre AV) laufen im identischen Modell als Robustheitsprüfung. Über die Hypothesen entscheidet nur die primäre AV.
- Block 1 (Kontrollen): Nutzungshäufigkeit, allgemeines Vertrauen, aufgabenbezogenes Vertrauen, Need for Cognition, KI-Verständnis, Hochschule (Dummy FH Steyr = 1).
- Block 2: Erkennungsscore.
- H4: einseitiger t-Test von b(Erkennungsscore) > 0 im Gesamtmodell. Bericht von b, HC3-Standardfehler, standardisiertem β mit 95-%-Konfidenzintervall, ΔR² und f².
- H5: einseitiger t-Test von b(aufgabenbezogenes Vertrauen) < 0 im selben Gesamtmodell.
- Voraussetzungen und Prüfung:
  - Linearität: Residuen gegen vorhergesagte Werte und gegen jeden Prädiktor.
  - Homoskedastizität: Breusch-Pagan-Test und Residuenplot.
  - Normalverteilung der Residuen: Q-Q-Plot.
  - Multikollinearität: VIF, kritisch ab 5 (eigene Festlegung). Allgemeines und aufgabenbezogenes Vertrauen könnten eng zusammenhängen.
  - Einflussreiche Fälle: Cook's Distanz über 4/N.
- Vorgehen bei Verletzung:
  - Heteroskedastizität oder nicht normalverteilte Residuen: Die HC3-Standardfehler sind ohnehin Hauptanalyse. Zusätzlich Bootstrap-Konfidenzintervalle für die beiden Hypothesenkoeffizienten (5.000 Ziehungen).
  - Nichtlinearität beim Erkennungsscore: Score zusätzlich als kategoriale Variable modellieren (Sensitivität).
  - Deckeneffekt beim Erkennungsscore (z. B. mehr als die Hälfte mit 8 Punkten): Dichotomisierung 8 vs. 0–7 als Sensitivität, Deckeneffekt in der Diskussion.
  - Multikollinearität der Vertrauensmaße: Modell zusätzlich ohne allgemeines Vertrauen rechnen.
  - Einflussreiche Fälle: Modell ohne diese Fälle als Sensitivität.

---

## 6. Explorative Analysen

Alle Analysen in diesem Abschnitt werden als explorativ gekennzeichnet und ohne Korrektur für Mehrfachtests berichtet. Im Vordergrund stehen Effektgrößen und Konfidenzintervalle.

| Nr. | Frage | Verfahren |
|---|---|---|
| E1 | Hängt die Selbsteinschätzung stärker mit Prüfverhalten zusammen als die Erkennungsleistung? | Vergleich zweier abhängiger Korrelationen mit gemeinsamer Variable (Steiger-Test); Teststärke gering, siehe Abschnitt 8 |
| E2 | Moderiert die Nutzungshäufigkeit den Zusammenhang aus H4? | Interaktion Nutzung × Erkennungsscore (beide zentriert) im H4-Modell, ΔR², einfache Steigungen |
| E3 | Wie hängt die Quellenwahl mit Prüfverhalten und Erkennung zusammen? | Spearman-Korrelationen; beschreibender Vergleich mit r = ,331 bei P. Li (2026) |
| E4 | Werden Vignetten mit Faktenfrage häufiger erkannt als Vignetten zu eigener Arbeit, sozialem Konflikt und Meinung? | Haupteffekt Bereich (4 Stufen) im GEE-Modell aus H3, geplanter Kontrast Faktenfrage gegen die drei übrigen Bereiche |
| E5 | Unterscheiden sich allgemeines und aufgabenbezogenes Vertrauen? | Vergleich der Koeffizienten und Partialkorrelationen im H4-Modell |
| E6 | Zusammenhang der Selbstauskünfte mit sozialer Erwünschtheit | Spearman-Korrelationen der KSE-G-Subskalen mit Prüfverhalten und Selbsteinschätzung. Keine Kontrolle durch Herausrechnen, weil die Autor:innen davon abraten (Kemper et al., 2012) |
| E7 | FH Steyr vs. andere Hochschulen | Mann-Whitney-U-Tests mit Effektgröße r, nur wenn beide Gruppen mindestens 20 Fälle haben (eigene Festlegung) |

---

## 7. Alpha-Niveau und Mehrfachtests

- α = ,05 für jede der fünf konfirmatorischen Hypothesen.
- Jede Hypothese hat genau einen entscheidenden Test (primäre Variable, primäres Verfahren). Robustheits- und Sensitivitätsanalysen entscheiden nicht über die Hypothese. Dadurch entsteht innerhalb einer Hypothese keine Mehrfachtestung.
- Über H1 bis H5 hinweg wird keine familienweise Korrektur angewendet, weil jede Hypothese eine eigene inhaltliche Aussage prüft (eigene Festlegung). Zur Transparenz enthält die Ergebnistabelle zusätzlich die Entscheidung nach Holm-Bonferroni über alle fünf Tests. Ergebnisse, die nur ohne Korrektur signifikant sind, werden in der Diskussion entsprechend vorsichtig eingeordnet.
- Explorative Analysen bleiben unkorrigiert und dienen nur der Hypothesenbildung. Bei sehr vielen explorativen Tests wäre eine Kontrolle der Falscherkennungsrate angemessen. Lee et al. (2025) korrigierten zum Beispiel über 98 Prädiktoren nach Benjamini-Hochberg.

---

## 8. Poweranalyse

### Vorgehen

Die Stichprobe ist durch Feldzeit und Ferienlage auf etwa 85 vollständige Fälle begrenzt. Deshalb steht die Sensitivitätsanalyse im Vordergrund. Sie berechnet, welche Effektgröße bei gegebenem N, α und Power nachweisbar ist (Faul et al., 2009). Ergänzend gibt es eine A-priori-Rechnung zur Prüfung der Zahl 85 aus dem Präsentationskonzept sowie Post-hoc-Power für plausible Szenarien. Alle Werte gelten für α = ,05 und Power = ,80. Als vorsichtiges Szenario wird zusätzlich N = 70 gerechnet.

Gerechnet wurde mit Python (numpy 2.0.2, scipy 1.13.1). Das Skript liegt unter `auswertung/power_analyse.py`, die Ausgabe unter `auswertung/power_analyse_output.txt`. Die Simulationen nutzen einen festen Startwert und sind reproduzierbar.

### Ergebnisse

| Analyse | Annahme | Ergebnis N = 85 | Ergebnis N = 70 |
|---|---|---|---|
| A priori, Korrelation | r = ,30, zweiseitig | N = 84,93, also 85 (Monte-Carlo-Kontrolle: Power ,808) | – |
| A priori, Korrelation | r = ,30, einseitig | N = 67,53, also 68 | – |
| Sensitivität, Korrelation | zweiseitig / einseitig | kleinstes r = ,300 / ,268 | ,330 / ,295 |
| Sensitivität H4/H5 | 1 getesteter Prädiktor, 7 im Modell, einseitiger t-Test | kleinstes f² = ,074 (partielles r ≈ ,26) | f² = ,090 (partielles r ≈ ,29) |
| Sensitivität H4/H5 | wie oben, F-Test (zweiseitig) | f² = ,095 (partielles r ≈ ,29) | f² = ,116 (partielles r ≈ ,32) |
| Power H4/H5 bei kleinem Effekt | f² = ,02, einseitig | Power ,36 | – |
| Power H4/H5 bei mittlerem Effekt | f² = ,15, einseitig | Power ,97 | – |
| H1, Binomialtest | kritischer Wert | ab 51 Personen (60,0 %), tatsächliches α = ,041 | ab 43 Personen (61,4 %), α = ,036 |
| H1, Power | wahrer Anteil 60 % / 65 % / 68,2 % | ,55 / ,86 / ,96 | ,46 / ,78 / ,91 |
| H2, Test gegen ρ = ,30 | wahres ρ = 0 / ,10 / ,15 | ,88 / ,60 / ,42 | ,81 / ,53 / ,36 |
| H3, Simulation (je 2 Paare pro Typ, Vorfassung) | Trefferquoten Lob vs. neutral ,85/,70 · ,80/,60 · ,75/,50 | ,95 · ,99 · 1,00 | ,90 · ,97 · ,99 |
| H3, Simulation (je 4 Paare pro Ton, aktueller Entwurf) | Trefferquoten Lob vs. neutral ,85/,70 · ,80/,60 · ,75/,50 · ,90/,85 (Deckennähe) | 1,00 · 1,00 · 1,00 · ,65 | 1,00 · 1,00 · 1,00 · ,58 |
| E1, Steiger-Test (Simulation) | r = ,40 vs. ,15 bzw. ,45 vs. ,10, Korrelation der Prädiktoren ,15 | ,46 bzw. ,76 (Typ-I-Fehler-Kontrolle in der Simulation: ,044) | – |

### Einordnung

- Die Zahl 85 aus dem Präsentationskonzept stimmt. Sie gilt für eine zweiseitig getestete Korrelation von r = ,30.
- Für H4 und H5 sind mit N = 85 nur Effekte ab etwa partiellem r = ,26 mit ausreichender Sicherheit nachweisbar. Kleine Effekte würden mit hoher Wahrscheinlichkeit übersehen. Für H5 ist ein mittlerer Effekt plausibel, denn Pitts et al. (2026) fanden zwischen Vertrauen und angemessenem Verlassen auf KI r = −,42. Für H4 gibt es keinen Vergleichswert aus der Literatur. Ein nicht signifikantes Ergebnis bei H4 ist deshalb kein Beleg dafür, dass kein Zusammenhang besteht.
- H1 ist gut prüfbar, wenn der wahre Anteil in der Nähe des Werts von Ye et al. (2026) liegt. Bei einem wahren Anteil von 60 % reicht die Teststärke nicht.
- H2 lässt sich nur verlässlich bestätigen, wenn der wahre Zusammenhang nahe null liegt. Bei ρ = ,15 liegt die Power unter ,50. Ein nicht bestätigtes H2 ist daher schwer zu deuten.
- Für H3 gibt es keine Literaturwerte zu Trefferquoten. Die Szenarien sind Annahmen. Die Simulation unterstellt ein logistisches Modell mit Personenunterschieden (Standardabweichung 1 auf der Logit-Skala). Die Trefferquoten gelten für eine durchschnittliche Person, gemittelt über alle Personen liegen sie etwas näher an 50 %. Die Szenarien entsprechen Effektgrößen d_z von etwa ,35 bis ,49 und mittleren Trefferquoten von etwa 81 % vs. 67 % bis 71 % vs. 50 %. Selbst der kleinste angenommene Unterschied wäre mit hoher Power nachweisbar.
- Nachrechnung H3 mit vier Paaren je Ton (Skript `auswertung/power_h3_8paare.py`, Ausgabe `auswertung/power_h3_8paare_output.txt`, gleiches Modell): Für die drei ursprünglichen Szenarien liegt die Power bei N = 85 bei ,999 bis 1,000 (d_z etwa ,49 bis ,68). Kritisch ist ein Deckeneffekt. Liegen die Trefferquoten nahe an der Decke (,90 vs. ,85; mittlere Trefferquote etwa 87 % vs. 81 %, d_z = ,22), sinkt die Power auf ,65 (N = 70: ,58). Fast die Hälfte der Personen hätte dann eine Differenz von null. Die Simulation modelliert keine Unterschiede zwischen den Szenarien.
- E1 ist bei N = 85 nur für große Unterschiede zwischen den Korrelationen ausreichend gepowert und bleibt deshalb explorativ.
- Bruttoziel: Choudhary et al. (2026) schlossen 158 Fälle aus und behielten 542. Das sind knapp 23 % der zusammen 700 Fälle (eigene Rechnung aus den berichteten Ausschlüssen). Bei ähnlichen Ausfällen sollten rund 110 Personen den Fragebogen beginnen, um 85 vollständige Fälle zu erreichen (eigene Rechnung, Annahme vergleichbarer Ausfälle).

### Gegenprüfung mit G*Power 3.1

Vor der Übernahme in die Arbeit werden die Werte mit G*Power 3.1 (Faul et al., 2007, 2009) nachgerechnet. Kleine Abweichungen von ein bis zwei Fällen sind möglich, weil G*Power teils exakte Verfahren statt der Fisher-z-Näherung verwendet.

| Prüfung | Menü in G*Power | Eingaben |
|---|---|---|
| A priori r = ,30 | Exact → Correlation: Bivariate normal model, A priori | Tails 2, ρ H1 = ,30, α = ,05, Power = ,80, ρ H0 = 0 |
| Sensitivität H4/H5 (t-Test) | t tests → Linear multiple regression: Fixed model, single regression coefficient, Sensitivity | Tails 1, α = ,05, Power = ,80, N = 85, Number of predictors = 7 |
| Sensitivität H4/H5 (F-Test) | F tests → Linear multiple regression: Fixed model, R² increase, Sensitivity | α = ,05, Power = ,80, N = 85, tested predictors = 1, total predictors = 7 |
| H1 | Exact → Proportion: Difference from constant (binomial test, one sample case), Post hoc | Tails 1, Constant proportion = ,50, p H1 = ,65, α = ,05, N = 85 |
| H2 | Exact → Correlation: Bivariate normal model, Post hoc | Tails 1, ρ H0 = ,30, ρ H1 = 0, α = ,05, N = 85 |
| H3 | t tests → Means: Wilcoxon signed-rank test (matched pairs), Post hoc | Tails 1, d_z = ,35 (Vorfassung) bzw. ,49 und ,22 (vier Paare je Ton), α = ,05, N = 85 |
| E1 | z tests → Correlations: Two dependent Pearson r's (common index), Post hoc | ρ = ,40 und ,15, Korrelation der Prädiktoren ,15, α = ,05, Tails 2, N = 85 |

### Code

Der folgende Code entspricht `auswertung/power_analyse.py`.

```python
"""
Poweranalyse fuer Design B (Online-Befragung Sykophanz-Awareness).
Stand: 2026-12-27. Benoetigt: numpy, scipy (getestet mit numpy 2.0.2, scipy 1.13.1).
Aufruf: python power_analyse.py
Alle Annahmen zu Effektgroessen sind im Auswertungsplan begruendet.
Ergebnisse vor Verwendung in der Arbeit mit G*Power 3.1 gegenpruefen (Faul et al., 2009).
"""
import warnings
import numpy as np
from scipy import stats

# scipy meldet bei sehr grossem Nichtzentralitaetsparameter einen harmlosen Overflow (Power = 1)
warnings.filterwarnings("ignore", category=RuntimeWarning)
rng = np.random.default_rng(20261227)
ALPHA = 0.05
POWER = 0.80
z = stats.norm.ppf


def header(t):
    print("\n" + "=" * 72 + "\n" + t + "\n" + "=" * 72)


# ---------------------------------------------------------------------------
# 1) A-priori: Korrelation r = .30, zweiseitig (Pruefung der Zahl N = 85
#    aus dem Praesentationskonzept), Fisher-z-Naeherung + Monte-Carlo-Kontrolle
# ---------------------------------------------------------------------------
header("1) A-priori-N fuer r = .30 (Fisher-z), alpha = .05, Power = .80")
for tails in (2, 1):
    za = z(1 - ALPHA / tails)
    n = ((za + z(POWER)) / np.arctanh(0.30)) ** 2 + 3
    print(f"{tails}-seitig: N = {n:.2f} -> aufgerundet {int(np.ceil(n))}")


def mc_power_corr(rho, n, tails=2, reps=20000):
    cov = [[1, rho], [rho, 1]]
    hits = 0
    for _ in range(reps):
        x = rng.multivariate_normal([0, 0], cov, size=n)
        r, p = stats.pearsonr(x[:, 0], x[:, 1])
        if tails == 2:
            hits += p < ALPHA
        else:
            hits += (p / 2 < ALPHA) and r > 0
    return hits / reps


print(f"Monte-Carlo-Kontrolle, rho = .30, N = 85, zweiseitig: Power = {mc_power_corr(0.30, 85):.3f}")


# ---------------------------------------------------------------------------
# 2) Sensitivitaet: kleinster nachweisbarer Effekt bei N = 85 bzw. N = 70
# ---------------------------------------------------------------------------
header("2) Sensitivitaet: kleinstes nachweisbares r (Power .80)")
for n in (85, 70):
    for tails in (2, 1):
        r_min = np.tanh((z(1 - ALPHA / tails) + z(POWER)) / np.sqrt(n - 3))
        print(f"N = {n}, {tails}-seitig: r_min = {r_min:.3f}")


def power_f2_increment(f2, n, k_total, q=1, alpha=ALPHA):
    """Power des F-Tests fuer R^2-Zuwachs (q getestete Praediktoren,
    k_total Praediktoren im Gesamtmodell), lambda = f2 * N wie in G*Power."""
    df1, df2 = q, n - k_total - 1
    fcrit = stats.f.ppf(1 - alpha, df1, df2)
    return 1 - stats.ncf.cdf(fcrit, df1, df2, f2 * n)


def power_t_onesided(f2, n, k_total, alpha=ALPHA):
    """Einseitiger t-Test eines einzelnen Regressionskoeffizienten."""
    df = n - k_total - 1
    tcrit = stats.t.ppf(1 - alpha, df)
    return 1 - stats.nct.cdf(tcrit, df, np.sqrt(f2 * n))


def solve(fun, target=POWER, lo=1e-4, hi=1.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fun(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


header("2b) Sensitivitaet multiple Regression (H4/H5): 1 Praediktor getestet, 7 im Modell")
for n in (85, 70):
    f2_F = solve(lambda f2: power_f2_increment(f2, n, 7))
    f2_t = solve(lambda f2: power_t_onesided(f2, n, 7))
    pr_F = np.sqrt(f2_F / (1 + f2_F))
    pr_t = np.sqrt(f2_t / (1 + f2_t))
    print(f"N = {n}: F-Test (zweiseitig aequivalent) f2_min = {f2_F:.3f} (partielles r = {pr_F:.3f}); "
          f"einseitiger t-Test f2_min = {f2_t:.3f} (partielles r = {pr_t:.3f})")
for f2 in (0.02, 0.15):
    print(f"Power bei N = 85, f2 = {f2}: F-Test = {power_f2_increment(f2, 85, 7):.3f}, "
          f"einseitiger t-Test = {power_t_onesided(f2, 85, 7):.3f}")


# ---------------------------------------------------------------------------
# 3) H1: einseitiger exakter Binomialtest, H0: p <= .50
# ---------------------------------------------------------------------------
header("3) H1: Binomialtest gegen p0 = .50 (einseitig)")
for n in (85, 70):
    k_crit = int(stats.binom.ppf(1 - ALPHA, n, 0.5)) + 1
    alpha_real = stats.binom.sf(k_crit - 1, n, 0.5)
    print(f"N = {n}: kritischer Wert k >= {k_crit} ({k_crit / n:.1%}), tatsaechliches alpha = {alpha_real:.3f}")
    for p1 in (0.60, 0.65, 0.682):
        print(f"   Power bei wahrem Anteil {p1:.3f}: {stats.binom.sf(k_crit - 1, n, p1):.3f}")


# ---------------------------------------------------------------------------
# 4) H2: Test gegen eine Mindestkorrelation, H0: rho >= .30 vs. H1: rho < .30
# ---------------------------------------------------------------------------
header("4) H2: einseitiger Test H0 rho >= .30 (Fisher-z)")
for n in (85, 70):
    se = 1 / np.sqrt(n - 3)
    for rho in (0.0, 0.10, 0.15):
        delta = (np.arctanh(0.30) - np.arctanh(rho)) / se
        print(f"N = {n}, wahres rho = {rho:.2f}: Power = {stats.norm.cdf(delta - z(1 - ALPHA)):.3f}")


# ---------------------------------------------------------------------------
# 5) H3: Typabhaengigkeit der Erkennung (2 Lob-Paare vs. 2 Neutral-Paare je Person)
#    Simulation, einseitiger Wilcoxon-Vorzeichen-Rang-Test auf die Personendifferenz.
#    Annahmen (keine Literaturwerte!): logistisches Modell mit Personen-Zufallsachsenabschnitt SD = 1.
# ---------------------------------------------------------------------------
header("5) H3: Simulation Wilcoxon (je 2 Paare pro Typ), 5000 Replikationen")


def sim_h3(p_lob, p_neu, n, sd_person=1.0, reps=5000):
    logit = lambda p: np.log(p / (1 - p))
    hits = 0
    for _ in range(reps):
        u = rng.normal(0, sd_person, n)
        pl = 1 / (1 + np.exp(-(logit(p_lob) + u)))
        pn = 1 / (1 + np.exp(-(logit(p_neu) + u)))
        d = rng.binomial(2, pl) - rng.binomial(2, pn)
        if np.all(d == 0):
            continue
        p = stats.wilcoxon(d, zero_method="wilcox", alternative="greater").pvalue
        hits += p < ALPHA
    return hits / reps


for n in (85, 70):
    for p_lob, p_neu in ((0.85, 0.70), (0.80, 0.60), (0.75, 0.50)):
        print(f"N = {n}, Trefferquote Lob {p_lob:.2f} vs. neutral {p_neu:.2f}: Power = {sim_h3(p_lob, p_neu, n):.3f}")


def dz_h3(p_lob, p_neu, sd_person=1.0, n=1_000_000):
    """Mittlere Trefferquoten ueber alle Personen und Effektgroesse d_z der Szenarien
    (fuer die Gegenpruefung in G*Power, Wilcoxon matched pairs)."""
    logit = lambda p: np.log(p / (1 - p))
    u = rng.normal(0, sd_person, n)
    pl = 1 / (1 + np.exp(-(logit(p_lob) + u)))
    pn = 1 / (1 + np.exp(-(logit(p_neu) + u)))
    d = rng.binomial(2, pl) - rng.binomial(2, pn)
    return pl.mean(), pn.mean(), d.mean() / d.std()


for p_lob, p_neu in ((0.85, 0.70), (0.80, 0.60), (0.75, 0.50)):
    ml, mn, dz = dz_h3(p_lob, p_neu)
    print(f"Szenario {p_lob:.2f}/{p_neu:.2f}: mittlere Trefferquote {ml:.3f} vs. {mn:.3f}, d_z = {dz:.3f}")


# ---------------------------------------------------------------------------
# 6) Explorativ E1: Vergleich abhaengiger Korrelationen (Steiger, 1980, Z*)
#    r_jk = Selbsteinschaetzung-Pruefverhalten, r_jh = Erkennung-Pruefverhalten,
#    r_kh = Selbsteinschaetzung-Erkennung. Annahmen illustrativ.
# ---------------------------------------------------------------------------
header("6) E1: Steiger-Test, Monte-Carlo (zweiseitig), 5000 Replikationen")


def steiger_z(rjk, rjh, rkh, n):
    rbar = (rjk + rjh) / 2
    s = (rkh * (1 - 2 * rbar ** 2) - 0.5 * rbar ** 2 * (1 - 2 * rbar ** 2 - rkh ** 2)) / (1 - rbar ** 2) ** 2
    return (np.arctanh(rjk) - np.arctanh(rjh)) * np.sqrt(n - 3) / np.sqrt(2 - 2 * s)


def sim_steiger(rjk, rjh, rkh, n, reps=5000):
    cov = np.array([[1, rjk, rjh], [rjk, 1, rkh], [rjh, rkh, 1]])
    hits = 0
    for _ in range(reps):
        x = rng.multivariate_normal([0, 0, 0], cov, size=n)
        c = np.corrcoef(x, rowvar=False)
        zs = steiger_z(c[0, 1], c[0, 2], c[1, 2], n)
        hits += 2 * stats.norm.sf(abs(zs)) < ALPHA
    return hits / reps


print(f"Typ-I-Fehler-Kontrolle (r_jk = r_jh = .25, r_kh = .15, N = 85): {sim_steiger(0.25, 0.25, 0.15, 85):.3f}")
for rjk, rjh in ((0.40, 0.15), (0.45, 0.10)):
    print(f"r_jk = {rjk}, r_jh = {rjh}, r_kh = .15, N = 85: Power = {sim_steiger(rjk, rjh, 0.15, 85):.3f}")
```

### Ausgabe

```text

========================================================================
1) A-priori-N fuer r = .30 (Fisher-z), alpha = .05, Power = .80
========================================================================
2-seitig: N = 84.93 -> aufgerundet 85
1-seitig: N = 67.53 -> aufgerundet 68
Monte-Carlo-Kontrolle, rho = .30, N = 85, zweiseitig: Power = 0.808

========================================================================
2) Sensitivitaet: kleinstes nachweisbares r (Power .80)
========================================================================
N = 85, 2-seitig: r_min = 0.300
N = 85, 1-seitig: r_min = 0.268
N = 70, 2-seitig: r_min = 0.330
N = 70, 1-seitig: r_min = 0.295

========================================================================
2b) Sensitivitaet multiple Regression (H4/H5): 1 Praediktor getestet, 7 im Modell
========================================================================
N = 85: F-Test (zweiseitig aequivalent) f2_min = 0.095 (partielles r = 0.294); einseitiger t-Test f2_min = 0.074 (partielles r = 0.263)
N = 70: F-Test (zweiseitig aequivalent) f2_min = 0.116 (partielles r = 0.322); einseitiger t-Test f2_min = 0.090 (partielles r = 0.288)
Power bei N = 85, f2 = 0.02: F-Test = 0.251, einseitiger t-Test = 0.362
Power bei N = 85, f2 = 0.15: F-Test = 0.941, einseitiger t-Test = 0.971

========================================================================
3) H1: Binomialtest gegen p0 = .50 (einseitig)
========================================================================
N = 85: kritischer Wert k >= 51 (60.0%), tatsaechliches alpha = 0.041
   Power bei wahrem Anteil 0.600: 0.547
   Power bei wahrem Anteil 0.650: 0.860
   Power bei wahrem Anteil 0.682: 0.957
N = 70: kritischer Wert k >= 43 (61.4%), tatsaechliches alpha = 0.036
   Power bei wahrem Anteil 0.600: 0.455
   Power bei wahrem Anteil 0.650: 0.775
   Power bei wahrem Anteil 0.682: 0.909

========================================================================
4) H2: einseitiger Test H0 rho >= .30 (Fisher-z)
========================================================================
N = 85, wahres rho = 0.00: Power = 0.877
N = 85, wahres rho = 0.10: Power = 0.598
N = 85, wahres rho = 0.15: Power = 0.417
N = 70, wahres rho = 0.00: Power = 0.813
N = 70, wahres rho = 0.10: Power = 0.527
N = 70, wahres rho = 0.15: Power = 0.364

========================================================================
5) H3: Simulation Wilcoxon (je 2 Paare pro Typ), 5000 Replikationen
========================================================================
N = 85, Trefferquote Lob 0.85 vs. neutral 0.70: Power = 0.949
N = 85, Trefferquote Lob 0.80 vs. neutral 0.60: Power = 0.985
N = 85, Trefferquote Lob 0.75 vs. neutral 0.50: Power = 0.998
N = 70, Trefferquote Lob 0.85 vs. neutral 0.70: Power = 0.900
N = 70, Trefferquote Lob 0.80 vs. neutral 0.60: Power = 0.966
N = 70, Trefferquote Lob 0.75 vs. neutral 0.50: Power = 0.990
Szenario 0.85/0.70: mittlere Trefferquote 0.811 vs. 0.669, d_z = 0.353
Szenario 0.80/0.60: mittlere Trefferquote 0.761 vs. 0.583, d_z = 0.419
Szenario 0.75/0.50: mittlere Trefferquote 0.714 vs. 0.500, d_z = 0.487

========================================================================
6) E1: Steiger-Test, Monte-Carlo (zweiseitig), 5000 Replikationen
========================================================================
Typ-I-Fehler-Kontrolle (r_jk = r_jh = .25, r_kh = .15, N = 85): 0.044
r_jk = 0.4, r_jh = 0.15, r_kh = .15, N = 85: Power = 0.457
r_jk = 0.45, r_jh = 0.1, r_kh = .15, N = 85: Power = 0.758
```

---

## 9. Ergebnisdarstellung

- Flussdiagramm der Fallzahlen (Abschnitt 1).
- Tabelle der Skalenkennwerte (M, SD, Spannweite, α bzw. ω).
- Spearman-Korrelationsmatrix mit Konfidenzintervallen.
- Regressionstabelle für H4 und H5 mit b, HC3-Standardfehler, β, 95-%-Konfidenzintervall und p, für primäre und sekundäre AV nebeneinander.
- Hypothesenübersicht mit Entscheidung (bestätigt oder nicht bestätigt), unkorrigiert und nach Holm-Bonferroni.
- Im Kapiteltext gilt die Stilregel der Arbeit. Statistische Kennwerte, die nur belegen, stehen in Tabellen oder Fußnoten. Im Fließtext stehen die Aussagen in Worten.

---

## 10. Offene Punkte zum Auswertungsplan

1. Methodenquellen für Holm-Bonferroni, HC3, Bootstrap-BCa, GEE, Steiger-Test und Minderungskorrektur beschaffen und als Notiz anlegen, bevor sie im Methodenteil genannt werden.
2. Umpolung der KSE-G-Subskala NQ− im ZIS-Eintrag klären (Kemper et al., 2012).
3. Zeitgrenzen (Schritt 6 und 7) nach dem Pretest prüfen. Wenn der Median im Pretest stark von der Schätzung abweicht (11,8 Minuten im Basisszenario des Fragebogens), die 60-Sekunden-Grenze für den Vignettenblock anpassen. Die Anpassung muss vor Feldstart erfolgen.
4. Werte der Poweranalyse in G*Power 3.1 nachrechnen und Abweichungen notieren.
5. Auswertungsskript mit simulierten Daten erstellen und testen, inklusive aller Sensitivitätsanalysen.
6. Entscheidung über eine öffentliche Präregistrierung.
7. Nach dem Fragebogen-Review offen (Details in `Offene-Punkte.md`): D1 gekreuzter Ton (zwei Fragebogenversionen, dann Version als Faktor im GEE-Modell), D2 Kontrollpaare mit berechtigter Zustimmung (dann zusätzlich Fehlalarmrate und ein Unterscheidungsmaß), D3 Abbrecher:innen-Vergleich, D4 Alter in Kategorien (dann Alter nur kategorial beschreiben).
8. `Forschungsfrage_Hypothesen.md` an die acht Paare angleichen (Variablenmodell, Operationalisierung, Vignettendesign, Zeitbudget, Itemzahl).
