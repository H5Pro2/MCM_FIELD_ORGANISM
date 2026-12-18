DEC-VERLAESSLICHKEIT-29-EINMAL | 18.12.2026 | verbraucht
Auftrag 3a6b612a-1e0c-495f-86b8-8fe3811b170a

Ergebnis
Das gespeicherte erste Fehlwahlsignal bewirkte über die Halbierung bei
126 eine andere Wahl bei 146. Das Viererfenster wählte auf beiden
Folgen an allen 151 Kontakten denselben Ort wie V. Bei gleicher
Gewichtung der Enden erzielen alle Verfahren 107/302 Funde.

Bilanz für 11001101010 und Schlusszeichen z
Regel z   Ort146   Erwerb  146+150   Gesamt/151   Warn-Brier
W     0      1       13      1+1        54        0,281955
W     1      1       13      0+1        53        0,305764
4     0      3       13      0+1        53        0,293009
4     1      3       13      1+1        54        0,293009
V     0      3       13      0+1        53        0,293009
V     1      3       13      1+1        54        0,293009

Je Pfad zusätzlich 38 Suchfunde einschließlich 149 und Erstfund 6.
Bis 145 tatsächlich 51 Funde. Erwerb umfasst elf Abschlüsse und
zwei Wiederverwendungen nach richtigen Erstwahlen in Block 4 und 6.
Bei Erfolg 146 folgt direkte Nutzung 150, sonst erst dort Auflösung.
Je 12/12 geschlossen, davon sechs Warnungen, null offen. Je nach
54 oder 53 Funden 3 oder 2 richtige Erstwahlen unter sechs Warnungen
und ebenso viele unter zwölf insgesamt. 321/906 logische Funde mit
geteilten Präfixen, keine unabhängigen Stichproben. Keine Abweichung
von den vor Messbeginn berichtigten Prognosen.

Wirkungsweg
Y bewertet die ursprüngliche Richtung d, good die ausgeführte
Erstwahl. Nur der passende eigene Vollfund vor Zellschreiben zählt.
Warnblöcke 2,4,6,8,10 liefern Y=00011 und good=01100 bei vorherigen
q=1/2,1/3,1/4,1/5,2/6. Brier gegen Y bis dahin 0,301611.
V-Spur nach Buchungen 10010. Die bestätigte Fehlwahl bei 102 bleibt
über Block 9 und die Leere 122 gespeichert. Fund 126 an 1 nach
Erstwahl 3 bestätigt d=1, widerlegt aber die Wahl. V nimmt das Urteil
auf und halbiert (richtig,falsch) von (2,3) auf (1,1), Spur gelöscht.
Block 11 lässt diese Zählung stehen. Bei gleicher Richtung und Warnung
nach 142 und Direktwert +1 erhält W aus (2,3) q=3/7, V aus (1,1)
und 4 aus 0011 jeweils 1/2. Gleichstand folgt d. Schluss-Brier allein
für W bei z=0 bzw. 1 ist 9/49 bzw. 16/49, für V und 4 jeweils 1/4.
Der kleine mittlere Brier-Vorteil bringt keinen mittleren Mehrfund.

Kontrollen V0, separat
Nur Spur nach Messung 126 vor Bewertung gelöscht. Gleiches Y und
good, keine Halbierung, (2,3), Spur neu gesetzt. Die Vormerkung
wechselt von -1 auf +1. Bei 146 beträgt die gerichtete Kantendifferenz
in 10^-5 Einheiten +3,705309 statt -1,687090, Score-Differenz
-8,198620e-7 statt +3,732972e-7. Ort 1 trifft statt Ort 3.
Sofortige Rückgabe reproduziert alle 21 Datensätze 126–146 exakt.
Späte Inversion vor Wahl 146 erhält Vormerkung und Kanten, Ort 3
verfehlt unverändert. Damit sind Vormerkung und Kanten spät gemeinsam
erhalten, ihre Einzelwirkungen bleiben ungetrennt. Kein Nachweis
einer erkannten Umweltänderung, allgemeiner Überlegenheit oder der
Verteilungswerte aus 28. Keine Architekturübernahme.

Nachweis
PLAN.txt bewahrt den Summenfehler der ersten integrationsfreien
Vorprüfung und die Berichtigung vor Start. Nur Gesamtsummen korrigiert,
Blockprognosen unverändert. Vollständige Vorprüfung danach bestanden.
consumed.json dokumentiert Quellen und Verbrauch, copies.json die
Kopien und Eingriffe. paths.json enthält je Regel prefix bis 145 und
Suffix 0/1 ab 146 sowie Vearly, Vback, Vlate. measured.json sichert
Messende vor Auswertung, matrix.json und analysis.json die Auswertung.
Hashes aus complete.json nachgelesen und bestätigt. Kantenrekursion
und Ortswahl an den Prüfkontakten anhand der Rohdaten nachgerechnet.

3×156 + 2×21 + 1 = 511 Kontakte, 1533 Integrationen, ein serieller
Worker und Rechenthread. Intern 2,496 s von 25, extern 2,617 s von 30,
Spitze 48 263 168 Byte von 256 MiB. Messpunktkontrollen decken
Zwischenräume und Auslauf nicht lückenlos ab. Ressourcenminimum
0,4881597, größter Bilanzrest 3,169e-16 unter 1e-12, Zulassung 1,
kleinste absolute Entscheidungsmarge 1,98979e-11. Belegordner unter
4 MiB einschließlich 1 MiB Reserve. Kein weiterer Lauf.
