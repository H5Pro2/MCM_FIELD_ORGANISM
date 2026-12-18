DEC-MECHANISCHERNACHWEIS-18 | 65464242-ed4d-4af3-99ab-82bf99a6a5c2
Einmalig abgeschlossen nach ../SPEED18_PLAN.txt. Fünf Blöcke je Orientierung.
.venv/Scripts/python.exe -B -m tests.research_speed18, Exit 0, aus workspace.
OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS je 1.
consumed.txt enthält Hashes von Steuerung und Modul, complete.json den
Hash der kumulativen Blockdaten. Keine Wiederholung von main17.

Je Arm 1280 Gelegenheiten. Instrumentierte Referenz mit unverändertem
Rechenkern und ursprünglicher Ressourcenfolge. Laufzeit in Sekunden,
je Gelegenheit in ms. Kernel umfasst DLL-Aufruf. Commit umfasst _commit.
Rest = Laufzeit minus Kernel, Commit, Ressourcen. Kontrolle separat.
Arm       Laufzeit Kernel Commit Ressourcen Rest Kontrolle ms    Treffer/s
sym        2.9230  .1557  1.2899   .8171   .6603  .5253  2.284  242.90
ref        4.7919  .2293  1.8909  1.5829  1.0889  .6289  3.744  162.98
passive    3.7600  .2273  1.2838  1.1846  1.0642  .6235  2.937  207.72
detail     4.4121  .2309  1.9008  1.1939  1.0865  .6305  3.447  177.01
both       3.3545  .2271  1.2832   .7929  1.0514  .6217  2.621  232.82

Sym 710 Treffer, übrige je 781. Alle drei Varianten gegen ref maximal
0 Abweichung, diskret identisch. 12 kleine positive Fokusabstände der
Referenz auch rational aus binären delta und q geprüft, Minimum 1,835e-18.
Dies prüft die Rangbildung, keine absolute technische Störfestigkeit.
Keine Aussage über beliebige Folgen. Die passive Hilfsrechnung besitzt
keinen weiterverwendeten Ressourcenbestand. Vergleich der realen Zustände
nach Hinweis und Detail, beim passiven Pfad der Aktivierungen und Bilanz.

Ersparnis passiv 21,54%, Detail 7,93%, kombiniert 30,00% (Blockspanne
28,74 bis 32,55%). Gegen sym verbleiben 14,76% bzw. 0,4315 s zusätzlich.
Die vorgeschriebene dritte Integration erklärt netto 0,0714 s Kernelzeit.
Restposten steigt um 0,3911 s, Commit und Ressourcen zusammen sinken
um 0,0310 s. Rest enthält Matrixaufbau, temporäre Zustände, Auswahl,
Aufruf- und Messkosten, keine nachgewiesene Untergrenze.
Aktive Armzeiten ohne separate Prüfungen, einschließlich Adresskontrolle.
Zusätzlicher Variantenvergleich 0,0609 s, Aufbau 0,4478 s, intern 22,9192 s,
Prozessaufruf 23,0370 s. 17920 Integrationen. Gemeinsame Prozessspitze
42754048 Byte, keine isolierten Armspitzen. Messpunkte je Integration,
kein externer Wächter. Maximaler Prüfrest 1,128e-16, Minimum frei 0,999899.
