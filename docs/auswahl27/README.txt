DEC-AUSWAHL-27-EINMAL | 38bb71d8-9b29-4435-8198-22aec120a100
Verbraucht gemäß ../AUSWAHL27_ENTSCHEIDUNG.txt und ../AUSWAHL26.txt.
Isoliert tests/research_auswahl27.py. Keine Übernahme oder Nachziehung.

1. Tatsächlich gemessene Vollfunde
Je Verfahren acht Verläufe zu 161 Kontakten einschließlich 121
beidseits leeren Takten, 20 Suchtreffern und 20 freien Gelegenheiten.
p steht für +, m für −. Reihenfolge ppde, pped, pmde, pmed,
mpde, mped, mmde, mmed. Jeweils C,D und dann die Testfolge.

Verfahren   Treffer je Verlauf          Summe/1288   frei/160
local       35 35 35 35 34 34 34 34        276         116
global      34 34 34 34 33 33 33 33        268         108
fixed       34 34 34 34 33 33 33 33        268         108
single      35 35 35 35 34 34 34 34        276         116

Treffer von je acht bei   126   128   142   144   158   160
local                       0     8     8     8     8     8
global                      0     8     4     8     4     8
fixed                       0     8     4     8     4     8
single                      8     8     4     8     4     8

Die selektive Regel gewann auf jedem Pfad genau einen Treffer gegen
global und fest. Die Einzelzellen ersparten sich den Übertragungsfehler
bei 126 und verloren denselben Betrag an späteren Erstzugriffen.
Gleichstand auf jedem Pfad. Die zweite Testzeile ist kein unabhängiger
Erstnachweis. Das Gegenteil der ersten richtigen Seite würde ausreichen.

2. Mechanismus und Eingriffe
Bei 126 blieb nach Fehlzugriff der übertragenden Arme der gemeinsame
Bestand (−1,−1). Nur das Prüfbit kippte. Bei 128 erst erreichte die
Messung Ort 1. Lokal und global vermerkten den Konflikt für C mit
Code 2, fest behielt den ersten Anker. Global sperrte die Auslese
beider Gruppen. Direkte Zellen hatten überall Vorrang.

localppde, jeweils offene direkte Zelle, Prüfbit null. Die Kopien
gingen aus getrennten Originalzuständen hervor. Jeweils gleiche
Ausgangsbestände, Messung und Aktualisierung am frühen Eingriff.
Bei 141 überbrückte copy142_1 die Sperre nur beim Schreiben mit ab.
Das Angebot wechselte von 0→1 auf 0→3. Score 3 minus 1 bei 142
wechselte von −2,56123e−7 auf +1,86411e−7, Wahl 1 auf 3.
Bei 157 entzog copy158_1 den intakten gemeinsamen Zugriff nur beim
Schreiben. Angebot von 0→3 auf 0→1. Abstand bei 158 von +2,32107e−7
auf −2,10426e−7, Wahl 3 auf 1. Beide frühen Eingriffe kosteten
je einen Treffer. Die unmittelbaren Rücktausche (_2) reproduzierten
die vollständigen Originalzeilen exakt. Die späten Eingriffe (_3)
setzten die geänderte Leseregel vor der Wahl bei erhaltenen Kanten.
Beide Abstände und Wahlen blieben gleich. Der Fokus liest die Kanten.
Nach dem Fund galt bereits der direkte Vorrang. Je Stelle 0/2, 1/2
und 1/1, zusammen 4/10 separat.

3. Reichweite und analytische Gegenfälle
Die Ankertabelle mit Konfliktprüfung kann aus den zehn direkten
Zellen bei Bedarf dasselbe Ergebnis ableiten, 33 statt 37 logische
Bits einschließlich Fenster, IDs und Prüfbit. Ohne Prüfung entspricht
der erste Anker hier fixed. Auch der jüngste Anker der jeweiligen
Gruppe oder Gleichheit des Vergleichszeichens mit dem von c löst
diese Testentscheidungen. Die gemeinsame Fortsetzung, Zweierfenster,
Vorrang und Standardseite sind Vorgaben. Kein Beleg freier Bildung
der Kategorienregel oder genereller Überlegenheit.

Nur analytisch gemäß 26 Abschnitt 5, n=2 bei C+, sonst 3.
Bei lokaler Ausnahme bleiben beide Testziele negativ. Erwartete
Treffer lokal 36−n, global 35−n, fest 37−n, einzeln 36−n.
Fehlt bei breiter Änderung nur 128, erhalten die übertragenden Arme
keinen Widerspruch, je 35−n. Einzelzellen hatten 126 bereits einen
Vollfund und erreichen 36−n. Fehlen beide Chancen, alle 35−n.
Ein einzelner Gegenbeleg legt die Reichweite der Änderung nicht fest.

4. Nachweise und Aufwand
matrix.json sichert Eingänge und Sicht. Pro Verfahren und C,D einmal
0–128, etwa localpp.json. Zwei separat kopierte Fortsetzungen 129–160,
etwa localppde.json und localpped.json. Keine gemeinsame Messung
zwischen Armen. Für Pfaderträge Präfix je Fortsetzung mitgezählt,
für Verbrauch nur einmal. 16×129 + 32×32 + 10 = 3098 Kontakte,
9294 Integrationen. consumed.json sichert Quellen vor Verbrauch,
measured.json das Messende vor Auswertung. verify.py prüfte Übergänge,
Zellwerte, Präfixanschlüsse und Dateihashes. analysis.json enthält
Einzelbilanzen und Lesewege. Alle Hashes aus consumed und complete
separat geprüft. README nach Abschluss.
Nur exakte Gleichstände bei 0, keine weiteren Margen bis 1e−12.
Min G >0,02212670, relative Spreizung <0,00000599, Zulassung eins,
Minimum frei >0,54404274, Bilanzrest <3,27e−16. 12,792 s mit Start,
intern 12,669 s, Spitze 47443968 Byte, 9870371 Byte vor README.
Messpunktkontrollen lassen Zwischenräume und Prozessauslauf unsicher.
