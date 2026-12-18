DEC-VERLAESSLICHKEIT-20-EINMAL | f7d2443f-19a3-4778-87d3-a3b25cd3e932
18.12.2026 | Einmalfreigabe verbraucht

1  Messung
192 von 192 Wortbilanzen entsprechen VERLAESSLICHKEIT19 Abschnitt 3.
Keine Prognoseabweichung. Je Verfahren 1920 Funde auf 5056 logischen
Kontakten. Je 1280 Suchfunde, 64 Erstfunde, 480 Erwerbsfunde über die
ersten fünf Blöcke und 96 Schlussfunde. Je 384 Prüfungen, davon 192
sofort geschlossen und bei der zweiten Gelegenheit direkt genutzt,
192 erst beim zweiten Zugriff geklärt. Alle 384 zweiten Zugriffe voll.
Schlussblock je 32 direkte Nutzungen und 32 nachgeholte Abschlüsse.
Bei M/111101 war 78 direkte Nutzung der 3, bei M/001101 Nachprüfung.

Verfahren  bestimmt  richtig  Ersatz  davon sofort voll  offen am Ende
M             264      132      120          60                0
E             384      192        0           0                0
L             320      160       64          32                0

E hat eine feste Antwort auch bei ungesetztem Bit. Darunter sind 64
Startentscheidungen ohne Erfahrung, davon 32 Treffer. Zählt man diese
als Ersatz, verbleiben 160/320. L startet ohne letzten Vergleich,
M ersetzt bei Gleichstand. Bei allen Verfahren ist die bedingte Quote
unter sofort geklärten bestimmten Urteilen 100 Prozent, nach vollständiger
Klärung 50 Prozent. Leere ändert keinen Erfahrungswert. Die passive
Differenz aller gemessenen Änderungen und Bestätigungen entsprach
durchgehend dem M-Saldo. Die Kopien sind keine unabhängigen Stichproben.

2  Externe Gewichtung nach Messende
Je Zeile erst Erwerb, dann Schlussblock, dann Gesamt inklusive Basis 21.
Modell     M                              E                              L
F     7,5 / 1,5 / 30                7,5 / 1,5 / 30                7,5 / 1,5 / 30
P     8,3352 / 1,765248 / 31,100448  8,1336 / 1,598208 / 30,731808  8,22 / 1,68 / 30,9
G     8,3352 / 1,234752 / 30,569952  8,1336 / 1,401792 / 30,535392  8,22 / 1,32 / 30,54
U     8,3352 / 1,5 / 30,8352        8,1336 / 1,5 / 30,6336        8,22 / 1,5 / 30,72
W     8,3352 / 1,5 / 30,8352        8,1336 / 1,2984 / 30,432      8,22 / 1,5 / 30,72

F gibt jedem Wort 1/64. Sonst je zur Hälfte p=1/5 oder 4/5.
Pro fünfstelligem Präfix mit k Änderungen Gewicht p^k(1-p)^(5-k)
innerhalb der Quelle. Schlusswahrscheinlichkeit für Änderung bei
P p, G 1-p, U 1/2, W 1/5. Exakte Brüche in analysis.json. Die Gewichte
sind Annahmen des Auswerters. Gemessen wurden die Funde pro Wort.
P bringt M gegenüber E +0,2016 im Erwerb und +0,167040 am Schluss.
G kehrt den Schlussvorteil auf -0,167040 um, Restgewinn +0,034560.
U lässt nur den Erwerbsvorteil. Bei F gewinnt M gegen E auf 17 Wörtern,
liegt 21-mal gleich und verliert 26-mal. Differenz -2,-1,0,1,2,3,4
mit Häufigkeiten 7,19,21,6,8,1,2. Beispiel 101010 ergibt 27 statt 29.
Gegen L 21 Gewinne, 22 Gleichstände, 21 Verluste. Damit ist der Nutzen
an die Umweltstruktur gebunden. Eine Häufigkeitstabelle bleibt gleichwertig.

3  Isolierte Kontrolle M/111101
Nach vollständiger Kopie und identischer Messung 70 bei Zelle +1,
bereit, ohne Vormerkung nur C=+3 durch -1 aus M/00110 ersetzt.
Angebot 01 statt 03 über vier Kontakte. Bei 74 x=(01−03)/1e-5
+3,709267 statt -1,683133. Score 3 minus Score 1 -8,207377e-7
statt +3,724214e-7. Ort 1 leer statt 3 voll. Sofortiger Rücktausch
lieferte exakt alle Originalzeilen 70–74. Spät vor 74 blieben
Richtung, Kanten, Scores und Ort 3 voll erhalten. Das belegt den
Einfluss vor Richtungsbildung. Der späte Eingriff isoliert die Wirkung
der Kanten gegenüber der Vormerkung nicht. Elf Kontrollkontakte getrennt.

4  Nachweise und Grenzen
M.json, E.json, L.json enthalten pro Verfahren den Stamm 0–13 und
je einen Abschnitt pro nichtleerem Präfix. analysis.json paths.keys
ordnet jedem Wort sieben Abschnitte zu. Vor jeder der 63 Gabelungen
je Baum zwei getrennte Serialisierungskopien mit Gleichheitsprüfung,
erneute Prüfung des rechten Kindes nach linkem Zweig. *_forks.json
enthält Präfix, Auswertezustand, Lernzustand und Zustandsdigest.
Sensor verbraucht je Kontakt beide Slots vollständig, kein offener
Sensorzustand zwischen Kontakten. Die Außenmatrix ist separat.
Mearly, Mback, Mlate in M.json und edits.json belegen die Eingriffe.
mem/post enthalten Fenster, Kennungen, Wert, Bereitschaft, Richtung,
Regelzustand. raw.effective vor Update. x,y in 1/256. blocks enthält
Urteil, Vergleich (+1 anders, -1 gleich, Urteil 0 Ersatz), ersten Ort,
Treffer, zweiten Ort, Treffer, direkte Nutzung. parts trennt Erwerb
und Schluss. Alle Urteile und Zielzugriffe nochmals aus Belegen geprüft.

Volle Zulassung, keine Fremdbeiträge. Rekursionsfehler in x höchstens
1,34e-15, Gradient >0,02212, relative Spreizung <0,00000757.
Kleinster freier Scoreabstand ab 6 über 2,48e-12, bei den beiden
Zielzugriffen jedes Blocks über 3,39e-7. Minimum freie Ressource
0,487439875, Bilanzrest höchstens 3,69e-16.
Vorprüfung ohne Integration. PLAN und matrix vor consumed.json mit
Quellhashes. measured.json vor Auswertung, complete.json mit geprüften
Dateihashes. 3 × 1078 + 11 = 3245 Kontakte, 9735 Integrationen.
Ein serieller Lauf intern 12,345 s, extern 12,484 s aufgerundet.
Prozessspitze 84180992 Byte. Messpunktkontrollen bis Abschluss,
Zwischenräume und Auslauf ohne lückenlose Garantie. Dateien vor Bericht
10706587 Byte. Keine zusätzliche Probe, Wiederholung oder Übernahme.
