DEC-AUSWAHL-15-EINMAL | 505e839f-7656-42bd-bcf9-463fa3c40dec
Einmal verbraucht. Buchung nur gemäß ../AUSWAHL15_ENTSCHEIDUNG.txt.
Soll in PLAN.txt und ../AUSWAHL14.txt. Isoliert in tests/research_auswahl15.py.

1. Tatsächlicher Ertrag einschließlich Erwerb
Primäre Trennung bei 6 und 16 erfüllt. Gesamtprognose für Regel 13
um einen Treffer zu hoch. Kein Ausschluss oder erneuter Lauf.
                                   Regel 13       Schutz
Hauptpfad 0–16 mit Ausfall         10/17          13/17
davon Suchtreffer auf 7 Angebote   6              6
davon freie Treffer auf 7 Angebote 4              7
verfehlte freie Angebote           6,8,16         keine
Kopie mit Angebot 14, nur 14–16    2/3            3/3
mit gemeinsamem Präfix 0–13        11/17          14/17
Die letzten beiden Zeilen beschreiben dieselbe Kontrolle. Takte 0,1
ohne Angebot, bei 2 echter Treffer am Gleichstand, bei 5 planmäßige
Suche an 1 statt Ziel 3. Im Hauptpfad ist 14 beidseits leer.
Auch ohne Ausfall bleiben die drei Unterschiede. Der Vorteil hängt
hier nicht vom Ausfall ab. Keine unabhängige Wiederholung.

2. Mechanismus und Abweichung
Identische Basis, Phasen, Orte, Adressen und Details bis einschließlich
5. Regel 13 speichert w_n,w_f, der Schutz S,D. Alle folgenden
Koeffizientenzahlen in Sechzehnteln. S=(w_n+w_f)/2, D=(w_n−w_f)/2.
Bei 3 ist D=15 in beiden Armen. Bei 4 liefert die alte Kante den
ersten Gleichheitsfund an 3. Regel 13 schreibt (16,8), also S=12,
D=4. Schutz schreibt (12,15). Kein Update aus der Leere bei 5.
Erst das Angebot nach 5 unterscheidet die Kanten. Die Ortswahl
verwendet unverändert research_change.focus ohne Koeffizientenzugriff.

H=(q03−q01)/κ mit κ=1e−5. Alt ist der über beide Halbschritte
abgebaute Bestand, frisch der zugelassene Zuwachs aus dem Vortakt.
Abstand ist Score 3 minus Score 1 in Einheiten 1e−9.
Takt Arm             Alt       frisch       H         Abstand Ort Treffer
 6   Regel 13      +0,860541   −0,2500    +0,610541   +135,094  3  nein
 6   Schutz        +0,860541   −0,9375    −0,076959    −17,029  1  ja
16   Regel 13      −0,484202   +0,1875    −0,296702   −131,302  1  nein
16   Schutz        −0,355092   +0,8750    +0,519908   +230,077  3  ja
16   Kopie 13      −0,623106   +0,2500    −0,373106   −165,113  1  nein
16   Kopie Schutz  −0,355092   +1,0000    +0,644908   +285,394  3  ja

Bei 7 bestätigt Suche 3 die geänderte Gleichheitsbeziehung. Im
Schutz wechselt S von 12 auf −9, D bleibt 16. Regel 13 hat nun
(−8,−10), also S=−9 und D=1. Korrektur der Vorrechnung aus 14
für Regel 13 mit r=exp(−0,3). Das Angebot nach 6 gehört schon zur
Gleichheit mit n=−1. H7=r·0,610541−0,75≈−0,298. Somit ist
H8=r·H7+1/16≈−0,158 statt +0,259. Der gemessene Abstand −34,970
führt an 1 vorbei am Ziel 3. Schutz erreicht 3 bei +88,983.
Der fehlende Fund bei 8 ändert auch die weitere Rechnung für 13.
Erst 9 liefert erneut einen Konfliktfund. Vorhersagen ab 8 sind
daher anhand der tatsächlichen Pfade zu bewerten.

Bei 11 bestätigt Suche 3 die Konfliktumkehr. Geschützt bleibt
S=−9 und D wechselt von 16 auf −8. Bei 12 erreichen beide Ort 1.
Für die nächste Gleichheit schreibt Schutz danach 5,625e−6 nach 1,
Regel 13 null. Bei 13 bestätigt die Suche die neue Gleichheitsregel.
14 verändert im Ausfallpfad keine Gewichte. Der Konfliktfund 15
lässt geschützt S=−14, während Regel 13 S von −12 auf −3 reduziert.
Bei 16 ist der Unterschied also auch Folge verschiedener früherer
Messungen und Altbestände. Die erste Trennung bei 6 isoliert den
Gewichtungseffekt am klarsten.

3. Kontrollen und Grenzen
Alle Angebote ungekürzt zugelassen. Gradienten mindestens 0,0221267,
maximale relative Spreizung kleiner 3,587e−6. |H| an allen obigen
Trennstellen über 0,039. Exakte Gleichstände nur bei 0,1,2 je Arm,
keine weiteren Abstände bis 1e−12. Keine Gewichtsänderung aus Leere.
Die beiden Koordinaten S,D benötigen zusammen mit den Spuren
15 logische Bits. Rückgerechnete w bleiben unbeschnitten. Physische
Speicherkosten sind offen. Keine selbstständige Bildung der Zeitspuren
und keine Lösung für dauerhaft fehlende Erstbelege.

Skalar mit eigenen Handlungen und eigener Sicht aus matrix.json,
ohne zusätzliche Feldintegration. Offene freie Wahl 1, danach
letztes volles Seitenzeichen mal jüngeres Reizzeichen als Polarität,
bei der Wahl mit dem neuen jüngeren Zeichen multipliziert.
Globales Bit 12/17, mit Angebot 13/17, verfehlt 8. Getrennte
Vorzeichentabelle 12/17 bzw. 13/17, verfehlt 4. Sofortige Inversion
der bekannten Klassenpolarität bei freier Leere ergibt 11/17 bzw.
13/17, zusätzlicher Fehler 16 nach Ausfall. Globale Inversion ergibt
12/17 bzw. 13/17, da 15 das Bit wieder bestätigt. Eine getrennte
Tabelle mit derselben quantisierten Aktualisierung und Kantenintegration
ist mathematisch identisch zum Schutz. Keine allgemeine Überlegenheit.

4. Originalbelege und Aufwand
old.json und new.json enthalten Hauptfolge und je drei Kopienzeilen.
mem/post sind Spur und Gewicht vor/nach Kontakt. extra ist das Angebot
für 1 und 3, offers endet mit Zulassungsfaktoren, gain enthält reale
Zuwächse je Kante. before/half/after zeigen Lasten und freie Mittel.
analysis.json enthält unter splits Alt, frisch, H, Abstand, Ort,
Treffer. verify.py prüft die gespeicherten Übergänge und Zerlegungen.
Exklusive Marke consumed vor erster Integration, measured vor Auswertung.
20/20 Quell- und 8/8 Abschluss-Hashes nachgelesen und bestätigt.
126517 Byte vor diesem separaten Bericht. 34 Haupt- und sechs
Kopienkontakte, 120 Integrationen, 4+2, seriell. Intern 0,669 s,
mit Start 0,777 s, beobachtete Spitze 37564416 Byte. Kleinster
freier Anteil 0,44947159, größter Prüfrest 2,621e−16. Kontrollen
nach Integrationen und Zweigen bis Abschluss. Zwischenräume und
Auslauf bleiben unsicher. Keine nachträgliche Anpassung oder Übernahme.
