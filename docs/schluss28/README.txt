DEC-SCHLUSSFOLGERUNGEN-28-EINMAL | 06167b1b-b02a-4750-9193-b93de756f1c3
Alle primären Bedingungen erfüllt. Zahlen je Ort identisch.
40 vollständige Trainingspaare aus fünf Präfixen je Ort. Hauptteil
64 Situationen, je ein direkter Zugriff und zwei getrennte YZ-Enden.
Regel            Y/Z     direkt  fest   offen  Ersatz  YZ gesamt
Nutzen           32/32   32      64     64     32       96
fest Y           64/0    32      32     96     48       80
fest Z            0/64   32      32     96     48       80
blind halb       32/32   32      32     96     48       80
Wechsel          32/32   32      32     96     48       80
Einzelunsicherheit 64/0  32      32     96     48       80
Spätwerttabelle  32/32   32      64     64     32       96
Keine falsche feste Antwort, kein Fehlort. Direkt je 32/64 aus
gewähltem Zweig ohne Verdopplung. Später je 128 Angebote. 32 mehr
richtige Festlegungen verdrängen 16 Ersatztreffer. Bei Mittelung
über Y insgesamt 1,25 gegenüber 1,125 Treffern je Situation.
Grenzfall beide erhalten je Ort und Verfahren 8/16 unmittelbar,
32/32 Enthaltungen mit 16 Ersatztreffern, kein fester Schluss.

Aus vollständigen eigenen Paaren gelernt sind die beiden Spätwerte
je Pfad, geordnet nach frühem Produkt. Vorgegeben sind Zeitpunkt-
zuordnung durch gemessene Grundpulse, mögliche Funktionen (Erhalt
oder Konstante), gleiche Einzelunsicherheit, Rezeptorformat und
Auslese durch Konsens. Am Wahlkontakt allein liefert Slot −1 Y
oder +1 Z mit Vorzeichen oder Null. Nur der ausgewählte Wert fließt
ein. Die Wahl verwendet keine spätere Aufgabe. Beide Pfadkopien
berechnen vor dem zweiten Zugriff denselben Wahlvektor, anschließend
zählt je Regel nur die zugehörige Fortsetzung, blind je die Hälfte.
Nutzen wählt den eindeutig variablen Pfad, bei Gleichstand Y.
Wechsel hält den letzten erfolgreich geprüften Pfad bzw. wechselt
bei letzter Null. Einzelunsicherheit immer gleich, Bindung an Y.
Unterschiedliche gelernte Spätwerte reichen als einfache Erklärung
vollständig aus. Kein absoluter Vergleich mit 26, keine allgemeine
Planung, Strukturentdeckung oder besondere Feldüberlegenheit.
Empfehlung: Spezialfall abschließen. Für einen weitergehenden Nachweis
müsste die spätere Relevanz bei gleicher Variabilität beider Pfade
aus eigenen Beobachtungen unterscheidbar sein.

tests/research_schluss28.py, PLAN.txt, matrix.json, consumed.json.
rows.gz je Präfix Ort, Welt, Siegel, Folge und Zeilen. Dann 32
Pfadblöcke mit Ort, Welt (erhaltener Index 0/1 oder 2 für beide,
Konstante), Fall (A,B als Zeichen, Sicht Y,Z), Zweig, beiden Siegeln,
Folge, Zeilen, Zielprodukt und beiden Endzeilen. Messzeile Pegel,
Pfad, Ort, x, Prognose, Adresse, y, Erwerb, lokaler Speicher,
lokale Feldwerte, Scores, Bestand, f, Vorentscheidung. Am Wahlkontakt
auch Regelvektor gemäß matrix.arms. verify.py aus workspace prüft
complete.json, alle 330 Blockhashes und analysis.json rein lesend.
2550 Kontakte, 7650 Integrationen, 8,85 s ab runpy-Aufruf, 42614784
Byte Spitze, Minimum 0,660489, Rest <2,960e-16. Interne Uhr ab
Moduleinstieg. Interpreterstart, Zwischenpunkte und Auslauf nicht
vollständig erfasst. Buchung SCHLUSS28_ENTSCHEIDUNG nur referenziert.
