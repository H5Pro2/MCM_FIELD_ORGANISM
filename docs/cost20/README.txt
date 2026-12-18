DEC-MECHANISCHERNACHWEIS-20 | 0e3329c8-b2f4-4647-929a-0a84bcc1df25
Einmallauf abgeschlossen gemäß ../COST20_PLAN.txt. Exit 0 aus workspace
.venv/Scripts/python.exe -B -m tests.research_cost20
OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS je 1.
Getrennte Auswertung tests.research_cost20_analysis ohne Ziehungen.
Manifest, Verbrauch, 128 verschiedene Rohprüfwerte und Quellen geprüft.
rows.jsonl mit key, kumulativem Prozesspeak, Zeit und Trefferbilanz je
Verlauf und Fenster. analysis.json jeweils vier Zellen in Planreihenfolge,
danach gesamt. fair = optimiert symmetrisch, both = optimiert gemeinsam.

Je Zeile erst fair dann both, Laufzeit s, Treffer, Treffer/s, Kontrollen s.
Start 64, danach 256 ohne Reset. Pro Zelle 32 Verläufe. Je Zelle Start
4096/6144 Integrationen, danach 16384/24576. Je Arm 4+2 Abrufe je Gelegenheit.
Start
75/0   4.361 1136 260.48 .838   4.584 1157 252.42 .977
75/25  4.382  839 191.45 .841   4.579  859 187.61 .977
90/0   4.352 1274 292.72 .840   4.566 1336 292.61 .975
90/25  4.343  917 211.14 .838   4.638  967 208.47 .977
Danach
75/0   17.646 4655 263.79 3.379   18.632 4874 261.59 3.936
75/25  17.552 3507 199.81 3.356   18.511 3640 196.64 3.922
90/0   17.638 5281 299.40 3.366   18.515 5622 303.64 3.923
90/25  17.597 3866 219.69 3.371   18.538 4146 223.64 3.926

Mehrzeit und tragbare Mehrzeit in %, Effizienz both/fair in % mit
punktweisem approximativem 95%-Intervall. Rechts additive Messzeit in
ms je Gelegenheit am Gleichstand, 0* bedeutet bereits bei null vorn.
Start   Mehr  tragbar  Effizienz   Intervall        ms
75/0    5.103  1.849   96.903    95.104–98.737    3.7493
75/25   4.480  2.384   97.993    95.349–100.711   1.8819
90/0    4.905  4.867   99.963    97.976–101.991   0.0169
90/25   6.801  5.453   98.737    95.964–101.591   0.5246
alle    5.320  3.673   98.436    97.297–99.588    0.9550
Danach
75/0    5.586  4.705   99.165    98.063–100.279   0.4037
75/25   5.468  3.792   98.411    97.342–99.492    0.9466
90/0    4.972  6.457  101.415   100.329–102.513   0*
90/25   5.348  7.243  101.798   100.549–103.063   0*
alle    5.343  5.621  100.264    99.700–100.831   0*

Später 17309/18282 Treffer in 70.434/74.197 s. Mit Kontrollen sinkt
die relative Effizienz auf 98.576%. Über beide Fenster ohne Kontrollen
244.39/244.17 Treffer/s. Keine allgemeine Zeitüberlegenheit belegt.
Historische Projektion ausschließlich mit Hauptfensterquoten aus 17
und neuen Zeiten. Relative Effizienz 97.887/98.367/100.275/100.792%,
gemeinsam 99.351%. Messzeitgrenzen 1.4319/0.9855/0*/0*, gesamt 0.3152 ms.
Für r=Hb/Hf>1 ist x>(tb-r*tf)/(r-1) erforderlich, Zeiten je Gelegenheit.
Negative Schnittpunkte in JSON bedeuten Vorteil ab x=0. Punktwerte ohne
reale Sensor-, Parallelitäts- oder Lastmessung außerhalb dieses Prozesses.
Keine gemeinsame Inferenz mit historischen Daten oder Serienübertragung.

204800 Integrationen, 220.3444 s Aufruf, intern 220.2168 s, Aufbau
.4670 s, übrige Verwaltung 2.8722 s. Gemeinsame Prozessspitze 46571520
Byte, keine armweisen Peaks. Messpunkte je Integration und Fenster ohne
externen Wächter. Prüfrest maximal 1.682e-16, Minimum frei .99985795.
