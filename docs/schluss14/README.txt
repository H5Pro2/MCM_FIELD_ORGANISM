DEC-SCHLUSSFOLGERUNGEN-14-EINMAL | 82f1e258-8d38-4975-ab99-4192820782c3
Erfolgskriterium erfüllt. Nur select aktiv. Alle übrigen Werte sind
erreichbare Endtreffer am selben Ort aus identischer Vorgeschichte.
Jeweils identisch für Ort 1 und 3. F=XY, G=XZ.
Fall       Angebote aktiv halten reset letzte UV invert Kandidaten
Wechsel F     576    576    480   288   288  288    96    576
Wechsel G     576    576    480   288   256  288    96    576
Ausnahme je    96     96     96    48    64   48     0     96
Lücke je       96     96     96    96    64   96    96     96
Reset und striktes UV nach Widerspruch ausschließlich Ersatztreffer
bei vollständiger Enthaltung. Sonst terminal keine Enthaltung, keine
Ersatztreffer. Fehlprognosen jeweils Angebote minus Treffer bei festen
Entscheidungen. Kein Fehlort. Alle 3072 aktiven Endkontakte erfolgreich.
Die zwölf Endkontakte je Fall sind isolierte Alternativen ohne Lernen.

192/192 korrekte Einzelkorrekturen, unveränderte Gegenbasis in allen
256 Fällen identisch. 1920/1920 geschützte Wechselangebote erhalten.
Keine Umschaltung in 32 Ausnahmen und 32 Lücken. Keine offenen Fälle.
Erster Suchkontakt bei Wechsel/Ausnahme 224/224 volle Gegenbelege,
bei Lücke 0/32. Alte positive Zielwahl hätte 0/224 erfasst. Reguläre
negative Suchwahl am richtigen Ort war durch Angebot und Phase begünstigt.
Insgesamt 992 zweite Diagnosetreffer aus 1792 Angeboten. Nullmessungen
änderten keine Diagnose. Ab erstem Widerspruch 32 Wechsel nach zwei
weiteren Vollpaaren (je 16 nach 36/48 Kontakten), 160 nach drei
(je 80 nach 60/72). Ausnahme nach drei (je 16 nach 60/72).
Vor Erstbeleg 192 falsche feste Zielurteile unter 1152 im Wechsel.
Danach zunächst alle sechs offen, bis Diagnoseende keine weitere falsche
Festlegung auf diesen passiven Abfragen. Schutzwort 17 durchgehend
erhalten. Vor den sechs Ergänzungen im Wechsel 1152,864,576,432,288,144
Enthaltungen, bei Ausnahme 192,144,96,64,32,16, bei Lücke keine.

Nur ein Konflikt nach vollständigem Erwerb. Einzelterm oder einmaliger
Fehler, danach verlässliche Paare. Vorgegebene Pulserkennung und GF(2).
13 Bit logische Diagnose je Ort zusätzlich zu 544 Bit Basis plus Spur.
Python hält zusätzlich Wörterbücher, Altbasis, Abschlussflag, letzte
Werte, UV und Kandidatenlisten zur Kontrolle. Keine physische Bitpackung
oder Einzelobjektmessung. Prozessspitze 49594368 Byte. 211968 Integrationen,
214,94 s ab runpy-Aufruf, Messbeginn der internen Uhr kurz danach.
Start vor Python-Uhr, Messzwischenräume und Auslauf nicht lückenlos
erfasst. Kleinste Ressource 0,7836045, größter Rest 3,112e-16 gerundet.
Buchung gemäß SCHLUSS14_ENTSCHEIDUNG. Keine Wiederholung.

tests/research_schluss14.py erzeugte rows.gz mit 3344 geprüften Blöcken.
Je Schlüssel Präfix, dann je Fall Diagnose und zwölf Endblöcke.
Zeilen enthalten Pegel, Pfad, Ort, x, Prognose, Adresse, y, Erwerb,
Spur, lokale Werte, Ortsscores, Zustand, f und Entscheidungen in
matrix-Reihenfolge. Diagnose vor jedem Block enthält gepackten Status,
Kandidaten (0 Ausnahme), Abschluss, sieben Auslesen und Basiszeilen.
analysis.json gruppiert nach Ort-Kante-Fall, before zählt passive
Vorabfragen, possible_0 bedeutet noch kein Konflikt. verify.py aus
workspace prüft rein lesend gegen Rohdaten. complete.json versiegelt
den Lauf vor Sekundärauswertung. Keine statistische Verallgemeinerung.
Empfehlung zur nächsten Entscheidung: Informationszugang bei unabhängig
variierenden Suchgelegenheiten und Lücken analytisch prüfen. Kandidaten
erklären die Leistung vollständig. Kein Nachweis autonomer Beschaffung
oder eines besonderen Feldvorteils. Keine Anschlussserie gestartet.
