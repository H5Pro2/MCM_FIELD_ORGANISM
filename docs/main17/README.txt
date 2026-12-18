DEC-MECHANISCHERNACHWEIS-17 | c214db0a-725c-43f9-86d4-ba0e246ece4a
Einmalig abgeschlossen. Exit 0. Kein weiterer Lauf.
Aus workspace .venv/Scripts/python.exe -B -m tests.research_main17
OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS je 1.
Vorab COMPARE16_PLAN.txt, unveränderte Umgebung laut consumed aus 16,
DLL-Hash und statische Verträge geprüft. manifest.json vor consumed.json
vor Ziehung. PCG64 je Schlüssel, 320 x 8 float64, Hash raw pro Verlauf.
1024 verschiedene Rohprüfwerte. Alle Quellen- und Ergebnishashes nachgeprüft.
rows.jsonl je Verlauf, early 64 und main 256, fehlende Zähler = 0,
wrong/missed/tie nur bei Feldarmen. analysis.json je Zelle all/direct/mirror,
primary in Prozentpunkten, Zeiten in Sekunden. complete.json enthält
Prüfsummen und Ressourcen. Vorzeichen beider Reize unabhängig.

Primär both minus Vergleich, 99,58333%-Intervalle, Prozentpunkte.
p/e      Arm     Mittel    SD      SE       Unter    Ober
75/0     sym     1.9150  1.5096  .09451   1.6417  2.1883
         last    1.2039  1.8370  .11488    .8717  1.5361
         infer   2.4979  2.0194  .12646   2.1322  2.8635
75/25    sym     1.5640  1.4433  .09035   1.3028  1.8253
         last     .6302  1.7187  .10763    .3190   .9414
         infer    .6302  1.7187  .10763    .3190   .9414
90/0     sym     3.4378  1.2389  .07752   3.2136  3.6620
         last    1.0498  1.1765  .07367    .8368  1.2628
         infer   2.5894  1.3308  .08333   2.3485  2.8304
90/25    sym     2.9816  1.3811  .08642   2.7317  3.2315
         last     .6042  1.1230  .07004    .4017   .8068
         infer    .6042  1.1230  .07004    .4017   .8068
Alle zwölf Vorteile, keine Äquivalenz innerhalb ±0,5. Bei Ausfall
last=infer zeilenweise bestätigt, je eine Vergleichsinformation.
Mindestvorteil 0,5 gegenüber Gedächtnissen bei Ausfall bleibt offen.
Gepaarte Mittel und geschichtete Standardfehler aus Trefferzahlen nachgeprüft.

Both Prozent je Zelle. Start, Hauptfenster, bedingt auf Vorhandensein,
Hauptfenster direkt und gespiegelt. Wiederholungen über Fenstergrenze gezählt.
75/0    57.294 58.981 58.981 58.881 59.082
75/25   42.383 43.324 57.939 43.320 43.329
90/0    65.936 68.793 68.793 68.857 68.729
90/25   49.121 51.204 68.173 51.105 51.303
Über Zellen deskriptiv sym/both. Start 33755/35182 Treffer, 2757/3249
Fokusgleichstände, 1603/0 Fehlzuordnungen. Hauptfenster 229300 vorhandene
Details, 139201/145688 Treffer. Fokus 81756/88243 von 131104, Suche
je 57445 von 131040. Wiederholung 71063/72813 von 131328. Gleichstände
308/0. Fehlzuordnungen 6698/0, jeweils dieselben verpassten Bestätigungen.

Je Arm 327680 Gelegenheiten, 1310720 Grundwerte und 655360 Detailabrufe.
Beide Fenster zusammen, Armzeit mit Kontrollen, Treffer je Armsekunde.
sym      655360 Integrationen   796.078 s   217.26
both     983040 davon 327680 passiv 1318.265 s   137.20
last          0                   1.792 s 99469.31
infer         0                   1.698 s 103845.62
balanced      0                   1.713 s 83774.62
Aufbau .452 s, gemeinsam 15.272 s inklusive Auswertung bis vor Schlussdatei,
intern 2135.270 s, Prozessaufruf 2135.373 s. Windows PeakWorkingSetSize
47292416 Byte gemeinsam. Messpunkte je Integration, Arm und Verlauf,
kein lückenloser externer Wächter. Größter Rest 1.982e-16, Minimum frei
.9998523073. Both benötigt 65,6% mehr Armzeit als sym. Kein Nachweis
physischer Sensorkosten, einer Vorzeichenprognose oder anderer Umwelten.
