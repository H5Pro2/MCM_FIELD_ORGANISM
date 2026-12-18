DEC-MECHANISCHERNACHWEIS-19 | 65ceb802-368d-49e3-8b1c-b24abf0cab54
Einmalig abgeschlossen nach ../SPEED19_PLAN.txt. Exit 0 aus workspace
mit .venv/Scripts/python.exe -B -m tests.research_speed19. OMP_NUM_THREADS,
OPENBLAS_NUM_THREADS und MKL_NUM_THREADS je 1. consumed.txt enthält
Skripthash und Modulhash, complete.json den Hash der kumulativen Blöcke.
Referenzen aus 18 instrumentiert. Allgemeine Abbildung einmal für Wahl
und Generator in fair und both, unverändert erneute Validierung im Commit.
Nur both übernimmt beim passiven Zwilling Matrix, gerichtete Gewichte,
Anfang und Schrittweite mit separatem Nullantrieb und eigenem RK4-Puffer.
Direkter delta-Zugriff ersetzt den temporären Neuronen- und Feldnachbau.
Kein Zustandstransfer zwischen Gelegenheiten außer regulärem Feld und Phasen.

Arm    Treffer/1920  run s   ms/Paar  Treffer/s
sym       1044       4.1611  2.1672   250.90
ref       1196       4.8712  2.5371   245.53
fair      1044       4.0647  2.1170   256.84
both      1196       4.3035  2.2414   277.91

Sekunden. Kontakt umfasst Eingabekonstruktion, Matrix auch Adressabbildung.
Arrays inkl. Indizes, q und bei passiver Rechnung Differenz. Wahl misst
finale Fokusfunktion. Rest enthält Plan, Rückgabeobjekte, Messabruf,
Uhrenkosten und bei ref den Aufbau des Ersatzfeldes. Kontrolle außerhalb run.
Arm  Kontakt Matrix Arrays Kernel Ressourcen Commit Wahl Rest Kontrolle
sym   .2457 .3662 .0901 .2271 1.2019 1.8133 .0304 .1864 .7810
ref   .3415 .5266 .1371 .3327 1.1803 1.8314 .0331 .4883 .9236
fair  .2457 .3099 .0885 .2271 1.1752 1.8028 .0308 .1848 .7800
both  .2509 .3073 .1028 .3274 1.1635 1.8557 .0325 .2634 .9090

Both spart 11,65% gegen ref (12 Blöcke 8,93 bis 14,94%). Gegen fair
5,87% Mehrzeit (3,24 bis 9,68%). Grenze 1196/1044-1 = 14,56%, damit
8,20% mehr Treffer je Armsekunde. Einschließlich getrennter Kontrollblöcke
229,44 gegen 215,50 Treffer/s näherungsweise. Kein allgemeiner Nachweis
für andere Trefferverhältnisse. Netto 0,23875 s Mehrzeit, davon 0,10032 s
zusätzliche Kernelzeit, 0,07863 s Restdifferenz. Commit und Ressourcen
dominieren bei beiden. Keine weitere große spezifische Doppelarbeit
belegt. Die Messung liefert keine theoretische Zeituntergrenze.

Paarweise sym/fair und ref/both alle diskreten Werte exakt, maximale
kontinuierliche Differenz 0. 13 kleine positive Referenzabstände rational
gegengeprüft, Minimum 6,3173e-20. Keine Störfestigkeitsgarantie.
19200 Integrationen, 21,58596 s Prozessaufruf, intern 21,46696 s,
Aufbau .44520 s, Vergleich .06447 s. Gemeinsame Prozessspitze 42536960
Byte, keine getrennten Armspitzen. Messpunkte je Integration ohne externen
Wächter. Maximaler Prüfrest 1,315e-16, Minimum frei .99990270.
