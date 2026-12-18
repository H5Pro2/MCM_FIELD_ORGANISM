DEC-MERKMALSVERKNUEPFUNG-11 | b1868397-f740-495d-be90-c3e8974abfff
Explorative Sekundärauswertung nach PLAN.txt. Der Befund aus Runde 10
bleibt unverändert. F Feld, E exponentiell. Hauptzellen 00,01,10,11
wie dort (Wechsel 0/5%, Ausfall 0/25%). Alle k ab 0, Wertung ab 64.

1. Erste Trennung
Je 192 Verläufe. Erste unterschiedliche interne Ausgabe p und erste
verschiedene Adresse fallen stets zusammen. Je Zeile erste Adresse
früh/spät, erste unterschiedliche empfangene Werte früh/spät, Verläufe
mit verschiedenen Adressen im Wertungsfenster, dort F/E/gleich.
00  4/6    4/6     6     4/16/0
01  4/13   4/12   14    56/24/30
10 21/41  21/41   47   100/123/0
11  8/45   8/45   49   119/167/100
142/768 mit unterschiedlicher Prognose, 626 ohne. 128 sofort verschiedene
Werte, 13 erst zwei Gelegenheiten später, 01/j3/s+/n25 ab k112 andere
Adresse, nie andere Werte. 37 frühe Trennungen, davon 11 mit 71 weiteren
Adressunterschieden im Wertungsfenster. Insgesamt 116 betroffene Verläufe
im Fenster, maximal 26 Unterschiede je Verlauf. Nullkontrolle separat
21/32 erste Prognosedifferenzen (6 früh), 20 betroffene Verläufe im
Fenster, 119/120/0. Sie geht in keine Hauptzahl ein.

2. Mechanismus auf gemeinsamer Messgeschichte
Am Abruf k für vollständige Paare i<k gilt w_i=sign(x_i y_i) B^(2(k-i)-1).
D=Summe w_i g_i. Konstantes g=A liefert A B E, also dieselbe Entscheidung
wie E. Für alle 142 ersten Konflikte und 13 verzögerten ersten Wertkonflikte
bestätigt. Maximaler numerischer Rest über die Rekonstruktionen 3,34e-16.
Bei allen vollständigen Kontakten g=A(1-L-R-Q-U) bis auf Rundung, kein
Hinweis auf eine weitere wirksame Zulassungsschranke. A=1-exp(-.2),
B=exp(-.15). L,R lokale leitende und refraktäre Polaritätslasten vor
Detail. Q,U halbe Summen der leitenden bzw. refraktären inzidenten
Ortsbindungen am Ziel. Rekonstruktion ab leerem Bestand pro Kontakt
U'=exp(-.1)U+(1-B)Q und Q'=1-frei'-L'-R'-U'. Hinweis ohne Neubildung.
q0 ist die gespeicherte gerichtete Kante 0 zum Messort. Vollständige
Kantenaufteilung, abgewiesene Einzelangebote und schnelle Vektoren fehlen.
Die größten absoluten Terme der Differenz zu konstantem A entfallen
134-mal auf L, achtmal auf R. Der gemeinsame direkte Q,U-Term ist über
alle 155 Konfliktpunkte höchstens 1,59e-6 im Betrag. Ihn rechnerisch
wegzulassen kippt keine erste Entscheidung. Indirekte Ortswirkungen auf
die Vorgeschichte bleiben möglich. In 96/142 Fällen folgt E der jüngsten
Relation und F der älteren Gegenrichtung. In allen 96 war der jüngste
Erwerb kleiner als das mit |w| gewichtete ältere Mittel. In 46 Fällen
folgt F der jüngsten Relation, davon 45 mit größerem jüngstem Erwerb.
F traf die latente Richtung in 69/142 Fällen (3,9,39,18), keine Schätzung
des Gesamtnutzens. F kennt weder Wahrheit noch Wechsel.

Beispiel 00/j1/s-/n4 k226. Ältere Beiträge zusammen -.08069721,
k225 g=.10985644 liefert +.09455431 nach Alterung. F +.01385710,
konstant -.00207085. Die vorangehenden negativen g bei k217,218,220,222
waren .08772,.08210,.08916,.09527. Der freie Anteil war beim letzten
Paar höher. Umgekehrt bei 00/j1/s-/n26 k30 ältere +.10120243 gegen
-.09622062 aus k29, F +.00498181, konstant -.01651506. Die Ressource
bewertet Verfügbarkeit und Erwerbsdichte, keine markierte Verlässlichkeit.

3. Bilanz aller 739 Wertungsadressen (F gewinnt/E gewinnt/gleich)
Bis zur ersten unterschiedlichen Beobachtung einschließlich 47/57/12,
danach 232/273/118. Die ersten 116 Entscheidungen mit gemeinsamer
Werthistorie sind keine 116 unabhängigen Ereignisse. Je Zelle unmittelbar
1/5/0, 7/5/3, 20/21/0, 19/26/9. Folgedifferenzen enthalten Rückwirkung.
Gesamt 279/330/130 wie secondary.json. Alle Gleichfälle sind Ausfälle.
j1 169/202/90, j3 110/128/40. Aktueller Wechsel ja 12/17/5, nein
267/313/125. Einzelabweichung ja 28/22/12, nein 251/308/118.
Ausfall ja 0/0/130, nein 279/330/0. Die Ereignisachsen überlappen.
Eigener Abstand 2,4,6,8,>8 Kontakte
F 60/63/12 132/48/41 18/47/12 30/24/16 39/148/49
E 60/63/12 49/179/49 47/13/13 24/36/17 99/39/39
Diese endogenen Abstände sind keine zugewiesenen Ursachen. Vollständige
gemeinsame Aufschlüsselung pro Fall in addresses.jsonl.

4. Vor der Auflösung verfügbare Reserve
Bei vorhandenen x,y und p ungleich null, einschließlich Suche, Fehler
gegen tatsächlich vorliegendes y. Für |D|/A unter .25, .25 bis unter 1
und ab 1 jeweils 8873/13242, 15528/77092, 4775/38957. Kleiner Betrag
nach langer Pause und Konkurrenz bei hoher Last sind verschieden.
Bei L/A<.25 und geringer Konkurrenz lagen alle 7464 Fälle nach >8
Kontakten, 5148 Fehler. Bei L/A>=1 und hoher Konkurrenz 838/2733
Fehler, geringer Konkurrenz 5438/43020. Hohe Konkurrenz heißt
2 min(L+,L-)/L >= .5. Bei gleichem Abstand zwei und hoher Last:
Zelle   hohe Konkurrenz   geringe Konkurrenz
00      52/572            1559/15477
01      58/298             738/6983
10     449/993            1707/11030
11     218/510             790/5093
In 00 fehlt diese Risikorichtung. Über alle Lasten Nullkontrolle bei
hoher Konkurrenz 536/1123, sonst 2508/5021. Deskriptive Häufigkeiten
mit serieller Abhängigkeit und selektiver Messgeschichte. Keine
kalibrierte Sicherheit und kein kausaler Nachweis.

Entscheidung. Die variable Zulassung allein zeigt keine belastbare
Trennung von Ausnahme und Wechsel. Es gibt eine engere mechanische
Hypothese: Ohne neuen Erwerb schrumpfen beide Leiter gleich, daher bleibt
relative Konkurrenz erhalten. Bei hoher Last und kurzem Abstand könnte
sie frischen Widerspruch anzeigen, während geringe Last nach Pause
fehlende Aktualität anzeigt. Zuerst unabhängig prüfen, ob diese Größen
bei gleichem Abstand und vergleichbarer Reserve über E und die letzte
Relation hinaus Fehler vorhersagen. Ohne solchen Zusatznutzen mehrere
überlappende Merkmale und wechselnde Lücken priorisieren. Keine Umsetzung.

Dateiformate und Aufwand
paths.jsonl [Schlüssel, erste k je Ereignis (fehlend=nie), Anzahl spät].
addresses.jsonl [Schlüssel,k,Wechsel,Abweichung,Ausfall,seit Wechsel
oder null,Abstand F,E,gemeinsame Werthistorie,Ausgang,Ort F,d F,Ort E,d E].
conflicts.jsonl.gz [Schlüssel,k,Erstereignisse,D,konstant,Beiträge zur
Differenz L/R/Q/U, Liste [i,w,g,L,R,Q,U,q0]]. Frei=1-L-R-Q-U.
summary.json enthält auch Nullzelle. risks nach Zelle/Reserveklasse/
Lastklasse/Konkurrenz/Abstand, Klassen 0..2 wie oben. analyze.py seriell,
15,52 s intern, Peak 24666112 Byte, Rohdaten fortlaufend inklusive
SHA256 gegen complete.json. Messpunkte je Verlauf. Keine neue Integration,
Ziehung oder alternative Feldentwicklung.
