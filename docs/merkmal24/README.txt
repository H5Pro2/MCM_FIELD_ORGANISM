DEC-MERKMALSVERKNUEPFUNG-24 | 85c85ac1-a7e2-475a-acd6-76df2239f7c3
Explorative Sekundärauswertung. In W enthält die Warnfolge zusätzliche
Information zur Fehlorientierung. Der Vergleich mit Verzicht auf eine
Prüfung zeigt keinen gesicherten unmittelbaren Gewinn. Keine Übernahme.

1. Historischer erster Prüfkontakt
PLAN.txt vor Auswertung. analyze.py liest nur Feldarme und Umwelt aus
merkmal21/blocks.gz anhand index.jsonl, prüft SHA256.txt, primary.json
und secondary.json. Ausgangspunkt merkmal22/README.txt und die Regel
in merkmal23/PLAN.txt, README.txt, analysis.json (384 Arme). Ab k0
je gewähltem Ort und ungerichtetem Paar, ohne Wechselreset. Keine
Prüfung bei Suche, fehlendem ersten Wert, Enthaltung oder YZ. Vollständige
Paare auch bei Suche löschen den Zähler. Zwei gültige prognostizierte
Nullen ohne solches Paar machen die nächste geeignete Entscheidung bereit.
Nicht empfangene Werte zählen nie als Null. An der ersten Prüfung
ist die gesamte Vorgeschichte real. Genau eine Gegenwahl je Verlauf
wäre möglich. Bei vorhandenem zweitem Detail ist dessen Gegenadresse
genau dann erfolgreich, wenn die ursprüngliche scheitert. Nur diese
unmittelbare Bilanz ist identifiziert. Keine simulierte Folgegeschichte.

Welt   n   Median k   falsch richtig Enthaltung   +    −   Ausfall  Netto
S     288     51        75    213      0         56  154     78     −98
W     288     40       146    142      0        102  104     82      −2
N      32     28        14     18      0          9   15      8      −6
N nur Übereinstimmung mit momentaner Relation. S/W gegen latente
Richtung vor Auflösung der Einzelabweichung. Keine Enthaltung kraft
Zugangsregel. Netto pro Prüfung mit deskriptivem 95%-Intervall S
−.340 [−.431,−.250], W −.007 [−.105,+.091], N −.188 [−.485,+.110].
Erwerb bewusst einbezogen. Weitere Markierungen auf fixierten Daten
inklusive erster S 1901, W 2686, N 458. Keine realen Eingriffszahlen.

2. Bedarf, Ausnahmen und Kosten
W getrennt nach geprüftem Pfad. Änderungen seit letzter realer
Paarmessung bis einschließlich Prüfkontakt, mehrere zählen auch bei
Rückkehr zur Ausgangsrichtung. Keine Verwendung dieses Labels zur Wahl.
                           n    +   −   0   Netto
E mindestens ein Wechsel 129   56  29  44   +27
E kein Wechsel            52   14  25  13   −11
F unverändert            107   32  50  25   −18
E 112/181 falsch, F 34/107. Bei E 12 echte Wechsel am Prüfkontakt,
86/29/8/5/1 Fälle mit 1/2/3/4/5 Wechseln seit Bestätigung. Bei F
fielen fünf Prüfungen auf einen Wechsel der anderen Kante. Einzelabweichung
des geprüften Pfads aktuell W 37 (15 auch mit früherem oder aktuellem
Wechsel dieses Pfads), davon +15/−10/12 wirkungslos. S 28, davon
+8/−2/18. Gewonnene Ausnahme kann eine falsche Beziehung verstärken.
Externe Ausfälle und falsche Adresse sind beim Nullkontakt lokal gleich.

Bis zum nächsten realen Paar desselben Pfades oder Ende lag in W bei
124 Prüfungen kein vollständiger indirekter Fokus am Ziel mehr vor.
Beim ersten solchen Fokus traf das historische Feld 76-mal, darunter
9-mal nach einem unmittelbar gefährdeten F-Treffer. In S 89 solche
historischen Folgetreffer. Exposition, keine Schätzung verlorener
Treffer. Auch ein sofortiger Gewinn kann Erwerb und spätere Wahl ändern.

3. Nullunabhängige Kontrolle
Alle 608 Verläufe erreichten mindestens 16 geeignete Fokusentscheidungen.
A mittelt vollständig über 16 Kalender nach Gelegenheitsrang. Jeder
Kalender prüft genau einmal, ohne Zugriff auf Nullen oder künftige
Daten. Erwartete Gewinne/Verluste/Ausfälle und Warnvorsprung je Prüfung
S 38,625/177,563/71,813, netto −138,938, Differenz +.142 [.059,.225]
W 61,063/152,813/74,125, netto −91,75, Differenz +.312 [.220,.403]
N 12,813/11,313/7,875, netto +1,5, Differenz −.234 [−.512,.043].
Unterschiedliche Altersverteilung möglich. B/C wie PLAN prüfen deshalb
Phase, bisherige Bestätigungshäufigkeit und Zeit seit letztem Paar.
Einheit Nettotreffer je Prüfung, Warnung minus Vergleich.
       B im Verlauf                   C phasen- und abstandsgleich
S   −.026 [−.082,.030]             −.003 [−.079,.073] n=287
W   +.080 [ .019,.142]             +.099 [ .007,.191] n=288
N   −.098 [−.288,.131]             −.213 [−.493,.068] n=30
B hat in W 187 Mehrfachzellen, nur dort +.124 [.030,.218]. C in W
zusätzlich +8,90 Prozentpunkte Fehlorientierung [3,56,14,23].
Nachträgliche Sensitivität mit exakter Anzahl statt Klassen (analyze.py
exact=(k%4,cnt,lag), nur diffC/support in sensitivity.json relevant).
W n=282 +.107 [.015,.199], Fehlorientierung +9,78 Punkte [4,54,15,01].
S n=276 −.020 [−.097,.058], N n=25 −.170 [−.499,.159].
B und C verwenden spätere unveränderte Kandidaten als mögliche jeweils
erste Eingriffe. Keine selbstständig realisierte Kontrollpolitik.
A/B gepaarte Verlaufsdifferenzen, C Jackknife mit ganzen Verläufen,
deskriptiv ohne Multiplizitätskorrektur. Keine Garantie gegen andere
Zusammensetzung der Pfade, Alter der Verläufe oder seltene Zellen.
Die zwei Nullantworten liefern bei W einen konsistenten Hinweis, in S
keinen entsprechenden Mehrertrag gegenüber abstandsähnlichen Kontakten.

4. Empfehlung für eine gesonderte Entscheidung
Kleine unabhängige geschlossene Mechanikprüfung, keine Hauptserie.
S und W je 16 Schichten wie 19 mal vier neue unabhängige Folgen à 320.
Drei eigene Feldarme je Folge. Basis, genau erste Warnprüfung gemäß 23,
genau eine nullunabhängige Exploration am Rang einer vorab unabhängig
zugeordneten Vergleichsfolge. Dazu je Schicht zwei feste disjunkte
Paare bilden, Rang des ersten Warnkontakts im jeweils anderen Verlauf
als vor Beginn des Kontrollarms festes Soll. Kein Zugriff auf dortige
Messwerte oder Antworten, keine Koppelung an eigene Phase oder Nullen.
Bei fehlender Warnung keine zugeordnete Prüfung, zu hoher Rang bleibt
unerreicht. Ausfälle und abweichende Prüfzahlen offenlegen, bei
Ungleichheit kein Aufwandssieg. Paar als Abhängigkeitseinheit.
4+2 unverändert, nach Prüfung normale eigene Fortsetzung ohne weitere
Gegenwahl. Außenfolgen und Maskierung wie 19, keine feste Prüfzeit.
128×3×320×3=368640 Integrationen. Technisch ca. 365 s aus 21,
vorab neu zu prüfen. Alle Verläufe einschließen. Direkte Bilanz,
indirekte Treffer bis Ende, E-Korrektur und F-Schäden separat gegen
beide Arme, insbesondere S-Kosten. Kein Nettourteil aus Weltenmittel.
Gegenhypothese bloße zeitliche Exploration. Die kleine Matrix prüft
den Mechanismus, nicht die Signifikanz kleiner Effekte. Keine Ausführung.

first.json enthält 608 Erstkontakte, summary.json Vergleiche und
Überlappungen. Hauptauswertung 3,64 s, zusätzliche Sensitivität rund
vier Sekunden. Keine Feldintegration, Ziehung oder Änderung alter Daten.
