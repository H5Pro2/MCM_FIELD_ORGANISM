DEC-MERKMALSVERKNUEPFUNG-12-EINMAL | 8f517cd9-2440-4a9d-8be2-7ada5a16361b
Regulär abgeschlossen. Der vorab geforderte praktische Zusatznutzen
von C für das gemeinsame Risikomodell wird im geprüften Modell ausgeschlossen.
Brier 4 minus 5 = +0,000040780, SE 0,000030162, 95%-Intervall
[-0,000023509, +0,000105069]. Richtung offen, Obergrenze unter 0,001.
Gegenrechnung aus 256 Verlaufswerten, 16 Schichten zu je 16. Ein einziger
bestätigender Kontrast. Es wurde keine Aufnahme anhand des Risikos geändert.

Brier pro Verlauf gemittelt, kleiner besser. Modelle siehe ../MERKMAL12_PLAN.txt.
1 Konstante, 2 Reserve und Alter, 3 exponentieller Betrag, Widerspruch
zur letzten Relation und Alter, 4 gemeinsame Größen, 5 zusätzlich C.
Zelle Wechsel/Ausfall 0 oder 5% / 0 oder 25%. Einzelzellen deskriptiv.
          1         2         3         4         5
00     .108032   .095273   .094291   .093898   .093864
01     .121578   .118511   .119506   .119619   .118956
10     .228681   .182024   .182037   .182031   .182170
11     .244355   .188256   .186780   .186659   .187053
alle   .175661   .146016   .145653   .145551   .145511

65.536 Wertungsgelegenheiten, davon 16.384 ohne empfangenes x durch
Ortswahl, zugleich ohne lokale Belegung. 8.130 ohne äußeres y (überlappt).
Keine Enthaltung oder leere Bindung bei empfangenem x im Wertungsfenster.
43.044 wertbar einschließlich aller 7.975 ungelesenen der 9.707 Fehler.
Nur externe Auswertung sieht den vorhandenen verdeckten Sollwert.
Die Diagnose nutzte vor y die einzige F-Messgeschichte, auch für E.
Deskriptive Quoten nach Beobachtungen, keine unabhängigen Einzelstichproben.
C unter/ab .5: 8287/40300 (20,56%) und 1420/2744 (51,75%).
L/A unter .25, .25 bis unter 1, ab 1: 71,86%, 22,36%, 13,50%.
|D|/A analog 67,50%, 20,32%, 11,83%. Abstände 2/4/6/8/>8 Kontakte
14,40%, 14,67%, 31,83%, 34,75%, 65,48%. Bei zwei Kontakten und
mittlerer Reserve 599/3428 gegen 160/611 für niedrige bzw. hohe Konkurrenz.
In den beiden äußeren Reserveklassen war bei diesem Abstand nur je eine
Konkurrenzklasse vertreten. Vergleichbarkeit ist begrenzt. C=1-|D|/L
fasst vorhandene Größen zusammen. Der deutliche Rohzusammenhang belegt
keine zusätzliche Trennleistung über die gemeinsame Diagnose hinaus.

Kalibrierung. Beobachtete Quote und mittlere Prognose von 5 in Prozent
00 10,41/14,67, 01 12,85/21,97, 10 32,40/23,96, 11 35,27/31,84.
Gepoolt 22,55/22,58. Mittlere absolute Abweichung in festen Zehnteln,
nach Größe gewichtet, gepoolt 0,62 Prozentpunkte für 4 und 0,56 für 5.
Gegenläufige Fehler verdecken die unzureichende Übertragung des auf
der Mischung geschätzten Modells. Keine kalibrierte Sicherheit für
unbekannte Wechselbedingungen. Keine universelle Aussage über andere
Schätzer und keine kausale Nutzenbehauptung für die tatsächliche Wahl.

Empfehlung. Unsicherheitszweig hier abschließen. Nächste getrennte
Entscheidung über drei Merkmale am selben Ort mit gemeinsamem Anker und
zwei verschiedenen Paarbeziehungen. Jeweils nur zwei Messungen erlauben,
wechselnde sichtbare und fehlende Bestandteile vorab ausgleichen und
Gegenfälle mit identischen Einzelhäufigkeiten, vertauschten Beziehungen
und gleicher letzter Beobachtung einplanen. Prüfen, ob ein einziges
lokales Vorzeichenkonto Beziehungen vermischt, bevor zusätzliche Zustände
erwogen werden. Keine Umsetzung.

Aufwand. Entwicklung 129291 historische Prognosen, 8,17 s, Peak 73211904
Byte. Neue Domäne MV12-20261217-8f517cd9, 256 eigene Feldverläufe zu
320 Gelegenheiten, 81920 Gelegenheiten, 491520 äußere Messwerte,
245760 Integrationen, intern 218,03 s, Peak 46551040 Byte. Ein serieller
Worker und Rechenthread. Minimum frei .38929718, Bilanzrest höchstens
3,82e-16. Messpunktkontrollen lassen Zwischenzeiten und Auslauf offen.
fit.json Parameter und Entwicklungshashes, consumed.json Schlüssel
und Verbrauch, risk.py Steuerung, results.json Verlaufswerte, Risiken
und Kalibrierung (Abstand 10 bedeutet >8), complete.json geprüfte Hashes.
rows.jsonl.gz je Schlüssel Umwelt und Zeilen [Ort,x,p,d,Vorbestand,
fünf Risiken oder null,empfangenes y,g]. x und y als Vorzeichen.
Keine Wiederholung. Historische Daten unverändert.
