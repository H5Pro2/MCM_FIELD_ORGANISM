DEC-SCHLUSSFOLGERUNGEN-20-EINMAL | 75955f2f-cc77-4741-960e-d039f1fe769c
Alle vorab festgelegten Teilziele erfüllt. Deterministischer Nachweis.
Je Ort identisch. Nur Filter aktiv. Kosten XZ ohne neutrale Kontakte.
Fall      Geschichten  XZ voll/Angebot   Endtreffer   davon Ersatz  offen (Enden)
start       16             48/96            32/32          0          0
noP         16             32/96            16/32         16         32
noQ         16             32/96            16/32         16         32
edit         8             32/64            16/16          0          0
stable       4             16/32             8/8           0          0
Kein Fehlort bei Diagnose oder Endangebot, keine falsche feste
Endprognose. Beide Auslassungen immer genau zwei mögliche Lagen,
wahre Lage enthalten. Insgesamt 112 richtige feste und 128 offene
Endentscheidungen, 64 zufällig passende Ersatzadressen (deterministisch
balanciert). 320 Vollpaare bei 768 XZ-Angeboten. Die zwei Endzeichen
sind eigene Kopien desselben Zustands, keine unabhängigen Verläufe.

Start eindeutig nach Puls 31, Ort 1 Kontakt 122/126, Ort 3 124/128,
je acht Geschichten pro Zeitpunkt, ab Transfer einschließlich.
Edit jeweils ein Konfliktreset, danach 31 weitere Pulse, insgesamt
43. Ort 1 Kontakt 158/162 und Ort 3 160/164 je vier Geschichten.
Je Ort Verlust und Zusatz separat 8/8 Endtreffer. Latenter Strom
mit zusätzlichem ungelesenem Puls bzw. entfernter zweiter Auslenkung
gegenüber Sensorstrom. Bei Pause durchgehend richtige Lage ohne
Reset. Beide Basen je Rang 16, unverändert gegenüber versiegeltem
Präfix. Kein Rückschreiben aus erschlossenen oder fehlenden Werten.

Im Kern je Ort passiv 16/32 für jede Kontrolle gate,p,q,products,
change,count,pause,rolling. Selbst externe optimale Tabellen je
Informationsmenge in analysis.bounds erreichen nur 16 einschließlich
Zeitpunkten der erfolgreichen Hälften und aller Fenster mit einem
Produkt. XOR und explizite Altersliste erzielen 32/32, auch bei
Störungen und Pause alle Treffer. Die XOR-Auslese erkennt die beiden
vorgegebenen Fensterfamilien im gemessenen Verlauf. Sie erklärt die
Endantwort ohne vollständige Phasendiagnose. Bei genau zwei möglichen
Störungen genügt sogar invertiertes p (p selbst 0/16). Die Notwendigkeit
zweier informativer Messungen ist nur im balancierten Startkern gezeigt.
Kein Beleg für freie Gruppierung, unbekannte Länge oder freie Suche.
Doppelangebote begünstigen Vollmessungen. Empfehlung: analytisch prüfen,
ob reale Übergänge bei unbekannter Länge konkurrierende Längen und
Phasen trennen, und wann bloße Teiler ununterscheidbar bleiben.

tests/research_schluss20.py, matrix.json, PLAN.txt, consumed.json.
rows.gz je Ort Präfix, dann 60 Geschichten mit Fall, beiden Siegeln,
Angeboten, Messzeilen, Zielprodukt und zwei Endzeilen. Messzeile
Pegel, Pfad, Ort, x, Prognose, Adresse, y, Erwerb, Spur, lokaler
Zustand, Scores, Bestand, f, Vorentscheidungen in Matrixreihenfolge.
Transferspur Fenster, Altersmaske, passive Altersliste, Zähler,
Pause, Pausenzähler, passive Vollmessungen, Resetanzahl. Aktiver
logischer Bedarf neun Bits Fenster, vier Füllstand, fünf Altersmaske
plus alte Basis bis 544 Bit. Keine physische Bitpackung. Python-
Objekte und passive Kontrollen in Gesamtspitze enthalten. verify.py
aus workspace liest nur, prüft complete.json, 122 Blockhashes und
analysis.json. Keine erneute Ausführung des Starters.

22200 Kontakte, 66600 Integrationen, 66,07 s ab runpy-Aufruf,
46653440 Byte Spitze, kleinste Ressource 0,785478, maximaler
Bilanzrest 3,112e-16 gerundet. Interne Messung ab Moduleinstieg.
Interpreteranlauf, Messzwischenräume und Auslauf nicht lückenlos
erfasst. Buchung laut SCHLUSS20_ENTSCHEIDUNG. Keine Anschlussserie.
