DEC-MECHANISCHERNACHWEIS-26 | 84231a91-d6fa-4905-be07-c432abf86330
Explorative Sekundärauswertung, Definitionen in PLAN.txt. read.py las
163840 Zeilen aus turn25, prüfte fünf SHA256 und alle A/C-Treffer gegen
result.json. 14,83 s inklusive Hashprüfung und Aggregation, zusätzlich
Tabellenauszug und Dokumentation. Keine Ziehung oder Feldintegration.
DETAIL.txt enthält alle fünf Arme. Zellen 0/1 stationär, 2/3 Wechsel 5%,
jeweils ohne/mit 25% Ausfall. pre = C vor erstem Wechsel. Plus/Minus
gegen Basis. tables.json enthält genaue Ereigniszeiten (firstAt, stableAt),
Zensuren, Folgeverluste, Summen, Ausfälle und erste Adressabweichung.

Z verbessert vorwiegend die laufende Korrektur. C-Hauptfenster nach
Wechsel, jeweils ohne / mit Ausfall. Differenzen in Prozentpunkten
gepoolt über alle Gelegenheiten einschließlich Ausfällen und Suche.
Alter    Gewinn-Verlust / N     Punkte       Gewinn-Verlust / N    Punkte
1          1-7 / 818            -0,733         0-4 / 834           -0,480
2–4       30-9 / 2247           +0,935        16-7 / 2263          +0,398
5–8       52-5 / 2527           +1,860        17-5 / 2514          +0,477
9+        30-4 / 10272          +0,253        40-9 / 10112         +0,307
1–4 zusammen +0,489 / +0,161, 5+ +0,570 / +0,341. Alle Unterschiede
im Fokus. Bei 5–8 je 1265 / 937 Fokusgelegenheiten mit Detail,
also +3,715 / +1,281 Punkte je vorhandenem Fokusdetail. Bei 9+ noch
+0,507 / +0,811. Kein unmittelbarer Informationsvorteil vor erster
Beobachtung des Wechsels. Präferenz ist von Einzelabweichung getrennt.

Vor aktueller Wahl mindestens ein Arm noch ohne erste richtige Wahl
netto +78 / +38, beide mindestens einmal richtig aber nicht beide stabil
+3 / +8, nach beidseitig erreichter Stabilität +7 / +2 (11:4 bei 10814
und 12:10 bei 10323). Auch bei 9+ stammen nur +7 / +4 aus letzter Gruppe.
Diese Gruppen hängen selbst von früheren Entscheidungen ab. Späte
Gelegenheiten allein sind kein Beleg für bessere Stabilisierung.

995 / 1039 Episoden ab tatsächlichem Wechsel einschließlich Erwerb.
Bei Reichweite acht erreichten Basis und Z bis dahin die erste richtige
Fokuswahl 603 vs 624 von 680 / 565 vs 580 von 697, zweimal in Folge
505 vs 533 / 454 vs 473. Nach Stabilität und mindestens einem weiteren
Fokus Rückfall 86/653 vs 87/659 sowie 73/640 vs 88/646. Kein konsistenter
Rückfallschutz. L und I erreichen Stabilität bis acht häufiger (600 und
634 / beide 509), verlieren sie aber öfter. Erneute Wechsel schließen
die alte Episode vor der aktuellen Wahl. Kurze Episoden in Gesamtzählung,
Zeitfensterquoten bedingt auf Reichweite. Richtige Orientierung kann
bereits zufällig vorliegen. A netto +21,+23,+29,+29 bei Z.
Bei 5–8 steigt der mittlere gerichtete Vorsprung (10^-6) von 21,642
auf 22,673 / 15,196 auf 15,379. Vor Detail steigt die vorzeichenbehaftete
Fokusreserve (10^-9) von 272,477 auf 286,076 / 192,622 auf 198,182.
Ab neun liegen beide Z-Mittel unter Basis. Keine generelle Verstärkung.

Ausfallbuchungen auf A und C. Nachfolgender eigener Fokus nach einer
oder zwei eigenen Gelegenheiten, Zeiten in tables.json lag1/lag2.
Zelle Typ      Buchungen  lag1 lag2 Ende  erneuter Ausfall  Plus Minus
1 isoliert       3402     1079 2265 58        546             12    3
1 Serie          2608      845 1745 18        926             15    4
3 isoliert       3402     1094 2251 57        569             26   11
3 Serie          2603      812 1769 22        911             29    7
In Zelle 3 lag bei 148 / 91 Folgewahlen inzwischen ein Wechsel vor.
Ohne solchen Wechsel 24:8 / 29:7. Mehrere Buchungen können denselben
Fokus betreffen. Einzelne Verluste und Abbau trotz richtiger alter
Bindung bleiben möglich. Die Zuordnung zu Serien nutzt auch nachfolgende
Ausfälle retrospektiv. Keine Schätzung einer isolierten Ausfallwirkung.

Erste Adressdifferenz ab Kaltstart in 49/55/85/84 von je 128 Verläufen,
Median der äußeren Gelegenheit unter diesen 99/163/122/128,5. Alle
übrigen bis 320 ohne Divergenz. Davor 636/2096/1612/3348 Z-Buchungen
gegen null der Basis, davon 0/1478/0/2021 bei Ausfall. Bis dahin gleiche
gewählte Messwerte, ab erster abweichender Adresse 42:7, 30:8, 75:10,
45:20 Gewinne:Verluste genau bei dieser Wahl. Unterschiedliche Adressen
können bei Ausfall gleiche Nullwerte, aber andere Kopplung bewirken.
Schon vor Trennung wirken Umbuchungen über veränderte Feldzustände fort.
Nach Trennung kommen eigene Messgeschichten hinzu. Einzelne X oder
Ausfallfolgen kausal zu isolieren erforderte getrennt freigegebene
Verzweigungen ab gleichem Vorzustand mit/ohne genau diese Umbuchung.
Keine neuen Signifikanztests, keine Änderung der Entscheidungen aus 25.
