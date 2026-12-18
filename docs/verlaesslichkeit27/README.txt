DEC-VERLAESSLICHKEIT-27-EINMAL | 8249f453-6d81-456c-a402-9eba9e2b10ed
18.12.2026 | Einmalfreigabe verbraucht

1  Messbefund
Alle vorab in PLAN.txt festgelegten Urteile, Orte und Gesamtzahlen
stimmen mit den Hauptpfaden überein. X=0011110, Y=1010110, angehängtes
Zeichen 0 hält das äußere Ziel auf 1, 1 wechselt es auf 3.
Je 103 logische Kontakte mit 26 Suchfunden und Erstfund 6. Erwerb
enthält die freien Funde in Block 1–7. Sofortige Abschlüsse entsprechen
hier der Zahl direkter Wiederverwendungen, späte dem Rest von acht.

Pfad Erwerb 98 102 Schluss Gesamt sofort spät Warnungen Warn-Brier
X0     11   1+  1+    2      40      5     3      2      0,180556
X1     11   1-  3+    1      39      4     4      2      0,347222
Y0      9   3-  1+    1      37      2     6      4      0,320903
Y1      9   3+  3+    2      38      3     5      4      0,270903

+ Vollfund, - leer. 154/412 logische Funde. Deckung je 8/8,
keine offenen Urteile. Die ersten gewarnten Entscheidungen hatten
keine Vorerfahrung und erhielten 1/2. X in Block 4 und 8 mit 1/2,
1/3. Y in 2,4,6,8 mit 1/2,2/3,3/4,3/5. Erwerbs-Brier X 0,25,
Y 0,307870. Bewertet wird die Richtigkeit des ursprünglichen d.
In X0 ist die Gegenwahl erfolgreich und d falsch. In X1 ist die
Gegenwahl erfolglos und d durch Nachprüfung richtig. Schlussverluste
quadratisch X0 1/9, X1 4/9, Y0 0,36, Y1 0,16. Bei gleich gezählten
vier Schlussfällen im Mittel 0,268889 gegenüber neutral 0,25.

2  Wirkung der isolierten Eingriffe
Bei 94 beide Ort 1 direkt, bereit, Leere, d=w=1 und letztes Warnurteil
falsch. X (r,n)=(0,1), Y (2,3). Kantenreste unterscheiden sich schon
vorher, x=(01−03)/1e-5 bei 94 rund 3,363491 und 3,350503.
Nur innerhalb jeder eigenen vollständigen Kopie wurde Gleichheit
geprüft, auch nach der Detailmessung 94 vor Ableitung. Früher Tausch
ausschließlich des real erworbenen Zählerpaars ändert die Richtung
des Angebots 1e-5 über 94–97. Ursprüngliches Urteil bleibt Wechsel.

Nur Schlusszeichen 0, bei 98
Pfad            x          Score 3 minus Score 1   Ort
X original    +3,709264       -8,207371e-7          1 voll
X früh        -1,683136       +3,724221e-7          3 leer
Y original    -1,687047       +3,732877e-7          3 leer
Y früh        +3,705352       -8,198715e-7          1 voll

Beide sofortigen Rückgaben reproduzierten sämtliche Zeilen 94–98 exakt.
Beide späten Eingriffe nur vor 98 ließen Urteil, Prüfrichtung, Kanten,
Scores und Wahl unverändert. Damit wirkt die Bilanz vor Bildung der
Prüfrichtung kausal. Der späte Eingriff trennt Vormerkung und Kanten
nicht. Eine Leere bewirkt keine Bewertung, auch nicht am Kontrollende.

3  Analytischer Vergleich, keine weiteren Feldläufe
Bei gleicher Nachprüfung liefern zwei Angebote immer denselben
abschließenden Vergleich. Jede geänderte richtige Erstwahl bringt
einen Fund mehr, jede geänderte falsche einen weniger.
                         X0 X1 Y0 Y1
W gemessen               40 39 37 38
A ursprüngliches d       39 40 37 38
I immer gegen Warnung    41 40 37 36
J letztes Warnurteil     40 39 38 37
I gewinnt im X-Erwerb Block 4, verliert in Y Block 2 und 4 und
gewinnt 6. J hält bei fehlender Erfahrung an d fest. J kehrt im
Schlussblock beide Male um. Alle vier Summen sind 154. Der Saldo
2r−n, je geprüftem Warnurteil um ±1 geändert, mit Gegenwahl nur bei
negativem Stand reproduziert die W-Handlung exakt. Für den Betrag der
geglätteten Quote reicht sein Vorzeichen nicht. Der Eingriff belegt
keine notwendige numerische Wahrscheinlichkeit und keinen allgemeinen
Mehrertrag. Aus 26 separat unter beständiger unbekannter S/D-Mischung
nach 144 Blöcken analytisch +3,27633 gegenüber der besten festen Wahl
und Warn-Brier 0,23522 statt 0,24987. Keine Schätzung aus diesen Pfaden.

4  Nachweise
paths.json je Xprefix/Yprefix 0–97, dann X0/X1/Y0/Y1 ab 98.
Separate early/back/late je Geschichte. copies.json dokumentiert
Kopierstände und Eingriffe. mem/post enthalten Fenster, Kennungen,
Zellwert, Bereitschaft, Prüfrichtung, (d,w,r,n,letztes Warnurteil)
und vorgemerktes Urteil. raw.effective vor Update. Details x,y in
1/256. analysis.json blocks enthält d als ±1, Schätzung, Vergleich,
beide Orte mit Fundstatus und direkte Nutzung. Keine gemeinsame
Stichprobe aus den kopierten Präfixen.
Vorprüfung ohne Integration. Matrix und Quellhashes vor erster
Integration, measured vor Auswertung, complete mit geprüften Hashes.
Volle Zulassung, keine Fremdbeiträge. Rekursionsfehler in x <2e-15,
Gradient >0,02212, relative Spreizung <0,00000757, freie Marge ab 6
>6,55e-10. Mindestressource 0,4874398 abgerundet, Bilanzrest <3,42e-16.
216 Hauptkontakte plus 22 Kontrollkontakte, 714 Integrationen. Ein
serieller Lauf intern 1,434 s, extern 1,553 s aufgerundet. Prozessspitze
44191744 Byte. Messpunktkontrollen bis Abschluss, Zwischenräume und
Auslauf ohne lückenlose Garantie. Vor Bericht 801721 Byte.
Keine Wiederholung, Nachjustierung oder Übernahme.
