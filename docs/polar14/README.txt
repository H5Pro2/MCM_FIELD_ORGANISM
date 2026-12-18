DEC-MECHANISCHERNACHWEIS-14 | ee0df091-09f2-4db1-ac6a-7d083c131c7c
Einmalig abgeschlossen nach ../POLAR14_PLAN.txt. Aus workspace mit
.venv/Scripts/python.exe -B -m tests.research_polar14, Exit 0.
OMP, MKL und OPENBLAS jeweils ein Thread. Aufruf 6,56145 s, intern
6,43970 s, Windows PeakWorkingSetSize 40714240 Byte. Messpunkte je
Kontakt, keine kontinuierliche externe Abschaltung. 4608 Kontakte.
Maximaler Prüfrest 1,119e-16, Minimum frei 0,9999267369255926.
consumed.txt enthält Skripthash, complete.json den Hash der 2304 Zeilen.
Schema wie polar13, zusätzlich z nach Hinweis in ABCD, scores B,D
vor Detail, gap absolut nach jeweiliger Auswahlregel. cut nutzt Nullen.

Je Zeile beide Orientierungen, je 96 Fokus und 96 Suche.
Folge Arm FokusTreffer striktRichtig FokusGleich SucheTreffer falscherErwerb
uni1  flow 92 90  6 48  0
uni1  sym  92 90  6 48  0
uni-1 flow 48  0 96 48  0
uni-1 sym  92 90  6 48  0
mix1  flow 60 52 19 48  7
mix1  sym  81 79  5 48  8
mix-1 flow 56 33 44 48 13
mix-1 sym  81 79  5 48  8
uni±  cut  48  0 96 48  0 je Folge
mix±  cut  48  0 96 48 11 je Folge

Falscher Erwerb zählt positive gains mit fremder Quelle. Sym gegenüber
flow in mix1 21 Gewinne ohne Verlust, ein zusätzlicher Fehlaufbau.
In mix-1 31 Gewinne und sechs Verluste. Sym je Orientierung 39 und
42 Fokustreffer in mix, je 46 in uni. 23 direkte Wechsel von 0,2 auf
0,025 mit Gegenzeichen je gemischter Folge über beide Orientierungen.
Sym unter globaler Umkehr alle 384 Adressen identisch, q identisch,
z exakt negiert. Rein positiv alle 192 Adressen und q wie flow.
Nur aus alten polar13-Zeilen, flow h<0, größere Summe pos+neg mit
Gleichstand B ergibt same 96/96 und probe 90/96. Keine Neuausführung.

Fehlerzerlegung sym je mix-Vorzeichen, bei festen Endaktivierungen.
Für jede Kante q_vor mal Summe beider positiven Komponentengefälle.
Von 15 Fokusfehlern drei Gleichstände. Bei 11 reicht der Zufluss des
anderen Vorgängers über dessen korrekte Kante allein gegen die gesamte
richtige Seite. Dreimal trägt daneben eine falsche Kante bei. Beispiel
mix1 a=1 n=32 mit Rest 1,22489e-7 und Fehlkante 1,55284e-11 gegen
3,78916e-8. Beim zwölften strikten Fehler mix1 a=3 n=52 trägt nur
die falsche AB-Kante 8,06888e-8 gegen AD 6,18007e-8. Unmittelbar zuvor
bei C und gemessenem B stieg AB um 1,26824e-5. Die Umkehr reproduziert
diese Beträge. Zerlegung am Entscheidungspunkt ohne hypothetische
Neuintegration. Frühere indirekte Einflüsse bleiben möglich. In uni
alle vier Fehlentscheidungen Gleichstände je Vorzeichen. Kein Nachweis
der Merkmalsrichtung oder allgemeiner statistischer Überlegenheit.
