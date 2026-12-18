DEC-GRUPPIERUNG-24-EINMAL | adedf4a5-29e9-4943-b0cf-468531009105
Einmallauf verbraucht. Buchung nur gemäß GRUPPIERUNG24_ENTSCHEIDUNG.
Beide Orte erfüllen die Primärkriterien. Je acht korrekte Verweise
und 512/512 feste reale Endtreffer. Keine offenen oder falschen
aktiven Endentscheidungen, kein Ersatz und kein Fehlort.

Vor dem Feldstart für jedes Paar und jede Polarität geprüft und im
Generator vor Verbrauch bestätigt. Von 32 geraden Sechsern ergeben
16 sichtbare T-Paare, acht je Produktvorzeichen. Die Summe t x_i x_j
ist am richtigen Paar ±16 und bei jedem der 14 anderen null.
Jedes reine Paarprodukt summiert sich auf den sichtbaren Zeilen
zu null. Im Lauf je Ort 3456/3584 volle Suchen. Die 128 Lücken sind
ausschließlich die 16 planmäßig leeren T je Präfix. Null bewirkt
kein Update. Alle 1536 Testquellsuchen je Ort vollständig.

Bildung aus gemessenen Spuren
Startwort 0, kein Verweis, 30 mögliche signierte Paare. Zahl nach
jedem vollen T in allen 16 Präfixen gleich
15 7 3 3 2 2 2 2 1 1 1 1 1 1 1 1
Erste Anlage beim neunten Vollpaar, T-Angebot 17 oder 18. Bei
verschiedenen Vorzeichen von Ordnung und Polarität Kontakt 606
am Ort 1 bzw. 608 am Ort 3, bei gleichen 642 bzw. 644, ab eins.
Danach stabil. Plätze 0,1 A alt/neu, 2,3 B alt/neu, 4,5 C alt/neu.
Gebildet wurden (0,5) und (3,4) jeweils mit beiden Polaritäten und
beiden Erwerbsordnungen. Aktiv entstehen nach einem vollen T temporär
Verzeichniseinträge aus sechs Bitfolgen. Für jede Spur wird die
mit T kombinierte Folge und ihr Gegenteil gesucht. Nur genau ein
ungeordnetes Ergebnis setzt den Verweis. Keine aktiven Paarregister.
12 Pegelbits, sieben Folgen zu 16 Bit, fünf Bit Füllstand, sechs
Adressbits, Polarität und Gültigkeit ergeben 137 logische Bits
je Ort. Temporäre Verzeichnisse und Feldspeicher separat.

Auslese und Eingriffe je Ort              richtig falsch offen
Aktiv und unveränderte Kopie jeweils         512     0     0
Verweis gesperrt                               0     0   512
Polarität invertiert                           0   512     0
Zweiter Endpunkt durch A neu ersetzt         256   256     0
Passive Paarbibliothek und Korrelation je    512     0     0
Einzelspur A neu                             256   256     0
Festes Paar 0,5 mit passender Polarität       384   128     0
Festes Paar 0,5 immer positiv                256   256     0
Gelernte absolute Erwerbspositionen          256   256     0
Reine Gleichheit oder Opposition ohne T        0     0   512
Exakte und invertierte Erinnerung jeweils      0     0   512

Gesperrt wären 256 Phasenersatztreffer möglich. Umkehr kippt alle
512 Adressen. Dieselbe Funktion choose auf vier isolierten Kopien
vor aktivem Endzugriff, kein Neubilden und kein Rückfluss. Nur die
aktive Zeile ist ein Feldertrag. Jede Fortsetzung nutzt eine Kopie
des versiegelten Präfixes und zwei isolierte erste Endzeichen.
Kopien sind keine unabhängigen Wiederholungen. Die feste Polarität
aus der jeweiligen Welt ist bei 384 eine bewusst günstige Obergrenze.
Eine reine Einzelspur bleibt auch bei gelernter Vorzeichenwahl über
den ungeraden Würfel balanciert zum Ziel. Die Positionsregel merkt
die beiden Plätze in der Erwerbsfolge 0,2,4,1,3,5. Im Test je
16 Folgen 4,5,2,0,1,3 bzw. 2,4,0,3,5,1. Die Reihenfolge ist an
die Testaufzählung gekoppelt und kann Teilinformation verraten.

Grenzen
Die technische Anlage und Nutzung des Verweises ist belegt. Dieselben
Entscheidungen liefert eine vorbereitete Bibliothek. Der Entzug
betrifft diese konkrete Auslese, die gespeicherten Spuren würden
eine Rekonstruktion erlauben. Rollen, Zeitplätze, binärer Vergleich,
eindeutiger Treffer und gültige Gesetzesfamilie sind programmiert.
Keine freie Merkmalsbildung, notwendige Speicherform oder besondere
Feldleistung. Die Erstzeichen der Quellen kodieren deren Produkt
bei bekanntem Angebot. Erwerbs-f ist −A neu, volle T haben daher
t=A neu. Schon die Sichtauswahl zusammen mit A neu kann T als
Spur ersetzen. Reine paarweise Gleichheit ohne diese Information
genügt nicht. Bei sicher vollständigem Angebot könnte die Lücke
zusätzlich das Gegenteil verraten. Test-f wird unabhängig gespiegelt.
Die Nachbarhäufigkeiten aus 23 werden nicht vorausgesetzt. Über
tatsächlich angebotene Kontakte ohne Leerzeiten, leeres T als 0,
ergaben sich zwei verschiedene Histogramme benachbarter Produkte.

33.776 Kontakte bei 4+2, 101.328 Integrationen. 101,7424768 s ab
Prozessstart, intern zuletzt 101,605145 s. Spitze 56.365.056 Byte.
Ein Worker und Rechenthread. Minimum 0,636564 abgerundet, Rest
unter 3,534e−16. Messpunkte je Integration, Zweig und Abschluss,
Zwischenräume und Auslauf unsicher. 3.144.455 Byte vor README,
Abschlussreserve gewahrt. Keine Nachziehung.

Ab workspace .venv/Scripts/python.exe -B docs/gruppierung24/verify.py
erfolgreich. complete.json sichert Laufdateien, consumed.json Quellen,
Plan und Matrix. Alle 528 Blöcke geprüft und analysis.json reproduziert.
audit enthält Schlüssel (Ort, Paar, Polarität, Ordnung), Anfangsverweis,
Verlauf (Kontakt, T-Angebot, volle T, Anzahl, Verweis), Endverweis
und Tabellenbefund. rows.gz je Präfix Schlüssel, Siegel, Messzeilen,
Startwort und leerer Verweis, je Test Schlüssel, Nummer, Eltern- und
Testsiegel, Suchzeilen, Sollprodukt, Endzeilen mit vier Eingriffen.
Messzeilen wie 22, letztes Element enthält Vorentscheidung und benutzten
Verweis, bei vollem Erwerbs-T zusätzlich Füllstand, Zahl und Verweis.
