DEC-GRUPPIERUNG-17-EINMAL | 8ad9b3fb-a6de-4d72-baf7-6fd690eaa92e
Einmallauf verbraucht. Buchung nur gemäß GRUPPIERUNG17_ENTSCHEIDUNG.
Beide Orte 1 und 3 erfüllen die Kriterien separat. Je Ort drei
zyklische a→b, je vier Erwerbszeilen. Keine unabhängigen Wiederholungen.

Je Ort 1230/1263 volle Suchpaare. 1197 Quellpaare und 33 volle
T-Produkte aus 33 Doppeln, je ein leerer Zweitzugriff. Kein Fehlort,
kein Update aus Null. Je Präfix zwölf Vergleichszeilen einschließlich
L ohne T, neun Prüfzustände und 20 Endangebote. Je Ort 48 feste
Treffer, 12 Enthaltungen, sechs Ersatztreffer, null falsche feste
Endantworten. S,E,W,R je 12/12 fest richtig. Bei L je Erstzeichen
gleicher eingefrorener Zustand und gleiche Adresse für beide
entgegengesetzten Ziele, genau eines erreicht. Der zweite Zugriff
darf die vorab festgehaltene Prognose nicht nachträglich ändern.

Erste Produktprognose vor jedem T-Doppel, keine Zählung der zweiten
Hälfte als neue Prognose. Nach Erwerb in allen sechs Präfixen a.
Stabil zweimal richtig. Erster Gegenbeleg f an x und Rückkehr r
an y jeweils mit bisheriger Achse falsch, danach genau {a,b}.
Auf erster voller Bestätigung E zurück auf a, W auf b, R auf a,
vor dieser Messung jeweils offen. L ohne Bestätigung bleibt {a,b}.
Keine falsche Zwischenumschaltung. Je Ort physisch nach Erwerb
sechs richtige, sechs erste Irrtümer und neun offene Prognosen.
Die Fehler sind bei Festhalten bis zum ersten Gegenbeleg unvermeidbar.
Je Präfix nach Pfaden gerechnet f in E,W,R und beiden L-Welten,
r einmal in R, also sechs erste Fehler statt zwei physischer.
Bestätigungen E,W,W in R und R ergeben vier offene statt drei.
Die beiden stabilen Prognosen zählen einmal. Die Suchhälften
garantieren unabhängig von der Prognose das volle Produkt.

Vergleich je Präfix, identisch in allen sechs Auswertungen
                            richtig falsch offen   S E W R L   gesamt
Aktive Menge                    8     0     2      4 4 4 4 2     18
Starre Achse                    7     3     0      4 4 0 4 2     14
Addition k=1                    7     2     1      4 4 2 3 2     15
Bleibende Maske                 2     0     8      4 2 2 2 2     12
Exaktes letztes Produkt         6     4     0      4 2 2 2 2     12
Tabelle mit Inversion           7     3     0      4 4 2 2 2     14
Sofortwahl                      8     1     1      4 3 4 4 2     17
Reset der Regel                 7     0     3      4 3 4 4 2     17
Übergangstabelle                8     0     2      4 4 4 4 2     18

Links zehn Produktentscheidungen, rechts 20 gespiegelte Zugriffe
einschließlich Ersatz. Nur die aktive Zeile ist realer Feldertrag.
Die passiven Zeilen bewerten dieselben Messungen mit zwei Treffern
je richtigem Produkt und einem je offenem. Korrektur zu 16 Abschnitt 3
für exakte Erinnerung. Auch in W bleibt y auf dem alten +, obwohl
b dort − verlangt. Daher vier Fehler (E x, W y, R x und einmal L)
und 12 statt 14 Treffer. Die Inversionsregel heilt E, aber weder
W y noch R x. Der Reset verwirft den auslösenden Beleg und alle
Regelinformationen. Vor der Probe werden alle Inhalte neu gemessen.

Gewichtung. Für ein ungeklärtes x sei w der tatsächliche Anteil
Wechsel unter den Verdachtsfällen ohne Bestätigung. Neue Achse raten
bringt w, alte 1−w, offen 1/2 pro Zugriff. Gleichstand bei w=1/2.
Bei w=1 bringt Sofortwahl in L vier statt zwei Treffer, bei w=0
null statt zwei. Bei unveränderten anderen Fällen also 15+4w
gegen 18, Gleichstand bei 3/4 und darüber Vorteil der Sofortwahl.
Allgemein mit Anteilen e für bestätigte Ausnahmen und l für L unter
Endzugriffen beträgt der Vorsprung gegen Sofortwahl e/4+l(1/2−w),
gegen Reset e/4. Mehr bestätigte Wechsel anstelle von E verringern
den Vorsprung. Ohne E und bei balanciertem L Gleichstand. Ein
Rateverfahren mit sonst gleicher lokaler Regel profitiert schon
bei w>1/2 durch Wahl von b in L, wenn es diese Quote kennt und
Fehlfestlegungen zulässt. Keine Häufigkeit wurde aus Kopien geschätzt.

20 Inhaltsbits und drei Mengenbits je Ort. Auslese aus tatsächlich
gemessenen Produkten und vorgegebenen Rollen, Dreierfenster und
Vergleichen. Die Tabelle bildet dieselbe Mengenregel ab. Die
stationäre Bestätigung nach einem einzelnen Gegenbeleg, das
günstige Suchdoppel und die eindeutigen Vergleichstreffer sind
Vorgaben. Keine freie Belegbeschaffung, beliebige Fehlertoleranz,
Langzeitmessung, besondere Feldüberlegenheit oder Architekturübernahme.

10.266 Kontakte zu 4+2, 30.798 Integrationen, 18 unter Obergrenze
durch erste Suchausrichtung an Ort 1. Ein Worker und Rechenthread.
32,2976905 s einschließlich Prozessstart, letzter interner Bericht
32,169663 s, Spitze 45.989.888 Byte. Minimum 0,636522 abgerundet,
maximaler Rest unter 3,217e−16. Kontrollen an Integrationen, Zweigen
und Abschluss, Zwischenräume und Auslauf unsicher. 955.835 Byte
vor README, Abschlussreserve gewahrt.

Prüfung ab workspace mit .venv/Scripts/python.exe -B docs/gruppierung17/verify.py
erfolgreich. complete.json sichert Laufdateien, consumed.json Quellen,
Plan und Matrix. Alle 126 SHA-256-Blöcke aus rows.gz gegen blocks.json
und matrix.json geprüft, analysis.json reproduziert. Je Block Schlüssel,
Knoten, Eltern- und Zustandssiegel, Suchzeilen und Endzeilen. Zeilen
wie 15, bei T zuletzt [Entscheidung, Vorprognose, Tripel, Mengenmaske].
audit enthält Schlüssel, Knoten, Tripel, Menge vorher, Prognose,
Messprodukt, Menge nachher. Bits 1,2,4 für N,B,C. Keine Wiederholung.
