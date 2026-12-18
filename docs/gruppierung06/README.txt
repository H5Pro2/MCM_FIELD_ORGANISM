DEC-GRUPPIERUNG-06-EINMAL | 347816ce-c9ba-4c99-bcc0-bd4449cca9f3
Alle primären Ziele erreicht. Ergebnisse je Ort identisch.
15/15 korrekte Aufteilungen samt Anzahl vor der Verzweigung.
Je Gruppenanzahl 1,2,3,4 entsprechend 1,7,6,1 Geschichten und
12,84,72,12 echte feste Endtreffer. Je Paar 30/30, insgesamt
180/180 ohne Ersatz, Fehler oder Enthaltung. Keine Fehlorte bei
nichtleeren Angeboten. Präfixe 1620/1800 volle Suchkontakte
(108/120 je Geschichte), Fortsetzungen 1260/1260. Pro Doppel
ein erwarteter fehlender zweiter Wert. Keine unabhängigen
Wiederholungen durch Kopien.

Erstmals eindeutige Gruppenzahl nach 3,4,5,6 vollständigen T
in jeweils 4,2,5,4 Geschichten. Erstmals eindeutige Aufteilung
ebenfalls 4,2,5,4 zum jeweils selben Kontakt. Ort 1 Kontakte
114–238, Ort 3 116–240, ab eins. analysis.json timing enthält
beide Zeitpunkte separat je Welt (Kontakt, volle T). Externe
Bestimmung aus den bis dahin lokalen Belegen. Jede unentschiedene
Komponentenbeziehung erlaubt bei diesen reinen Gleichheits- und
Trennungsbedingungen auch eine Fusion statt vollständiger Trennung.

Passive Vorhersagen                richtig  falsch  offen
vollständige Trennung                120      60      0
jüngstes A                            60     120      0
strikt zwei Klassen                   84       0     96
vollständige Referenz                180       0      0
direkte Überschreibtabelle           180       0      0
ohne beide direkten Belege           132       0     48

Auslassung nur auf den sechs direkt gespeicherten Kanten. Den
betreffenden Eintrag vor jeder Schließung löschen. Weder Werte,
Zeitpunkte, Erfolgshälften noch Feldzustände werden dabei genutzt.
Je Paar 11/15 Aufteilungen über andere Beziehungen bestimmbar,
22 richtige Antworten. Bei isolierter Zweiergruppe oder zwei
Einzelgruppen jeweils zwei Aufteilungen je Paar offen (die beiden
übrigen Muster zusammen oder getrennt), acht offene Antworten.
Keine fiktiven Treffer. cuts gliedert nach Ort/Anzahl/Paar/Regel.

Aktiv ein gepackter Integer je Ort. Bits 0–11 direkte Beziehungen
01,02,03,12,13,23 (0 offen,1 gleich,2 getrennt), 12–19 Werte,
20–23 Kontext (je 0 unbekannt,1 minus,2 plus), 24–31 zwei A
mit Gültigkeit, Muster und Vorzeichen, Bit 32 Konfliktsperre.
33 logische Bits, keine Minimalitätsbehauptung. Python-Integer bis
32 Byte, kleines Dictionary für bis zwei Orte 224 Byte flach in
dieser Umgebung. Komponenten temporär. Feld, Phasensteuerung,
versiegelte Kopien, externer Generator, Messzeilen und nachträgliche
Referenz separat im Prozess. Keine Historie als Ausleseeingang.

Vorgegeben sind Rollen, Kontextbildung, stabiles Überschreiben,
Vergleich der letzten beiden A und Rücklesen, Transitivität und
passgenaue Suchangebote. Richtung vor Zugriff zugänglich. Nur volle
eigene Produkte bestimmen die Kanten. Keine vorgegebene Gruppenzahl
oder festen Anker. Erste Zeichen verraten bei A,B,C wegen negativem
zweiten Wert schon das Produkt. Die erfolgreiche T-Hälfte und feste
Reihenfolge erlauben eine Positionstabelle. Für den Endtest genügt
sogar das direkte Überschreibbit zum letzten negativen Schreiber.
Die aktive Vollmatrix erfordert daher keine transitive Ergänzung.
Kein Nachweis freier Strukturbildung oder besonderer Feldleistung.

30 Präfixe, 180 Fortsetzungen, 360 isolierte Enden. 24810 Kontakte,
74430 Integrationen, 75,346 s extern inklusive Prozess, intern
75,207 s vor Abschlussdatei. Spitze 51023872 Byte, Minimum 0,636530,
maximaler Rest 3,523e-16 gerundet. Ein Worker und Rechenthread.
Kontrolle je Integration, Zweig und Abschluss, Zwischenräume und
Auslauf unsicher. Nur Buchungsreferenz GRUPPIERUNG06_ENTSCHEIDUNG.

Prüfung aus workspace mit .venv/Scripts/python.exe -B docs/gruppierung06/check_saved.py
Das versiegelte verify.py erzeugte im Lauf die Auswertung korrekt.
Beim separaten Direktaufruf überschreibt der Zähler d die Pfadvariable
im letzten Dateivergleich. Das nachträgliche rein lesende Hilfsskript
prüft die Abschluss-Hashes, führt die versiegelte Auswertung im
audit-Modus aus und vergleicht außerhalb deren Namensraum erfolgreich
mit analysis.json. Keine Änderung der Originale, keine Wiederholung.
matrix.json enthält Sollangebote und Schlüssel Ort/Aufteilung.
rows.gz enthält 210 JSON-Zeilen, je Schlüssel Präfix mit Siegel und
Messungen, dann je Paar Schlüssel, Paarnummer ab eins, Eltern- und
Zweigsiegel, Messungen, Sollprodukt, Enden. Messzeile Grundwert,
Richtung, Ort, erster Wert, Vorhersage, Adresse, zweiter Wert,
Felderwerb, lokales Zustandswort nach Zugriff, lokale Werte,
Scores, Bestand, Feldwert und Vorentscheidung.
