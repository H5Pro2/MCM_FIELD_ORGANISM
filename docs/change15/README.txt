DEC-MECHANISCHERNACHWEIS-15 | 6ea9b58a-eb6a-44e5-a22c-01412849053e
Herleitung und Festlegung in ../CHANGE15_PLAN.txt. Einmal ausgeführt mit
.venv/Scripts/python.exe -B -m tests.research_change15, Exit 0.
MKL, OMP, OPENBLAS jeweils 1. Aufruf 8,87256 s, intern 8,76341 s.
Windows PeakWorkingSetSize 40845312 Byte. Messpunkte je Schritt,
kein externer Wächter. 6336 Schritte, davon 1728 intern. Minimum frei
0,9999346048950216, maximaler Prüfrest 1,093e-16. consumed.txt und
complete.json enthalten Skript- und Datenhash. rows.jsonl wie polar14,
delta in ABCD, null bei sym. scores vor Messung. n beginnt bei 0.

Je mix und inverse separat, beide Orientierungen zusammen. Je 96 Fokus
und Suche, davon je 82 mit Detail. Erste zwei Spalten tatsächliche Treffer.
Arm   Fokus Suche GleichstandF striktFalschF Fehlaufbau verpasst minGap>0 F
sym    63    41       5          17          11          11      1,017e-9
focus  74    41       8           3          14          14      2,914e-9
learn  68    41       5          12           0           0      8,377e-9
both   77    41       8           0           0           0      2,043e-8
Strikte Fehlwahl und Gleichstand zählen auch bei Ausfall gegen den
regulären Beziehungsort. Fehlaufbau und verpasste korrekte Neubildung
betreffen dieselben Treffer. Keine Neubildung bei Null einschließlich
28 Ausfällen je Arm und Mischfolge. Umkehr identische Adressen und q.
Bei Wiederholung 31/41 richtige Bestätigungen in sym und focus, 41/41
in learn und both. Fixed alle Arme 92/96 Fokus, 48/96 Suche, 6 Gleichstände,
48/48 Wiederholungstreffer richtig verstärkt, keine Fehlbildung.

mix a=1 n=16, A +0,025. Identisches z in sym und focus mit A 0,004211
und C -0,003523. Sym B/D 3,977e-8/4,351e-8. Focus delta A 0,006844
und C 0,000370, B/D 5,225e-8/0. Alleinige Fokusänderung gewinnt 11
Treffer, erhöht aber Fehlaufbau um 3. Erwerbsänderung allein gewinnt 5,
zusammen 14 statt additiv 16. Eigene Messgeschichten, keine allgemeine
Effektschätzung. Both 118/164 vorhandene und 118/192 gesamte Gelegenheiten.
Zwölf Übergänge 0,2 auf 0,025 mit Gegenzeichen je Mischorientierung.
AACC koppelt Wiederholung an Suche, erste Hinweise eines Paares an Fokus.
Keine Aussage über wiederholte Fokusreize oder andere zeitliche Folgen.
Die Nebenrechnung benötigt pro Gelegenheit eine weitere Integration
und temporären Feldzustand, keine persistente Zusatzbindung. Die erneute
Ressourcenrechnung ersetzt die ursprüngliche vollständig. Keine Messung
der getrennten Laufzeiten je Arm. Keine Produktionsübernahme.
