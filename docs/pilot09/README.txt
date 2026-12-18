DEC-MECHANISCHERNACHWEIS-09 | 2becea2d-d560-4994-b64f-80a191eee0d6
Einmalfreigabe verbraucht. Keine Wiederholung, keine Hauptdaten.
Ein serieller Aufruf .venv/Scripts/python.exe -B -m tests.research_pilot09
OMP_NUM_THREADS, OPENBLAS_NUM_THREADS und MKL_NUM_THREADS je 1.
Exit 0. Prozessaufruf 74,829 s, letzte interne Messung 74,723 s.
Windows PeakWorkingSetSize 46211072 Byte. Messpunkte je Gelegenheit
und Verlauf, interne Schwellen 298 s ab Modulbeginn und 256 MiB.
Kein lückenloser externer Wächter. Grenzen des Auftrags 300 s, 256 MiB.
PCG64 SeedSequence mit Auftrags-ID als Hexzahl, spawn_key (9,r),
r=0..31, erste 16 direkt. Pilotzweig für Hauptplan ausgeschlossen.
Je 320 x 4 float64 in Reihenfolge Hinweis, Präferenz, Ausfall, Position.
32 verschiedene Rohdatenhashes. consumed.json enthält Softwareprüfsummen.
rows.jsonl je Zeile ein Verlauf. early=64, main=256, all=320.
Technische Minima, Maxima und Gleichstände über 320 je Verfahren,
Zuflussabstand nur bei Fokus, vor Unterbrechung bzw. externer Wahl.
null bei Gedächtnissen bedeutet ohne Feld. diff auf main, Feld minus Kontrolle.
result.json totals = vorhanden, Treffer, Fokustreffer, Suchtreffer je main.

Auswertung 8192, davon 6072 vorhanden, 4100 Fokus. Erwerbsbeginn 1514/2048 vorhanden.
Verfahren     früh   main   Fokus Suche   gesamt %   vorhanden %
flow           862   3509    2007  1502    42,8345     57,7899
positive       845   3460    1958  1502    42,2363     56,9829
infer          845   3460    1958  1502    42,2363     56,9829
balanced       749   2980    1478  1502    36,3770     49,0777
cut            749   2999    1497  1502    36,6089     49,3906
Differenzen Mittel/SD in Prozentpunkten 0,5981/1,1988, direkt
0,5615/1,0671, gespiegelt 0,6348/1,3522. P=I vollständig geprüft.
Orientierungsgewichtete Planungs-SD sqrt((s1²+s2²)/2)=1,2180 pp.
Näherung n=(3,577*SD/0,005)^2 ergibt 76 pro Zelle. Ungefähres
95%-Intervall der Gesamt-SD bei iid-Normalannahme 0,961 bis 1,594 pp
(Chi², 31 df). Nur Sensitivitätsrechnung, heterogene Orientierungen möglich.
256 beibehalten, andere Zellen ungeprüft. Keine bestätigende Aussage.
SHA256 rows.jsonl EA83BE35988BBFB90AD7D060877281FA0A9A5E0DB55B690DA76D053818C931FF
