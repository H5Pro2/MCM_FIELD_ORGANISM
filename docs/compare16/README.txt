DEC-MECHANISCHERNACHWEIS-16 | e71d0620-405d-4102-b217-b731f82e03a6
Einmaliger Funktionstest gemäß ../COMPARE16_PLAN.txt. Exit 0 mit
.venv/Scripts/python.exe -B -m tests.research_compare16, OMP_NUM_THREADS,
MKL_NUM_THREADS und OPENBLAS_NUM_THREADS je 1. Keine Zufallsziehung.
Prüfbericht 3d2f2b66-df7a-4da7-9739-b7fe66fb8d17 berücksichtigt.
Keine Übertragung des Hauptbefunds aus 10 auf geänderte Mechanik.

384 Gelegenheiten je Arm, 346 vorhandene Details, 142 Wiederholungen.
Arm       Sekunden   µs/Gelegenheit Treffer/s Fokus Suche negative Treffer
sym       .912700    2376.82         222.4    118   85    142
both     1.521032    3961.02         147.3    139   85    159
last      .002170       5.65      101829      136   85    156
infer     .002063       5.37      104207      130   85    152
balanced  .002016       5.25       84809       86   85    128
Je Arm 1536 Grundwerte und 768 Detailabrufe. Sym 768 Integrationen,
both 768 plus 384 passive, übrige null. Both 1,67-fache Armzeit,
weniger Treffer/s trotz mehr Treffern. Zeiten enthalten eigene Prüfungen,
keine physischen Sensorkosten. Besonders kurze Kontrollzeiten unsicher.
Sym 27 falsche und 27 verpasste Neubildungen, both jeweils 0, Gleichstände
7 bzw. 9. Identische Gedächtniszeilen in beiden Ausfallblöcken, getrennte
Geschichten ohne Ausfall. Gedächtnisse aus eigenen Werten nachgeprüft.
Keine statistischen Schlüsse. rows.jsonl je Block und Arm, complete.json
mit Gesamtwerten und Datenhash. Fehlende Counter-Schlüssel bedeuten null
für anwendbare Größen. Erwerb und Zufluss nur bei Feldarmen definiert.

Aufbau .418763 s, gemeinsame Verwaltung .017373 s, intern 2.876118 s,
Prozessaufruf 2.991978 s einschließlich Start und Abschluss. Gemeinsame
Windows-Prozessspitze 41218048 Byte, keine armweise Speicherzuordnung.
Messpunkte nach Integrationen und Armen, keine lückenlose Abschaltung.
Maximaler Rest 1.032e-16, Minimum frei .999912788.

Vorschlag für getrennte Freigabe, keine Ausführung. 1024 x 320 je Arm,
1638400 Integrationen einschließlich 327680 passiver. Linear rund 2082 s
Armzeit plus etwa 15 s Verwaltung und Aufbau, ohne belastbare Messung
der zukünftigen Zufalls-, Prüf-, Schreib- und Statistikarbeit. Empfehlung
ein serieller Worker, ein Thread, 3600 s mit interner Schwelle 3590 s,
256 MiB, Messpunkte je Integration und Kontrollarm. Blockweise Verarbeitung
und laufende Speicherung kompakter Kennzahlen, keine Vollhistorien.
Zeitreserve rund 72 Prozent. Vor Start separate Entscheidung, Einmalmarker,
Softwarehashes und Seedmanifest. Keine Hauptsteuerung gestartet.
