DEC-MERKMALSVERKNUEPFUNG-22 | 4e539f39-4696-482b-b4da-eacf76299d5e
Explorativ. Das größte beobachtete Hindernis ist der Zugang zum
Gegenbeleg. Kein Nachweis eines allgemeinen Vorteils anderer Steuerung.

1. Abgleich und Hierarchie
MERKMAL19_PLAN.txt, merkmal21/PLAN.txt, README.txt, Tabellen.txt,
primary.json und secondary.json abgeglichen. Alle SHA256.txt-Einträge
und ausgewählte blocks.gz-Blöcke über index.jsonl geprüft. analyze.py
liest W fortlaufend per Index. episodes.gz je Schlüssel und Arm
[Start,Ende exklusiv,Status,erste richtige Nachorientierung absolut,
Kategorie,Ereigniszähler,späterer Abruf]. summary.json aggregiert.
PLAN.txt vor Auswertung. 288 Verläufe, alle 3637 Wechsel ab k64.
1483 bereits passend vor dem Detail des Wechsels, unabhängig von
späterem Verlust. 2154 zunächst unpassend einschließlich zwei ohne
Belegung, davon 708 korrigiert und 1446 bis Abschnittsende offen.
Erster richtiger Nachzustand genügt wie 21. Kein Stabilitätskriterium.

Offen, höchste erreichte Stufe        Anzahl  Anteil   Wechselende / Laufende
Keine E-Paarung                        222  15,35%       209 / 13
Nur Lücke oder irreführendes Paar      160  11,07%       148 / 12
Passendes Angebot nur am falschen Ort  106   7,33%        99 /  7
Am Ort, nur falsche Zweitadressen      949  65,63%       877 / 72
Passend gelesen, kein Rangwechsel        9   0,62%         7 /  2
Summe                                 1446 100,00%      1340 /106

382 (26,42%) ohne vollständige passende direkte Information, 1055
(72,96%) mit verpasster Information, 9 (0,62%) mit unzureichender
Verarbeitung bis zur Grenze. Die 160 zerfallen in 125 nur fehlende,
15 nur irreführende und 20 beide. Ein einzelnes Gegenpaar beweist
keinen dauerhaften Wechsel. Die Grenze ist keine sechste disjunkte
Ursache. 406 Abschnitte dauern 1–4, 298 5–8, 347 9–16 und 395 mindestens
17 Gelegenheiten. Unter letzteren 385 Adressfälle. Kein Extrapolieren
über das beobachtete Ende. Vollständige Kreuzung in link_open_cross.

2. Mechanik und Überschneidungen
5899 direkte E-Gelegenheiten in offenen Abschnitten. 493 nur erster,
1433 nur zweiter und 157 beide Werte fehlend, 402 vollständig irreführend
(davon 250 gelesen). Von 3414 passenden Angeboten 947 Ortsfehler,
2458 falsche Zweitadressen und 9 echte Paare. Überlappend 607 Abschnitte
mit Ortsfehler, 954 mit Adressfehler, 315 mit irreführendem Angebot.
link_open_patterns enthält jede gemeinsame Merkmalskombination.
In den 949 reinen Adresskategorien 515 nur falsche Fokusprognose,
340 zusätzlich Suchfehler und 94 nur Suchfehler bezogen auf erreichbare
passende Paare. Einschließlich der neun Lesefälle 860 Abschnitte mit
mindestens einer falschen Fokuswahl, 468 mit mindestens zwei.

Bei nichtleerem X bzw. Partner und falschem E-Zeichen wählt der Fokus
genau den unbelegten Slot eines konsistenten Paars. Gültige Null dort
liefert keinen Polaritätserwerb. Natürliche Alterung allein erhält
das Vorzeichen. Suche ignoriert die Prognose, kann aber Ort oder Slot
verfehlen. Bis zur Korrektur oder Begrenzung bei allen 2154 zusammen
2778 solche falschen Fokusentscheidungen und 758 Suchadressfehler,
zwei weitere Fehladressen nach Enthaltung. 720 passende Suchmessungen
und eine Fokusmessung. 707 der 708 Korrekturen bei Suche, die einzige
Fokuskorrektur durch Ersatzwahl bei leerer E-Bindung. 13 passende
Messungen zunächst ohne Kippen, vier später korrigiert. Für die neun
offenen Lesefälle jeweils genau ein passender Suchkontakt. Skalar
|D_vor| exp(−.15)−g aus rows[6][E], rows[5] bleibt jeweils positiv
(.001906 bis .051965), gleich dem Betrag danach. Die übrigen offenen
Fälle sind kein Beleg für zu trägen Umsatz.

3. Spätere Nutzung
Von 708 Korrekturen 105 ohne spätere YZ/ZY-Gelegenheit und 37 weitere
ohne vollständiges YZ/ZY. Weitere 66 ohne vollständigen Fokus am Ziel.
Unter 500 mit geeignetem Fokus 444 mindestens ein echter Zweittreffer,
56 keiner. Einschließlich Suche 479 mit Treffer bei vollständigem Paar,
493 mit irgendeinem zweiten Wert. Weder fehlende Gelegenheit noch ein
verpasster Abruf hebt die interne Korrektur auf.

4. Paarvergleich auf denselben Abschnitten
Arm          vorher  korrigiert offen   offen nach obigen fünf Stufen
Feld          1483      708     1446    222 160 106 949   9
Letzte        1491      709     1437    224 159 105 949   0
Exponentiell  1484      711     1442    224 161 105 947   5
Mehrheit      1809       10     1818    185 150  80 797 606
Unter je beidseits zunächst Unpassenden (beide korrigiert, nur Feld,
nur Vergleich, beide offen) letzte 695/0/9/1408, exp 705/0/4/1432,
Mehrheit 5/379/1/788. Die übrigen Ausgangskombinationen stehen in
vs_* und joint. Gleiches äußeres Ende, eigene Vorgeschichte und Zeit
bis Korrektur. Keine kausale Gleichsetzung der Risikogruppen.
F vorher richtig / Verlust / Wiedererhalt im Abschnitt bei Feld
3252/153/38, letzte 3207/176/43, exp 3233/162/39, Mehrheit 3496/0/0.
Mehrheit hält F besonders gut und reagiert selten auf neue E-Evidenz.

5. Lokaler Hinweis und kleinste Gegenprobe
Kein Zugriff auf Wechsel, Zielort, E/F-Rolle, äußere Verfügbarkeit oder
Gegenadresse im späteren Verfahren. Nur Ort, Paaridentität, erster
Nichtnullwert, eigene abgegebene Prognose, Phase und echter Kontakt.
Warnzustand gemäß PLAN nach gültiger zweiter Null im prognostizierten
direkten Fokus bis zum nächsten echten Paar derselben Kante am Ort.
Kein Reset an Wechseln. Alle W-Wertungsgelegenheiten mit solchem Fokus
und erstem Wert, einschließlich stabiler Zeiten. Mit Warnung E 3062/5196
vorab falsch, ohne 1347/5838. F 805/3482 gegen 261/7699. Keine
Kalibrierung, Wechselzeit und Wiederholungen nicht unabhängig.
Von 5196 gewarnten E-Wahlen 2262 reale Gegenadressen, 1676 Treffer,
1258 außen fehlend. Bei F 719/1879/884. Ein einmaliges Vertauschen
auf eingefrorenen Geschichten ergäbe +586 bei E, −1160 bei F. Diese
Rechnung kennt die Außenwerte nur zur Auswertung. Kein geschlossener
Gewinn, keine legitime E-Sonderbehandlung. Auch bei falscher Relation
kann eine Ausnahme einen Treffer erzeugen. Eine gemessene Null bei
Ausfall ist lokal ununterscheidbar von einer Null bei falschem Slot.
Nicht gewählter Slot und nicht angebotene Paarung bleiben ungelesen.
Kein eigener ungültiger Kontaktmarker in 21. Keine Null als Beweis
einer Gegenrelation behandeln.

Prüfbare Hypothese ist eine einmalige lokale Gegenprüfung nach wiederholter
erfolgloser Fokuswahl statt pauschal schnellerer Alterung. Je Ort und
Kante ein dreistufiger Zähler 0/1/prüfbereit. Zwei direkte prognostizierte
Nullen ohne bestätigtes Paar dazwischen, dann nächster geeigneter Fokus
einmal Gegenadresse und Zähler zurück. Echte Paare setzen zurück, andere
Kontakte unverändert. Kein Eingriff in unabhängige Suche oder Erwerb.
Zwei Nullen sind ein zu prüfender Vorschlag, kein optimierter Grenzwert.
Kleinster mechanischer Test aus selbst erworbener korrekter XY/XZ-
Vorgeschichte, zwei gleiche lokale Nullantworten bei verborgenem Wechsel
oder stabiler Beziehung mit zwei Ausfällen. Dann vollständiges direktes
Paar, indirekter Fokus, unabhängiger Direktabruf, weitere reguläre Suche.
Beide Orte, beide betroffenen Kanten, beide alten Vorzeichen je Kante,
beide sichtbaren Zeichen und drei Fortsetzungen (Wechsel, stabil,
einzelne Ausnahme beim Prüfkontakt) ergeben 96 Szenen je Arm.
Vergleiche unverändert, Warnprüfung und gleich häufige zeitversetzte
Gegenwahl ohne Nullinformation (einmal beim folgenden geeigneten
Direktfokus, entsprechende Gelegenheit zusätzlich vorsehen). Eigene
Messgeschichten, 4+2, keine erzwungene Wahl, Fehlpräfixe mitzählen.
Direkte Kosten, echte neue Bestätigung, Korrekturzeit, spätere indirekte
Treffer, F-Schäden und Wiedererwerb getrennt. Zusätzliche Exploration
allein und letzte Relation mit gleicher Suchregel als Gegenmodelle.
Keine Empfehlung zur Übernahme. Gleiche lokale Vorgeschichte erlaubt
keine sichere Unterscheidung. Ein Vorteil im Wechselzweig allein genügt
nicht. Keine Ausführung.

Aufwand 4,17 s Hauptauswertung plus lesende Gegenrechnungen, keine
Integration oder Ziehung. Historische Primärentscheidungen unverändert.
