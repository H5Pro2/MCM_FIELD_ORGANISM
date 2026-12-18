DEC-MECHANISCHERNACHWEIS-22 | afaf0154-c727-46cd-b6a3-9657ff9c1523
Einmal gemäß ../SHIFT22_PLAN.txt, Exit 0. Aus workspace mit
.venv/Scripts/python.exe -B -m tests.research_shift22, anschließend
tests.research_shift22_analysis auf abgeschlossenen Daten. OMP_NUM_THREADS,
OPENBLAS_NUM_THREADS und MKL_NUM_THREADS je 1. Manifest vor Verbrauch vor
Ziehung, 384 verschiedene Rohprüfwerte. Hashes und alle C-Quoten geprüft.
rows.jsonl je Verlauf mit Schlüssel, Rohhash, Spiegelung und 320 Zeilen
[Quelle, Präferenz, Wechsel, tatsächliches Ziel, Phase, Wahl F,L,I,
qCB,qCD vor Hinweis, Score B,D]. F Feld, L letzter Treffer, I erschlossen.
analysis.json in Reihenfolge 1/5/12,5%, counts 0/1/2 = F/L/I, q,margin,gap
Summen über C, rates je Verlauf, primary gegen L und I in Prozentpunkten.

Primär gleich gewichtete C-Quoten je Verlauf in Prozent und gepaarte
Differenzen mit 99,1667%-Intervallen. Kein gemeinsamer Vorteil belegt.
Rate  F       L       I       F-L [unten,oben]           F-I [unten,oben]
1    67.485  67.267  66.198   +.217 [-.222,.656]       +1.287 [.777,1.797]
5    63.422  64.660  64.976  -1.238 [-1.783,-.694]     -1.554 [-2.136,-.973]
12,5 58.108  60.479  61.814  -2.371 [-3.074,-1.669]    -3.706 [-4.555,-2.857]
Gleiche Vorzeichen in beiden Orientierungen. Bei 1% offen gegen L,
Vorteil gegen I, sonst Nachteile gegen beide. Kein formeller Trendtest.

Deskriptiv gepoolt im Hauptfenster F/L/I in Prozent
Rate  A                  Gesamt             Fokus gesamt       Fokus C
1    68.47/67.54/66.03  67.98/67.40/66.12  85.93/84.79/82.22  84.61/84.19/82.06
5    68.54/67.47/65.93  65.97/66.07/65.46  81.43/81.62/80.41  75.81/78.30/78.92
12,5 68.24/67.09/65.52  63.23/63.83/63.70  76.41/77.61/77.35  66.34/71.10/73.75

C-Treffer nach Wechselalter, F/L/I. Kein Ausschluss erfolgloser Episoden.
Rate  1                  2                  4                  ab 9
1    34.68/35.84/38.73  40.12/51.74/68.60  50.60/66.07/68.45  69.32/68.27/66.80
5    38.40/36.07/35.71  43.90/53.51/66.75  52.24/66.14/67.29  68.50/67.72/66.29
12,5 39.41/36.39/33.70  48.78/55.09/67.75  55.54/66.25/66.32  67.91/67.55/65.58
Fehlende Treffer Alter 1–4 inkl. Suche und Einzelabweichungen, daher
keine reine Kausalzuordnung sämtlicher Verluste zur Trägheit.
1% 401/334/272 von 683, 5% 1640/1454/1255 von 2997,
12,5% 3568/3301/2971 von 6834. Tatsächliche Wechsel im Hauptfenster
173/815/2116, davon 17/85/189 gleichzeitig mit Einzelabweichung.
Ausnahmen ohne Wechsel 1580/1563/1434. Diese starten kein neues Intervall.
Über alle 320 Schritte Wechsel 205/1021/2652. Vor erneutem Wechsel ohne
passenden Fokus F/L/I 9/5/0 von 98, 190/136/92 von 893, 889/723/549 von
2524. Darunter ohne jede Fokusgelegenheit 0/31/195 (ergänzend ausgezählt).
107/128/128 letzte Wechselabschnitte rechtszensiert. Richtiger Fokus
kann schon vor Neuerwerb passen, keine Garantie stabiler Korrektur.

Mittleres q bevorzugt minus alternativ in 1e-6 und signierter Scoreabstand
in 1e-9, Alter 1 -> 4 -> ab 9. Scores auch in Suchphasen diagnostisch.
1%    q -24.16 -> 4.47 -> 24.48   Score -428 -> 93 -> 523
5%    q -18.61 -> 6.19 -> 23.46   Score -383 -> 147 -> 491
12,5% q -13.78 -> 8.05 -> 23.73   Score -271 -> 179 -> 490
Die absolute Reserve kann anfangs groß in falscher Richtung sein.
Bei 1% mittlerer Betrag 470 -> 235 -> 540 in 1e-9.
Häufige Wechsel verkürzen die Zeit mit nutzbarem Altbestand. Keine
universelle Schwelle und keine Vermischung mit stationären Daten aus 17.

368640 Integrationen, Aufruf 343,449 s, intern 343,286 s inkl. Aufbau
0,477 s, Windows PeakWorkingSetSize 47243264 Byte. Messpunkte je
Integration ohne externen Wächter. Prüfrest 1,648e-16, Minimum frei
0,99983926. Getrennte nachgelagerte Dateiauswertung ohne Feldaufrufe.
