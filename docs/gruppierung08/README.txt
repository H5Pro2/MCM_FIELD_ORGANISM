DEC-GRUPPIERUNG-08-EINMAL | eedc54af-48f3-46b9-8ba3-e4a3f74a061b
Alle primären Bedingungen erfüllt. Zahlen je Ort gleich.
40 Geschichten, 1280 nichtleere Suchen, 1100 volle Paare, 180
fehlende zweite Zeichen wie vorgesehen bei T-Doppeln. Kein Fehlort
bei Suchangebot oder Endzugriff. 40/40 ij und 40/40 jk richtig
erworben. Direkte Kante ik in allen Präfixzeilen bis zum Abruf leer.

Aufteilung    feste Treffer   falsch   offen   Ersatz
ijk                16            0       0       0
ij|k               16            0       0       0
i|jk               16            0       0       0
i|j|k               0            0      16       8
ik|j                0            0      16       8
Gesamt 64 tatsächliche zweite Treffer von 80, davon 48 feste.
16 gepaarte Endangebote je Ort mit identischen Messzeilen, gleichem
Siegel des kompletten Vorzustands, erstem Zeichen, Ortswerten,
Vorhersage und Adresse bei entgegengesetztem Ziel. Beide Trennungen
lassen Gleichheit und Verschiedenheit der äußeren Muster zu. Eine
feste Antwort wäre in genau einer der beiden Welten falsch.

Nur entscheidbare Fälle. Spalten richtig/falsch/offen. Gewichtung
zählt ijk doppelt und schafft keine zusätzlichen Beobachtungen.
Verfahren                      roh 48    gewichtet 64
aktiv                          48/0/0      64/0/0
jüngstes A                     16/32/0     32/32/0
vollständig getrennt           32/16/0     32/32/0
nur ij oder nur jk jeweils      0/0/48      0/0/64
Regel 06                        0/0/48      0/0/64
direkte Tabelle                 0/0/48      0/0/64
Tabelle mit Schließung         48/0/0      64/0/0
Wahrheitstabelle               48/0/0      64/0/0
Alle Kontrollen passiv. Einzelkanten allein lassen ohne vorgegebene
Gruppenzahl die dritte Relation offen. 06 erkennt nur jk aus zwei
A, das erste T als Ausgang fehlt dort. Aktiv wird der gemessene
Wert b von i beim Schreiben von −b an k bei Verbindung ersetzt,
bei Trennung erhalten und sonst gesperrt. Direkte Kanten kommen
nur aus vollen Rückmessungen. Ein tatsächlich getroffenes End-T
liegt erst nach der Wahl und bleibt in der isolierten Kopie.

Die einfache Tabelle genügt vollständig. Zweimal verbunden ergibt
−b, einmal verbunden und einmal getrennt ergibt b, zweimal getrennt
bleibt offen. Nur jk kann ijk und i|jk nicht trennen, nur ij kann
ijk und ij|k nicht trennen. Beide Tabellen mit Schließung bzw.
Wahrheitsregel bleiben auch in den zwei offenen Welten unentschieden.
Vorgegeben sind Rollen, Kontextbildung, stabiles Kopieren, lokaler
Vergleich und Schließung. Günstige Suche, feste Reihenfolge,
Erstzeichen bei A,B,C und Erfolgshälfte bei T ermöglichen Abkürzungen.
Kein Beleg für freien Erwerb, autonome Verknüpfung oder Feldvorteil.

Lokaler Integer je Ort mit 48 logischen Bits. Direkte Kanten 0–11
in Reihenfolge 01,02,03,12,13,23 (0 offen,1 gleich,2 getrennt),
Werte 12–19, B,C 20–23. Ab Bit 24 je Muster sechs Bit für Ausgang,
fremden Schreiber und Schreibwert. Werte 0 unbekannt,1 minus,2 plus.
Ein zweiter verschiedener fremder Schreiber löscht den Vergleich.
Komponenten nur temporär. Feld und Messsteuerung separat. Kein
Zugriff auf Protokoll, Anfangswert oder Welt. Unveränderter Sensor
4+2, Adresswahl nach dem ersten und vor dem zweiten Wert.

Aus workspace .venv/Scripts/python.exe -B docs/gruppierung08/verify.py
prüft Abschluss, Quellhashes, alle 80 Blöcke und Auswertung.
matrix.json Schlüssel Ort, Gruppenziffern für i,j,k, a,b,Zeitform.
l separat. rows.gz je Zeile Schlüssel, Zustandssiegel, Messzeilen,
Sollprodukt, zwei Endzeilen. Messzeile Grundwert, Richtung, Ort,
erster Wert, Prognose, Adresse, zweiter Wert, Felderwerb, lokales
Wort nach Messung, lokale Werte, Scores, Bestand, Feldwert und
Vorentscheidung. analysis.json all, raw, weighted und Einzelwelten.

10640 Kontakte, 31920 Integrationen, 32,551 s extern inkl. Prozess,
32,410 s intern vor Abschlussdatei. Spitze 45850624 Byte, Minimum
0,636574, maximaler Rest 3,312e-16 gerundet. Ein Worker und Thread.
Messpunkte je Integration und Zweig bis Abschluss, Zwischenräume
und Auslauf unsicher. Nur bestehende Buchung GRUPPIERUNG08_ENTSCHEIDUNG
referenziert. Keine Nachziehung.
