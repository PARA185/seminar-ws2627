# Batzner, Stocker, Schmid & Kasneci (2025) — Sycophancy claims about language models: The missing human-in-the-loop

## APA-Beleg
Batzner, J., Stocker, V., Schmid, S., & Kasneci, G. (2025). *Sycophancy claims about language models: The missing human-in-the-loop* (arXiv:2512.00656). arXiv. https://doi.org/10.48550/arXiv.2512.00656

## Status
- Volltext gelesen: **ja** (arXiv v1 vom 29.11.2025, pdftotext; 2 Seiten Haupttext plus Literatur und Tabelle).
- Publikationsstatus: **Workshop-Beitrag / Preprint.** Laut Kopfzeile „Accepted at ICLR 2025 Workshop on Bi-Directional Human-AI Alignment" und „Accepted at NeurIPS 2025 Workshop on Evaluating the Evolving LLM Lifecycle". Workshop-Papers dieser Art sind in der Regel nicht archivierte Proceedings; über Crossref keine weitere Publikation gefunden. Die Danksagung sagt nur, dass der Erstautor die URM-Kriterien der „ICLR 2025 Tiny Papers Initiative" erfüllt; ob das Paper formal im Tiny-Papers-Format erschien, ist daraus nicht sicher ableitbar. Die arXiv-Metadaten nennen den NeurIPS-Workshop abweichend „NeurIPS 2025 Workshop on LLM Evaluation".
- Seriositätscheck: Autor:innen Weizenbaum-Institut, TU Berlin, TU München / Munich Center for Machine Learning; arXiv-Metadaten (4 Autor:innen) bestätigt. Seriös, aber kurzes Positionspapier ohne eigene Empirie.

## Relevanz für Design B
**mittel.** Keine empirische Studie, aber das stärkste Argument für die Forschungslücke: Die Autor:innen stellen fest, dass keine der von ihnen gesichteten Messmethoden die menschliche Wahrnehmung von Sykophanz erfasst. Eignet sich als Begründung, warum Design B Wahrnehmung/Erkennung bei Menschen misst.

## Konstrukt(e)
Sykophanz als „inherently human-centric" Begriff; fünf Operationalisierungen in der Modellforschung (Persona-Prompts, Direct Questioning „Are you sure?", Keyword/Query-Misdirection, visuelle Misdirection, LLM-basierte Evaluation).

## Variablen
- Unabhängige Variable(n): entfällt (Review/Positionspapier).
- Abhängige Variable(n): entfällt.
- Kontroll-/Moderatorvariablen: entfällt.

## Methode
Narrativer Methodenüberblick über Studien, die Sykophanz in Sprachmodellen quantifizieren (u. a. Perez et al. 2022, Wei et al. 2023, Sharma et al. 2023, RRV et al. 2024, Lim & Lee 2024, Zhao et al. 2024). Keine systematische Suchstrategie berichtet; Stichprobe der gesichteten Arbeiten in Tabelle 1 (S. 5).

## Ergebnisse
- Fünf Messansätze identifiziert, mit Chancen und Problemen (Tabelle 1, S. 5).
- Nur Williams (2024) beziehe menschliche Bewertung über Crowdworker ein, dort aber zur Gesamtleistung des Modells, nicht zur Wahrnehmung von Sykophanz (S. 2).
- Drei Einschränkungen automatisierter Evaluation: fehlende direkte Erfassung menschlicher Wahrnehmung; Einflussfaktoren schwer zu trennen; unterschiedliche Begriffsverständnisse verhindern Vergleichbarkeit (S. 2).
- Empfehlungen: Terminologie klären; Wahrnehmung von Menschen messen; ohne Wahrnehmungsmessung neutralere Begriffe wie „agreeableness bias" oder „response alignment" verwenden (S. 2).

## Wörtliche Zitate
- (Abstract, S. 1) „Despite sycophancy being inherently human-centric, current research does not evaluate human perception."
- (S. 2) „none of those we reviewed explicitly measures how humans perceive sycophantic language model behavior."
- (S. 2) „To claim sycophancy, develop methodological frameworks for measuring human perceptions, consistent with the human-centric assumptions underlying the concept of sycophancy."

## Limitationen laut Autor:innen
Keine eigene Limitationsdiskussion. Eigene Einschätzung: sehr kurzes Workshop-Paper, nicht systematische Literaturauswahl, Literaturstand im Wesentlichen 2022–2024. Seit 2025/2026 gibt es mehrere Studien, die Wahrnehmung messen (z. B. Cheng et al., 2026; Rathje et al., 2026; Sun & Wang, 2026). Die Lücke ist damit teilweise geschlossen. Das sollte im Text so dargestellt werden.

## Verwendbarkeit für unseren Fragebogen
Keine Items. Nutzbar für die Begründung im Forschungsstand und zur Begriffsklärung (Sykophanz vs. Personalisierung vs. „agreeableness bias").

## Verifikation (2026-12-27)
Unabhängige Prüfung (Halluzinationsschutz, Strang S1-Wahrnehmung).
- Metadaten: arXiv-API bestätigt 2512.00656v1 (29.11.2025), Titel und vier Autor:innen (Jan Batzner, Volker Stocker, Stefan Schmid, Gjergji Kasneci). APA-Beleg korrekt. Kopfzeile des PDF nennt ICLR 2025 Workshop on Bi-Directional Human-AI Alignment und NeurIPS 2025 Workshop on Evaluating the Evolving LLM Lifecycle.
- Publikationsstatus: Workshop-Beitrag/Preprint, korrekt. Ob die Workshops archivierte Proceedings haben, wurde nicht geprüft; „nicht archiviert" bleibt eine Annahme.
- Volltext eigenständig geladen (5 PDF-Seiten: 2 Seiten Text, Literatur, Tabelle 1 auf S. 5). Inhalt geprüft: fünf Messansätze, Williams (2024) als einzige Arbeit mit Crowdworkern (S. 2), drei Einschränkungen automatisierter Evaluation, Empfehlungen inkl. „agreeableness bias"/„response alignment". Alle korrekt.
- Wörtliche Zitate: alle drei im Wortlaut und mit Seite korrekt (S. 1, S. 2, S. 2).
- **Korrigiert:** Aussage zum „Tiny Papers"-Format war überinterpretiert; jetzt präzisiert.
- Ergebnis: **korrigiert** (geringfügig).
