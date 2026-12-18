DEC-AUSWAHL-29-EINMAL | 7a433f75-29f7-4fc9-8904-1aec9d7994ae
Einmal verbraucht gemäß ../AUSWAHL29_ENTSCHEIDUNG.txt und ../AUSWAHL28.txt.
Isoliert tests/research_auswahl29.py. Keine Übernahme oder Nachziehung.

1. Gemessene kumulierte Treffer über 16 gleich gewichtete Folgen
Bis Takt einschließlich     144     160     176     192
Kontakte je Verfahren      2320    2576    2832    3088
Selektiv                    480     544     608     672
Einzelzellen                496     552     608     664
Fester erster Anker         480     536     592     648
Selektiv minus einzeln      −16      −8       0      +8

Je Verfahren 384 Suchfunde, 192 Treffer bei zweiten Chancen und
2320 beidseits leere Kontakte. Von den 192 ersten Chancen trafen
selektiv 96, einzeln 88 und fest 72. Auf aa,ba,ca,da,ea,fa,ab,bb
jeweils 16,0,8,8,8,8,0,0. Bei cb an 142 trafen nur die Einzelzellen
in allen 16 Fällen. Das Prüfbit wechselte bei Übertragung ohne neue
Evidenz. Erst der freie Vollfund 144 sperrte lokal in allen Pfaden
die Gruppe von c. Fest behielt den ersten Anker.

Bei db,eb,fb an 158,174,190 war die eigene Zelle vor Wahl jedes Mal
offen. Selektiv jeweils 16/16, einzeln und fest je 8/16. Exklusive
Treffer gegenüber einzeln genau acht pro Test für die intakte Gruppe
mit Richtung 3. Die gesperrte Gruppe fiel auf dieselbe Standardseite
1 zurück wie Einzelzellen. Der Vorteil gegenüber fest stammt dagegen
aus dem Verzicht auf die falsche Übertragung. Die zweite Chance
erzeugte keine Differenz. Insgesamt 24 gerettete minus 16 verlorene
Treffer. Der dritte Test überschritt hier die Gewinnschwelle.

Pfadverteilung selektiv minus einzeln
−1 auf zwei, 0 auf sechs, +1 auf sechs, +2 auf zwei Pfaden.
Also acht Gewinne, sechs Gleichstände und zwei Verluste. Die Formel
je Tupel lautet Anzahl der von C verschiedenen Zeichen unter D,E,F
minus eins. In analysis.json enthält exclusive je Tupel die genauen
Kontakte beider Seiten, cumulative die obigen vier Stände pro Pfad,
primary und second die Chancen in Zeitfolge, reads die Lesequelle
vor jedem Test mit Ort und Abstand. p und m bedeuten + und −.

2. Gleichwertigkeit und Grenzen
verify.py rekonstruierte die direkte Tabelle allein aus den eigenen
Messungen und prüfte die gemeinsame Richtung durch Vergleich aller
passenden Belege bei jeder Auslese. 3088/3088 logische Kontakte
mit gleichem Grundwert und Angebot einschließlich Prüfbit. Dies ist
eine passive Prüfung ohne zusätzlichen Feldlauf. Die Ankertabelle
benötigt 37 statt 41 logische Bits bei erneuter Durchsicht von bis
zu sechs Zeilen. Einzelzellen 37, feste Anker 41. Auch jüngster Anker
pro Gruppe und das Produkt aus C und dem Vergleichszeichen des
Testwertes ergeben hier dieselben Testziele. Keine Aussage über
freie Kategorienbildung oder unbekannte Umweltverteilungen.

Nur analytisch nach 28, n negative Vergleichswerte und H Mitglieder
außerhalb der Konfliktgruppe unter den drei Tests. Bei bloßer lokaler
Ausnahme trifft fest 45−n, selektiv 42−n+H und einzeln 43−n. Dann
kann die Sperre schaden. Fehlt bei breiter Änderung nur 144, fehlen
den übertragenden Regeln die direkten cb-Belege. Selektiv 44−n
abzüglich eins falls H<3, einzeln 45−n−H, fest 41−n+H. Leere ist
keine Bestätigung. Solche Gegenfälle wurden nicht ausgeführt.

3. Präfixe und Nachweise
matrix.json sichert Außenfolgen und Sicht. Je Baum beginnen die
Dateien mit single_ oder both_ und dem bisher bekannten Tupelpräfix.
Leeres Präfix 0–45, ein Zeichen 46–61, zwei 62–77, drei 78–93,
vier 94–192 bei single bzw. 94–143 bei both. Jede Verzweigung
verwendete eine vollständige serialisierte Zustandskopie. Der
Ausgang blieb unverändert. Gleiche Außenfolgen vor jeder Verzweigung
vorab geprüft. Für both wurde pro Kontakt der zweite Übergang samt
Zustand, Leseprotokoll und Angebot auf Gleichheit geprüft. Ab 144
getrennte Kopien local_ und fixed_ je Tupel bis 192. parts gibt
die jeweilige Dateifolge an. Gemeinsame Abschnitte zählen für den
Verbrauch einmal. Die Pfade sind keine unabhängigen Wiederholungen.

94 Messdateien, 1854 + 1070 + 2×784 = 4492 berechnete Kontakte,
13476 Integrationen. consumed.json sichert Quellen und Verbrauch,
measured.json das Messende vor Auswertung. SHA-256 aller Einträge
in consumed und complete separat geprüft. README nach Abschluss.
Nur exakte Gleichstände bei 0, keine weiteren Margen bis 1e−12.
Min G >0,02212670, relative Spreizung <0,00000599, Zulassung eins,
Minimum frei >0,54404274, Bilanzrest <3,37e−16. 18,785 s mit Start,
intern 18,655 s aufgerundet, Prozessspitze 50319360 Byte,
14508126 Byte vor README. Messpunktkontrollen lassen Zwischenräume
und Prozessauslauf unsicher.
