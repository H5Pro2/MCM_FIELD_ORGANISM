DEC-MERKMALSVERKNUEPFUNG-20-TECHNIK | c5d86957-b801-4a82-a6be-aff9e9eca1af
Technisch geeignet für den geplanten Vergleich mit separatem Hauptstarter.
Keine Aussage zur Wirksamkeit. Einmalfreigabe verbraucht. Keine Hauptfolge,
keine Schlüssel der Hauptdomäne, keine neue Budgetbuchung.

Belege
PLAN.txt, cases.json vor Verbrauch, consumed.json mit Quellenhashes und
Verweis auf MERKMAL20_ENTSCHEIDUNG.txt. tests/research_merkmal20.py
enthält den ausschließlich technischen Starter. checks.json synthetische
Prüfungen. complete.json umfasst Messkosten, Salden und Hashes. verify.py
prüft ab workspace rein lesend die Messentscheidungen und Prüfsummen.
rows.gz je Zeile Folgenindex, Verfahren, 320 Zeilen, Auswertung.
Messzeile Ort, erster Wert, Prognose, Adresse, zweiter Wert, Erwerb,
Decoder am Ziel vor und nach Detail, T/Dxy/Dxz/U, frei, Ortswerte.
Zeichen in Einheiten 1/256. cases.json je Folge j,E und Szenen aus
Richtung, beiden maskierten Werten, latenten Relationen, Ausnahmen,
Wechsel. Prüfstatistiken sind keine unabhängigen Leistungsstichproben.

Funktion
4×7 eigene Anfangszustände, 8960 Gelegenheiten. Je Szene vier bis fünf
verschiedene Adress-/Empfangsverläufe, gleiche Entscheidungen zulässig.
Nachrechnung aus tatsächlich empfangenen Paaren, exponentiell direkt
über Kontaktalter sowie explizite Feldfortschreibung, bestätigt alle
8960 Prognosen und Adressen. 578/520 XY/YX und 537/587 XZ/ZX Buchungen.
930 nichtleere indirekte Paare ohne Paarbuchung. 1655 gegenläufige
Werte mit Summe null, 196 Doppelnull-Szenen über die Arme. Eigene Wahl
aus Scores bzw. Suchphase, sensor prüft Reihenfolge, verbindliche Wahl
im Callback vor zweitem Zugriff. Erwerb nur aus gelesenen direkten
Paaren. Räumliche Summenwirkung bleibt erhalten. Ressourcenminimum
.434705, maximaler Prüfrest 3,33e−16. Armweise Rücklese und erneute
Auswertung identisch. 140 Wechselabschnitte, 56 ohne richtige E-Auslese
bis zur Begrenzung. Grenzen und Rückkehr zusätzlich künstlich geprüft.

TECH20 mit festem SHA-Prüfwort und getrennter Hex-Gegenrechnung für
S/W/N je 64 Positionen, reproduzierte Hashes. Seltene Verwerfung bei
Modulo-Rest nur statisch geprüft. Acht künstliche Intervalle bestätigen
±.390625 Punkte, SE .04737024, positive Grenzen .234303 bis .546947,
negative gespiegelt. Richtung eindeutig, praktisch gleichwertig.
Nullstreuung und nur 15 abweichende Verläufe bleiben offen. Strikte
Grenzen und Regelprüfungen siehe checks().

Aufwand und Entscheidung
26880 Integrationen, 27,009 s bis Schlussmessung, Peak 46190592 Byte
(44,05 MiB). Je Armgelegenheit 3,0144 ms inklusive Start, Schreiben,
Statistik und Rücklese. Feldsteuerung 25,650 s, Auswertung .302 s,
Kompression und Blockausgabe .124 s, Rücklese samt Gegenrechnung .384 s.
770439 Byte komprimiert inkl. Armberichte, 85,99 Byte je Gelegenheit.
Messpunkte je Integration, Arm und Abschluss, keine Garantie zwischen
Messungen und für Prozessauslauf.

Hauptplan 3360 Arme, 1075200 Gelegenheiten, 3225600 Integrationen.
Linear 3241 s, 88,2 MiB Armblöcke. Bei 4190 s intern ca. 949 s oder
29% Zeitaufschlag möglich. 384 MiB mit 16 MiB Abschlussreserve plausibel.
Selbst doppelte Blockgröße plus 608 unkomprimierte Szenenfolgen mit
je 13100 Byte ergibt rund 184 MiB. Kleine Alternative 1280 Arme,
409600 Gelegenheiten, 1228800 Integrationen, 1235 s, 33,6 MiB Blöcke.
1800 s und 160 MiB plausibel. Für beide 256 MiB Peak nur bei fortlaufender
Verarbeitung je Arm, keine vollständige Zeilenhaltung. Keine Garantie
für andere Systemlast, Kompressionsrate oder längere Verwaltungswege.

Vollumfang fachlich vorzuziehen. Vor Hauptstart gesonderte Entscheidung,
Buchung und statisch geprüfter eigener Starter mit eigener Domäne,
vollständiger Schicht-/Armprüfung, laufenden Blockhashes, eindeutiger
Verbrauchsmarke und passenden Grenzen. N ohne Wechseldeutung behandeln.
Technische Konstanten 28 Arme, fünf Wechsel, TECH20 und 115 s dürfen
nicht übernommen werden. Kleine Variante erfordert abweichende Schichtgröße
und Intervallfaktor gemäß 19. Keine Hauptfreigabe oder Anschlussausführung.
