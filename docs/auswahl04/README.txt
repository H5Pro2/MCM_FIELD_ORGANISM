DEC-AUSWAHL-04-EINMAL | 1c7cba52-c020-4abe-9764-fd4daec56f93
18.12.2026 | Regulär beendet, einmalige Freigabe verbraucht.
Buchung nur referenziert gemäß ../AUSWAHL04_ENTSCHEIDUNG.txt.

1. Tatsächlicher Wahrnehmungsertrag
Je Verfahren vier eigene fortlaufende Feldpfade. Von 44 Kontakten
enthielten 20 planmäßig kein Detail. Alle 20 Pflichtzugriffe waren
vollständig, einschließlich des gemeinsamen U bei Takt 9. Dieses
widerspricht in P der früheren G-Zuordnung für Quelle 0 an Ort 1.
Es wurde ohne Kennung verarbeitet. Alle Verfahren wählten auch bei
Gleichstand einen Ort, keine Enthaltungen oder zusätzlichen Zugriffe.

Verfahren                  Orte P0 P2 Q0 Q2    Ende    Gesamt   Fehlwahl
Differenzfokus                   1  3  3  1     4/4     24/44       0
Fest                             1  1  1  1     2/4     22/44       2
Wechsel ab 1 je freier Wahl      3  3  3  3     2/4     22/44       2
Nachhall je Detailort            3  3  3  3     2/4     22/44       2
Nachhall getrennt je Hinweis     1  3  3  1     4/4     24/44       0

Damit zwei zusätzliche zweite Treffer je 44 Kontakte gegenüber
den ersten drei Kontrollen. Alle 24 nichtleeren Angebote erreicht.
Die vier Enden sind deterministische Fälle, keine Stichprobenschätzung.

2. Kontrollierter Eingriff
Differenz Score(3) minus Score(1) unmittelbar vor der Ortswahl.
Fall     Original         Tausch            Rücktausch
P0      −4,96837742e−8    exakt 0           wie Original
P2      +1,82304159e−7   +1,82304160e−7     wie Original
Q0      +1,64955626e−7    exakt 0           wie Original
Q2      −5,49090580e−8   −5,49090582e−8     wie Original
Alle vier Originalabstände über 1e−12 im Betrag. Bei den 24 freien
Hauptwahlen insgesamt zwölf exakte Gleichstände, alle vor dem Ende
auf leeren Angeboten (P bei 0,1,5 und Q bei 0,1,4). Keine von null
verschiedene freie Hauptdifferenz bis einschließlich 1e−12.
Bei Takt 8 war das Angebot gleich leer, die Wahl bereits verschieden.

Beide Kanten an 0 wurden intern umgekehrt. Kapazitäten, gebundene
Summen je Kante, Refraktäranteile, lokale Belegung, freie Ressourcen,
Phasen und Aktivierungen waren davor und direkt danach gleich.
Neu berechnete Differenzantwort, Tausch 3/4 reale Kopientreffer.
Nur Q0 verlor durch exakten Gleichstand und Vorrang von Ort 1.
P0 behielt den Treffer durch denselben Vorrang. Bei Quelle 2 änderten
sich die Zahlen geringfügig, beide Entscheidungen blieben erhalten.
Rücktausch vor Integration auf separater Kopie reproduzierte in allen
vier Fällen die vollständige protokollierte Originalzeile, 4/4.
Diese acht abhängigen Enden zählen separat. Die Richtung der Bestände
beeinflusste die Bewertung kausal und änderte in Q0 den Ertrag.
Der Eingriff erzeugte keine robuste Gegenpräferenz.

3. Nur skalare Gegenrechnungen
Takt 10 allein oder jüngster voller Ort 1 ergibt 2/4. Erstzeichen
allein am Ende liegt erst nach der Wahl vor. Frühere Erstzeichen
unterscheiden G (−) von U (+) bei der festen Suchkodierung bereits.
Mit Hinweis und Ort genügt daher das Merken des Ortes mit negativem
Erstzeichen je Quelle für 4/4. Auch der letzte G-Ort allein ist in
beiden Welten 3 und liefert fest 2/4. Mit der zugehörigen Quelle
(P bei Takt 7 Quelle 2, Q bei 6 Quelle 0) und Bijektionswissen ergibt
sich die ganze Zuordnung und damit 4/4. Die Zeitposition des letzten
G kann diese Quelle ersetzen. Das gemeinsame U bei 9 ändert keinen
additiven Kontrastwert außer durch Verfall.
Bei Spiegelung i→2−i einschließlich der Schlussquelle und Mitspiegelung
der Zuordnung bleibt die Phasenfolge 0,0,1,1,2,2,3,3,0,1 für die
ersten zehn Kontakte. Nun hat Quelle 2 sechs und 0 vier Vorbesuche.
Die Endphasen sind folglich für 2 gleich 2 und für 0 gleich 0.
Für Endreihenfolge P2,P0,Q2,Q0 bleiben die Sollorte 1,3,3,1.
Bei festgehaltenen Weltgesetzen statt mitgespiegelter Zuordnung
vertauschen sich P und Q. Keine Messung dieser Spiegelungen.

4. Mechanik und Grenzen
Vier numerische Basiswerte, zwei Abfragen am gewählten Ort, bestehende
Phasenadresse. prepare, passive Antwort, focus und joint mit beiden
Messwerten. Kein path oder H im Entscheidungsweg. Die örtlichen
Produktbestände werden zur Gesamtbindung zusammengefasst, dazu bleibt
Erholung. Keine signierte Zusatzspur. Gemeinsamer numerischer Zustand
umfasst vier Aktivierungen, vier Kanten mit je drei Beständen, je Ort
Gesamtbindung und Erholung sowie vier Phasenzähler. Binär64 für die
reellen Größen, vier Phasen je Quelle. Logischer Zusatzspeicher für
die Wahl bei Feld und fest null, Wechsel ein Bit, Nachhall zwei bzw.
vier Binär64-Werte (128 bzw. 256 Bit). Je Kontakt B² mal Altwert,
danach |Summe der gemessenen Zeichen| addiert. Python-Objektaufwand
ist darin nicht enthalten. scores und gap in Kontrolldateien sind
die mitgeführten Feldbewertungen vor Überschreiben der freien Wahl.

Der Fokus nutzt eine frühere gemeinsame Hinweis-Detail-Anregung bei
erneutem Hinweis. Die vorhandene Ringgeometrie, Suchphasen und der
Zusammenhang zwischen Kontrast und späterem Angebot sind vorgegeben.
Kein Vorsprung gegenüber getrenntem Nachhall und kein Nachweis einer
frei erworbenen Verknüpfung zweier zeitlich getrennter früherer Kontakte.

5. Nachweise und Aufwand
../../tests/research_auswahl04.py, PLAN.txt, matrix.json mit Sicht und
Phasen, Kopierprüfung vor Integration, JSON-Rücklesen, consumed.json
mit Quellhashes. Je Pfad enthält die JSON-Datei elf Zeilen und
gegebenenfalls Tausch und Rücktausch. before, half und after zeigen
beide Fortschritte mit freien Ressourcen und Kanten. measured.json
vor Auswertung nach 1,5935 s, analysis.json und complete.json.
verify.py bestätigte separat Hashes, Pfadkontinuität und Ergebnisse.
228 Kontakte 4+2, 684 Integrationen, ein serieller Worker und Thread.
1,785 s einschließlich Start von 30 s, intern 1,659 von 25 s.
Spitze 41.058.304 Byte unter 256 MiB, Minimum 0,5753331,
maximaler Bilanzrest 2,677e−16 unter 1e−12. 2 MiB Beleggrenze
inklusive 256 KiB Reserve. Messpunkte je Integration und Pfad bis
Abschluss lassen Zwischenräume und Auslauf unsicher. Keine Nachziehung.
