DEC-SCHLUSSFOLGERUNGEN-26-EINMAL | 177dbc3e-ed4c-425c-b231-18473d553a3f
Erfolgskriterien je Ort erfüllt. Beide Orte exakt dieselben gewichteten
Mittel, keine Abweichung von SCHLUSS25. 48 eigene Fortsetzungen und
96 isolierte Endangebote. I ausschließlich Mischung 3/8 AA + 5/8 AB.
Je v Sichtmasken 11,10,01,00 mit 9,3,3,1 gewichtet, durch 32 je
Ort und Arm. Y-Enden je halb. Gemeinsames Präfix nicht eingerechnet.
Arm  XY1    XY2 neu    XY2 wieder  YZ fest     Ersatz      Enthaltung   Wechsel Gesamt
AA   .375   .09375     .28125      .46875      .265625     .53125       0       1.484375
AB   .375   .375       0           .75         .125        .25          1       1.625
I    .375   .26953125  .10546875   .64453125   .177734375  .35546875    .625    1.572265625
L    .375   .375       .28125      .75         .125        .25          .625    1.90625

Kein Fehlort oder falsches festes YZ. L minus AB ausschließlich
+0,28125 Wiederholung, YZ gleichauf. Gegen AA +0,28125 neuer
Direkttreffer und +0,140625 spätere Nettotreffer. Gegen I +0,17578125
Wiederholung, +0,10546875 neuer Direkttreffer und +0,052734375 später.
Die zusätzlichen festen YZ-Antworten verdrängen teilweise Ersatztreffer.
Die Zustände des Feldes vor YZ und die Scores bei YZ unterschieden
sich je Ort in 4/8 AA gegen AB, 3/8 AA gegen L, 1/8 AB gegen L
ungewichtet, jeweils bei abweichendem zweiten Messwert. Keine
Änderung der Ortswahl. In beiden Präfixen verbleiben bei Puls 64
XZ (2,0,0) und XY (2,0,0) oder (4,0,0), aus echten Suchpaaren.
Passiver Grenzfall bekannte stabile Relation bei korrekter Adresse:
kein Dissens, L hält sie, erzwungenes Wechseln kostet bei Sicht
einen Treffer. Keine zusätzliche Ausführung dieses Grenzfalls.

Vollständig erklärt durch Beibehalten nach Erfolg und Wechsel nach
gemessener Null bei offenem Paar. Zwei gleichgerichtete Foki mit
gleichem X, feste Beziehung, modellierte Ausfälle. Kein allgemeiner
Suchvorteil, keine Wahl konkurrierender Belegarten. Empfehlung:
diesen Spezialfall abschließen. Für einen anderen Funktionsnachweis
zuerst analytisch prüfen, wann zwei wirklich konkurrierende Merkmale
trotz desselben zweiten Zugriffs verschiedene Folgeentscheidungen tragen.

tests/research_schluss26.py. rows.gz je Ort Präfix mit Siegel,
Angeboten und Zeilen, dann 24 Blöcke mit Ort, v,m,n,Arm, Präfix-,
Endzustands- und Feldsiegel, Angeboten, Zeilen, YZ-Produkt und beiden
Endzeilen. Je Zeile Pegel, Pfad, Ort, x, Prognose, Adresse, y, Erwerb,
Spur (Fenster, XZ, XY), lokale Werte, Scores, Bestand, f, Vorentscheidung.
verify.py aus workspace prüft rein lesend complete.json, alle
50 Blockhashes und analysis.json. Keine Wiederholung des Starters.
4630 Kontakte, 13890 Integrationen, 14,31 s ab runpy-Aufruf,
44793856 Byte Spitze, Minimum 0,705485 gerundet, Rest <2,983e-16.
Interne Uhr ab Moduleinstieg. Interpreterstart, Zwischenpunkte und
Auslauf nicht lückenlos erfasst. Buchung SCHLUSS26_ENTSCHEIDUNG.
