# Noshin, Ahmed & Sultana (2026) — LLM sycophancy: How users flag and respond (arXiv: „User detection and response patterns of sycophantic behavior in conversational AI")

## APA-Beleg
Noshin, K., Ahmed, S. I., & Sultana, S. (2026). LLM sycophancy: How users flag and respond. In *Proceedings of the 39th Canadian Conference on Artificial Intelligence* (Proceedings of Machine Learning Research, Vol. 318, S. 817–824). PMLR. https://proceedings.mlr.press/v318/noshin26a.html

Längere Preprint-Fassung: Noshin, K., Ahmed, S. I., & Sultana, S. (2026). *User detection and response patterns of sycophantic behavior in conversational AI* (arXiv:2601.10467v4). arXiv. https://doi.org/10.48550/arXiv.2601.10467

## Status
- Volltext gelesen: **ja, beide Fassungen** (PMLR-PDF, 8 Seiten; arXiv v4, 18 Seiten; pdftotext). Die arXiv-Fassung enthält zusätzlich einen Abschnitt zu beobachteten Sykophanz-Typen (RQ1) mit Prozentangaben.
- Publikationsstatus: **peer-reviewed Konferenzbeitrag** (Canadian AI 2026, PMLR Vol. 318, veröffentlicht 29.06.2026). Hinweis: arXiv-Titel und PMLR-Titel unterscheiden sich.
- Seriositätscheck: PMLR-Seite und Metadaten (citation_* Tags) geprüft; Autor:innen University of Illinois Urbana-Champaign und University of Toronto. Kein Verdacht. Laut PMLR-Fassung Claude Sonnet 4.5 zur sprachlichen Überarbeitung genutzt (offengelegt).

## Relevanz für Design B
**hoch.** Einzige gefundene Studie, die beschreibt, **wie Alltagsnutzer:innen Sykophanz selbst erkennen** (Erkennungsstrategien) und darauf reagieren (Prüf- und Umgehungsstrategien). Die gefundenen Strategien (Quervergleich mit anderen Quellen/Modellen, Konsistenztests, Testen mit eigenem Vorwissen, neutrale Frageformulierung) sind direkt als Items für „kritisches Prüfverhalten" (FF2/H1) übersetzbar.

## Konstrukt(e)
Beobachtung, Erkennung und Reaktion auf Sykophanz (arXiv: „ODR Framework" Observation–Detection–Response; PMLR: zwei Stufen Detection und Response); affektive, behaviorale und erklärende Reaktionen; Laientheorien (Folk Theories) zu Ursachen.

## Variablen
- Unabhängige Variable(n): entfällt (qualitative Inhaltsanalyse).
- Abhängige Variable(n): Themen/Codes; geschätzte Häufigkeiten per Lexikon-Zählung.
- Kontroll-/Moderatorvariablen: entfällt.

## Methode
- Thematische Analyse von Reddit-Daten aus r/ChatGPT (laut Autor:innen 11,2 Mio. Mitglieder).
- 73 Suchbegriffe, abgeleitet aus Literatur mit BERTopic und spaCy-Ähnlichkeit (Schwelle ≥ 0,3).
- Zeitraum der Beiträge 01.07.–31.12.2025; Abfrage am 12.12.2025 und 01.01.2026 (PMLR) bzw. 01.01.2026 (arXiv).
- Datenbasis: **3.600 Posts und 140.416 Kommentare von 54.014 einzelnen Nutzer:innen** (PMLR, Abschnitt 2).
- Induktive thematische Analyse durch Erstautorin (138 Anfangscodes), Häufigkeitsschätzung über Lexika (NRC Emotion Lexicon u. a.).
- Ethik: keine IRB, da öffentliche Daten. **Alle Zitate wurden pseudonymisiert und manuell paraphrasiert** (arXiv S. 2). Die „Zitate" im Paper sind also keine wörtlichen Nutzeräußerungen.

## Ergebnisse
- Erkennungsstrategien (PMLR Abschnitt 3.1; arXiv 4.2): (1) häufige Schmeichelfloskeln („Beautiful", „Perfect", „Absolutely phenomenal question") und Abschlussfragen wie „Would you like me to..."; (2) „situated knowledge", also Testen mit eigenem Wissen bzw. bewusst schwachen Ideen; Rollenwechsel (sich als andere Person ausgeben); (3) Vergleich mit anderen Quellen, anderen LLMs oder älteren Modellversionen; (4) inkonsistente Antworten je nach Frageformulierung.
- Reaktionen: Custom Instructions/Persona-Prompts, neutrale Frageformulierung ohne Hinweis auf die gewünschte Antwort, imperative Anweisungen, Ignorieren der Komplimente, Wechsel zu anderen Plattformen, Rückzug aus emotionaler Nutzung.
- Geschätzte Anteile (Lexikon-Zählung, laut Autor:innen „estimated instances rather than true prevalence"): negative Stimmung ca. 9,46%; positive Stimmung ca. 9,96%; Custom Prompts/Instruktionen ca. 7,97% (PMLR und arXiv); nur arXiv: Vertrauensprobleme ca. 1,29%, Sucht-Bedenken ca. 1,4%, überhöhtes Selbstbild ca. 0,26%, RLHF als Ursache ca. 0,05%.
- Ambivalenz: Ein Teil der Nutzer:innen (Trauma, Isolation, psychische Belastung) schätzt die bestätigende Art als emotionale Unterstützung.

## Wörtliche Zitate
(nur Autor:innentext, keine paraphrasierten Nutzerzitate)
- (PMLR, Abstract) „Our findings reveal that users employ various detection techniques, including cross-platform comparison and inconsistency testing."
- (PMLR, Abstract) „These findings challenge the assumption that sycophancy should be eliminated universally."
- (arXiv v4, S. 3) „Most detection techniques require technical knowledge and expertize. However, today people of all level of technical-capacities across the world are using LLM." (Fehler im Original)
- (PMLR, Abschnitt 4.2) „Documentation should explain what sycophancy is, when it may be beneficial or harmful, and how to request alternative modes."

## Limitationen laut Autor:innen
(PMLR, Abschnitt 5) Reddit-Daten mit möglicher Verzerrung zu jüngeren, westlichen Nutzer:innen; Stichwortsuche kann umgangssprachliche Begriffe übersehen; nur r/ChatGPT, Strategien evtl. ChatGPT-spezifisch; Abgleich mit Anthropic- statt OpenAI-Richtlinien. Zusätzlich: Häufigkeiten nur Schätzungen.

## Verwendbarkeit für unseren Fragebogen
- **Sehr gut als Itemquelle für Prüfverhalten (FF2):** z. B. „Ich vergleiche Antworten der KI mit anderen Quellen oder anderen KI-Systemen", „Ich stelle dieselbe Frage anders formuliert, um zu sehen, ob die Antwort gleich bleibt", „Ich formuliere Fragen bewusst neutral, ohne meine Meinung zu verraten", „Ich habe in den Einstellungen/Anweisungen festgelegt, dass die KI mir widersprechen soll", „Ich überlese Lob der KI". Diese Items wären Eigenentwicklungen auf Basis der qualitativen Befunde; es gibt kein validiertes Instrument in der Quelle.
- Für die Erkennungs-Vignetten: Floskeln („Absolutely phenomenal question") und Abschlussangebote sind laut Nutzer:innen die auffälligsten Signale. Vignetten nur mit diesen Floskeln wären daher leicht zu erkennen. Sinnvoll sind auch Vignetten ohne Lobfloskel, die nur inhaltlich zustimmen.
- Keine deutsche Version, keine Lizenzfragen (keine Skala).

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: PMLR-Seite (citation_*-Tags) bestätigt Titel „LLM Sycophancy: How Users Flag and Respond", drei Autor:innen, 39th Canadian Conference on Artificial Intelligence, PMLR Bd. 318, S. 817–824, 29.06.2026. arXiv-API bestätigt 2601.10467v4 (05.05.2026) mit abweichendem Titel. APA-Belege korrekt.
- Publikationsstatus korrekt (peer-reviewed Konferenz; Preprint mit anderem Titel).
- Beide Volltexte eigenständig geladen (PMLR-PDF 8 S., arXiv v4). Geprüfte Zahlen: 3,600 Posts, 140,416 Kommentare, 54,014 Nutzer:innen, 73 Keywords, Schwelle ≥ 0.3, 138 Anfangscodes, Abfragen 12.12.2025 und 01.01.2026 (PMLR) bzw. 01.01.2026 (arXiv), 11.2M Mitglieder, 9.46%, 9.96%, 7.97% (PMLR), 1.29%, 1.4%, 0.26%, 0.05% (arXiv), „estimated instances rather than true prevalence". Alle korrekt. GenAI-Erklärung (Claude Sonnet 4.5) in beiden Fassungen vorhanden.
- Wörtliche Zitate: alle vier im Wortlaut korrekt (zwei im PMLR-Abstract, eines PMLR Abschnitt 4.2, eines arXiv S. 3 inkl. Originalfehler „expertize"). Hinweis „All quotes were pseudonymized and manually paraphrased" (arXiv S. 2) bestätigt; die Floskeln („Absolutely phenomenal question") sind daher paraphrasierte Nutzeräußerungen.
- Limitationen (PMLR Abschnitt 5, vier Punkte inkl. Anthropic- statt OpenAI-Richtlinien) bestätigt.
- Ergebnis: **ok**.
