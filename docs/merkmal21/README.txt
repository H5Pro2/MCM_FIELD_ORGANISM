DEC-MERKMALSVERKNUEPFUNG-21-EINMAL | 13e2f35e-99d3-4301-b3dc-6ecff061d12e
Regulärer Abschluss. Kein durchgehender praktischer Vorteil der
Feldmechanik. Stabil ist die Gesamtmehrheit praktisch besser. Bei
Wechseln gewinnt das Feld gegen die viertletzte Relation praktisch und
gegen die Mehrheit statistisch, die praktische Größe bleibt dort offen.
Gegen letzte Relation in beiden Welten praktische Gleichwertigkeit.
Kein eigenständiger Ressourcenvorteil gegenüber exponentieller Gewichtung.

1 Primär gemäß MERKMAL19_PLAN.txt
Je 288 unabhängige Verläufe in S und W, je 18 in 16 Schichten.
Pro Verlauf zweite Treffer / alle indirekten Wertungsgelegenheiten
einschließlich Ausfall und Fehlort. Keine Nullnenner (summary.zeroI).
Keine Poolgewichtung nach Zahl der Gelegenheiten. Mittel in Prozent,
Differenz Feld minus Kontrolle, quadratisches Mittel der Schicht-SD,
SE und Grenzen in Prozentpunkten. Bonferroni-Familie acht, Faktor 3,30.
nz zählt von null verschiedene Verlaufsdifferenzen. Praktisch ±1 strikt.

Welt Kontrolle Feld    Kontr.  Delta    SD     SE      nz   Untere   Obere   Richtung / Praxis
S letzte       35,319  35,027 +0,291  1,563  0,0921   40  −0,013  +0,595  offen / gleichwertig
S vierte       35,319  34,424 +0,894  4,766  0,2809  230  −0,033  +1,821  offen / offen
S exponentiell 35,319  35,241 +0,077  0,925  0,0545   14       gesperrt    offen / offen
S Mehrheit     35,319  38,512 −3,193  4,789  0,2822  200  −4,124  −2,262  Nachteil / Verlust
W letzte       29,623  29,667 −0,043  1,241  0,0732   42  −0,285  +0,198  offen / gleichwertig
W vierte       29,623  26,822 +2,801  5,095  0,3002  258  +1,810  +3,792  Vorteil / Gewinn
W exponentiell 29,623  29,647 −0,023  1,059  0,0624   18  −0,229  +0,183  offen / gleichwertig
W Mehrheit     29,623  28,131 +1,493  5,450  0,3211  250  +0,433  +2,552  Vorteil / offen
Vierte bezeichnet die viertletzte tatsächlich gelesene Relation je Pfad.
S exponentiell unter 16 nz, deshalb kein entscheidungsfähiges Intervall.
Die t-Näherung bleibt besonders bei wenigen Unterschieden unsicher.

2 Sekundär, deskriptiv
Tabellen.txt enthält alle Arme, Teilstichproben und Episodenhorizonte.
S/W Feld bis Ende Erwerb beide Pfade in 286/280 von je 288, bis Ende
in allen. Direkte Treffer 19142/49128 und 17233/49049. Gesamt zweite
27838/73728 und 24548/73728. Erste 49799 und 49778, beide 25727 und
22448. Fehlort je 18432, danach fehlendes Detail 13899/13877, falsche
Adresse 13559/16871. Enthaltungen 23965/23995. Fehlprognosen bei
vorhandenem Ziel 8064/37270 und 13144/37251, auch ungelesene Werte
nur extern bewertet. Die Mehrheit erzielt insgesamt 29707 bzw. 24010.

Auf den je 64 gemeinsam untersuchten Folgen S/W indirekte Feldquoten
35,276/29,484%, unverbunden 27,531/28,085%, gap 35,164/29,496%.
N (32) Feld 26,882%, alle sieben 26,845–27,414%, ohne Wechseldeutung.
Diese Teilvergleiche sind keine bestätigenden Tests.

W mit 3637 Wechseln. Vor dem aktuellen Detail passte die Feldorientierung
bereits 1483-mal zur neuen Richtung, davon 1476 unmittelbar danach.
Unter den übrigen 2154 waren 53 nach erstem Kontakt passend, 708 bis
Abschnittsende, 1446 ohne beobachtete Korrektur. Bis Gelegenheit acht
344 erreicht, 1169 weiter offen, 641 vorher begrenzt. Median 8 Schritte
nur für erreichte Fälle. Analog letzte 709/2146, exponentiell 711/2153,
Mehrheit 10/1828. Diese Nenner hängen von der jeweiligen Vorgeschichte
ab. Kein kausaler Geschwindigkeitsvergleich. Vorab richtige F bei
3252 Feldwechseln, 153 Verluste, 38 Wiederherstellungen. Mehrheit
3496 vorab richtig, kein Verlust. Stärkerer Erhalt und langsamere
Korrektur lassen sich hier getrennt beobachten. Bei 3623 Rückwechseln
zur früheren E-Richtung blieben 1446 ohne richtige Nachorientierung.
Über alle Wechsel 1818 ohne echte passende Paarbestätigung, 1854 ohne
richtige indirekte Fokusaufnahme, 1567 ohne zwei richtige Nachzustände.
Verlaufsende und Folgewechsel begrenzen die Aussage.

Isolierte E-Ausnahmen tatsächlich gelesen S 281, W 432. Folgetreffer
191/740 und 232/972. Ungelesen trotz beider verfügbarer E-Werte
1204/959 Fälle, Folgetreffer 1239/2910 und 825/2138. Weitere Kategorien
fehlende Komponenten und andere Paarung separat in Tabellen.txt.
Unterschiedliche Selektion und gekürzte Fenster erlauben keine direkte
Ursachenzuschreibung. Kein Verrechnen von Ertrag und Korrekturzeit.

3 Daten und Nachweis
tests/research_merkmal21.py mit geprüften Funktionen aus 20. PLAN.txt,
matrix.json und consumed.json vor Ziehung. index.jsonl und blocks.gz
wie PLAN. Je Arm [Zeilen,Bericht]. Zeilenformat wie merkmal20/README.
rates.json je Schlüssel und Arm. primary.json Mittel in Anteilen und
Schicht-SD in Punkten, result=[Delta,SE,nz,Intervall,Richtung/Praxis].
secondary.json nach Welt_Arm, subset = n<4. learn/eval und D/I, Phase,
Richtung. Mask=(richtiger Ort,erster vorhanden,zweiter vorhanden).
first-Zeit ab 0. time/offer nach Teilgruppe und 0 Orientierung,
1 echte Bestätigung, 2 indirekter Fokus, 3 zwei richtige Nachzustände.
offer=(unerreicht, Anzahl verfügbarer direkter Angebote). already
bezieht sich auf Auslese vor aktueller Detailmessung. Zeit 0 bezeichnet
Nachzustand derselben Gelegenheit. return enthält auch bereits passende
Fälle. Alle Zeitverteilungen einschließlich None und gekürzter Fenster
behalten. Vollständige Rücklese und erneute Auswertung vor acht Tests.
Delta und SE danach aus den Verlaufsquoten unabhängig nachgerechnet.

608 Folgen, 3360 Armverläufe, 1075200 Gelegenheiten, 3225600 Integrationen.
3142,55 s bis Ende Feldphase, 3197,54 s einschließlich Rückprüfung
und gemeinsamer Auswertung. Peak 48316416 Byte, kleinste freie Ressource
.39220846, größter Prüfrest 3,83e−16. Messpunktkontrolle einschließlich
Abschluss, keine lückenlose Garantie zwischen Prüfungen und beim Auslauf.
complete.json sichert Laufdateien, SHA256.txt zusätzlich nachgelagerte
Dokumentation. Keine Nachziehung, Übernahme oder Anschlussserie.
