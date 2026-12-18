DEC-AUSWAHL-21-EINMAL | 73fd350c-e002-4eda-afb1-be3302b16c8a
Verbraucht gemäß ../AUSWAHL21_ENTSCHEIDUNG.txt. Isolierter Lauf
tests/research_auswahl21.py. Keine Übernahme oder Nachziehung.

1. Tatsächlicher Ertrag
Je Arm vier unabhängige fortlaufende Messpfade mit je 333 Kontakten,
36/36 Suchfunden, 24 freien Chancen und 273 beidseits leeren Takten.
Sieben Bits erreichten 230/1332 gegen 192/1332 für Regel 19. Von 38
zusätzlichen Treffern stammen 24 aus Gleichheit und 14 aus Konflikten.
Die erste und zweite freie Wahl sind je sechsmal je Bedingung möglich.
Alter bezeichnet bei Konflikt den Rang des außen relevanten Inhalts
unter X und Y ohne D. Bei Gleichheit ist der Rang nicht trennbar.

Arm/Pfad    Gesamt   gleich 1/2   Konflikt 1/2    älter   jünger
select7X5     58        6/6           4/6           7/8     3/4
select7X6     58        6/6           4/6           6/8     4/4
select7Y5     57        6/6           3/6           3/4     6/8
select7Y6     57        6/6           3/6           4/4     5/8
entriesX5     48        3/3           3/3           4/8     2/4
entriesX6     48        3/3           3/3           4/8     2/4
entriesY5     48        3/3           3/3           2/4     4/8
entriesY6     48        3/3           3/3           2/4     4/8

X zuerst bei 18 gebunden, Y nach Fehlwahl 18 bei 20. Beide Änderungen
kosteten je Pfad je einen ersten Zugriff. Bestätigung der Gegenklasse
und Rückkehr früh bei 136 und 244, spät bei 160 und 276. Nach früher
Rückkehr trafen beide Pfade bei 274 und 276 im nächsten Konflikt.
Nach später Rückkehr folgten nur Gleichheiten. Die zehn verfehlten
Chancen sind vollständig durch Anfang und Änderungen erklärt.
Regel 19 sah bei jeder Suche dasselbe positive Inhaltsbit, band bei
18 für X bzw. 50 für Y die Richtung 1 und blieb dort. Vorher entschied
bei freien Kontakten der Gleichstand für 1. Keine wechselnde Bindung.

2. Isolierte Kopien von select7X5, Zeile 6
Y+ bei 141, X− bei 145, D bei 149. Inversion von Y nach identischer
Messung bei 149 änderte das nächste Angebot von 0→1 auf 0→3.
Bei 158 änderte sich q03−q01 von −1,17102e−5 auf +3,54070e−5,
Score 3 minus 1 von −2,59108e−7 auf +7,83440e−7, Wahl 1 auf 3.
copy1 traf 1/10 einschließlich D, copy2 nach sofortigem Rücktausch
2/10 mit exakt gleicher Originalfolge. copy3 invertierte erst vor
158 bei erhaltenen Kanten, unverändert Wahl 1 und 1/1. Das ältere
Zeichen wirkte über frühere Angebote. Die Inversion änderte zugleich
Konflikt zu Gleichheit und damit auch den Verlauf des Prüfbits.
Sie isoliert keinen ausschließlichen Beitrag der Bindungsvariable.

copy4 verschob 158,160 auf 160,162. Bei 158 blieb Ort 1 leer,
bei 160 verfehlte Ort 3 das Angebot, bei 162 traf 1. Damit 1/5
statt zwei Funden im ursprünglichen Fenster. copy5 entfernte nur
158, mit exakt derselben Folge einschließlich 160 wie copy4.
0/3 statt 2/3, davon ein entfallenes Angebot und ein Folgeverlust.
In beiden Fällen Prüfbit 0→1→0 über die freien Leerzugriffe,
Bindung Y durchgehend. Die fünf Kopien zählen separat 5/29.

3. Reichweite
Ohne Übertrag muss bei gleicher aktueller Zeilensicht bis zur ersten
Konfliktwahl dieselbe Handlung in beiden Startwelten erfolgen. Je
Wechselplan sind diese Ziele gegensätzlich. Selbst mit perfekter
zweiter Wahl nach Zugriff auf eigene Messungen ergeben sich 144
Suchfunde + 48 Gleichheit + 12 erste + 24 zweite Konfliktfunde = 228.
230 übertrifft diese Schranke um zwei. Sie gilt nur bei tatsächlich
identischer verfügbarer Vorgeschichte innerhalb der Zeile ohne
übertragene Information, auch ohne verräterische Restkanten oder
Weltkennung. Übertragende Wechselregeln sind nicht ausgeschlossen.
Ein fester Rang, jüngster Nutzfund, Negation des vorletzten oder
ein vom jüngsten Fund dominierter Nachhall ohne Rückmeldung schaffen
bei Konflikt höchstens die Hälfte über die Spiegelung. Ein einfacher
Prüfwechsel erklärt die zweite Chance. Eine Tabelle mit denselben
zwei ternären Inhalten, Bindung und Prüfbit ist gleichwertig.
Reichere Beträge, bekannte Klassen und Polarität, X als Startannahme,
Prüfparität und der volle D-Reiz als möglicher Taktgeber bleiben
Vorgaben. Erworben wurde die wirksame Klassenauswahl. Beide Inhalte
bleiben verfügbar. Kein Nachweis selbstständiger Kategorienbildung,
selektiven Löschens oder einer notwendigen Speicherform.

4. Prüfung und Grenzen
matrix.json sichert die Sichtprüfung, consumed.json die Quellen vor
Verbrauch, measured.json das Messende vor Auswertung. verify.py prüft
Rohwerte, Übergänge und neue Zustände. analysis.json enthält die
Einzelentscheidungen an Angeboten und Zustandswechsel. Alle Hashes
aus consumed und complete separat nachgeprüft. README nach Abschluss.
Exakte Gleichstände einschließlich Suche bei select7 0–1, entries X
0–18 und Y 0–50, keine weiteren Abstände bis 1e−12. Keine Gleichstände
in Kopien. Min G 0,02212668 abgerundet, relative Spreizung <0,00000757,
Zulassung durchgehend eins. Minimum frei 0,63892818 abgerundet,
maximaler Bilanzrest 3,018e−16 aufgerundet.
2693 Kontakte, 8079 Integrationen, 10,284 s einschließlich Prozessstart,
intern 10,165 s, Spitze 49688576 Byte, Belege vor README 7896395 Byte.
Messpunktkontrollen lassen Zwischenräume und Prozessauslauf unsicher.
