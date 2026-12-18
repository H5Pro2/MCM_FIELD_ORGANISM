DEC-GRUPPIERUNG-04-EINMAL | 1199f7f8-9a3a-41a0-bae4-da8ff5998731
Primär erfüllt. Zahlen je Ort 1 und 3 identisch.
Aktiv 128/128 feste zweite Treffer. Keine falsche Festlegung,
Enthaltung, Ersatz oder Fehlort am Ende. Je Klassenfolge und q
32/32, davon 16 ältere Ziele (q1 Rang 3, q2 Rang 4) und 16 jüngste
(Rang 1). Je Zelle acht ältere Konflikte, insgesamt 32/32.
Je Geschichte 32 volle von 35 nichtleeren Suchkontakten über beide
Zweige, je Ort 1024/1120. Kein Fehlort dort, 96 reguläre fehlende
zweite Werte bei T-Doppeln. Je Ort 32 Geschichten, 64 q-Zweige,
128 isolierte Enden. Kopien sind keine unabhängigen Wiederholungen.

Passiv auf gleicher Vorgeschichte, Produktantworten vor Zugriff
                              richtig  falsch  offen
jüngstes A                       96      32       0
vorletztes A                     96      32       0
letztes T                        64      64       0
letztes T je Muster              64      64       0
Quellenfilter 02                  0       0     128
erworbene Kontexttabelle        128       0       0
ohne betreffende T-Diagnose      64       0      64
ohne ältere A-Aktualisierung     64       0      64
Keine passiven Felderträge. Der Quellenfilter behält auch die nie
gemessene ZX-Richtung als unbestimmte Möglichkeit. Nie leere Menge.
Ohne T des abgefragten Musters bleiben immer zwei Aufteilungen.
Die Auslese erhält weder Nullversuch noch erfolgreiche Hälfte,
Zeichen oder Zeitpunkt dieses Doppels. Nur bei s=t besteht Konsens.
Separat viertes vollständiges A als unbekannt gewertet. Die Zuordnung
bleibt eindeutig, nur bei älterem Ziel fehlt der Wert, auch bei
tatsächlicher Gleichheit. Beides anhand aller gespeicherten
Vorentscheidungen geprüft. Der Feldverlauf bleibt unverändert.
Kein Schluss auf Ununterscheidbarkeit des gesamten Feldzustands.

Vorgegeben sind Rollen XY schreibt, YX und XZ liefern die zwei
Kontextzeichen, YZ prüft, gerichtete Pfade, letzte Kontextwerte,
stabile Zweiteilung, Kopieren und Konsens. Sieben Masken 1..7
mit Bit 3 gleich null halten anfangs alle unbenannten Teilungen
offen. Nur die vier mit getrennten 00 und 11 tatsächlich geprüft.
Gemessene vollständige Produkte am gewählten Ort bestimmen die
verbleibende Aufteilung und Werte. Kein Löschen an einer Grenze.
Die Implementierung speichert die vollständige lokale Paarfolge
und rekonstruiert daraus die Masken, kein kompakter 39-Bit-Nachweis.
Alle Vorentscheidungen vor der zweiten Messung. Aktiver Filter ohne
Fallindex oder Phasenhilfe. Nur Suchadresse und Fokus nutzen Phase.
Die vierte A-Position ist nur in der passiven Auslassung vorgegeben.

Die einfache Tabelle ordnet 01 und 10 anhand der gemessenen T-Werte
den gegensätzlichen Ankern zu und liest deren letzte A-Werte.
Sie erklärt das Ergebnis vollständig. Günstiger Suchort, konstantes
negatives zweites Zeichen bei A,B,C (erstes verrät Produkt), feste
Anker, Reihenfolge und erfolgreiche Hälfte der T-Doppel erlauben
Abkürzungen. Kein Nachweis freier Gruppenbildung, Robustheit bei
Ausfällen oder eines besonderen Feldvorteils. Unveränderter Sensor
4+2, keine signierten Wahlslots und keine Produktionsänderung.

Prüfung aus workspace mit .venv/Scripts/python.exe -B docs/gruppierung04/verify.py
liest Quellhashes, Abschluss, alle 192 Blöcke und Auswertung.
matrix.json Schlüssel Ort,u,v,s,t,Reihenfolge und Sollangebote.
rows.gz je Schlüssel eine Zeile Schlüssel, Siegel, Messungen, dann
je q Schlüssel,q,Elternsiegel,Zweigsiegel,Messungen,Sollprodukt,Enden.
Messzeile Grundwert,Pfad,Ort,erster Wert,Prognose,Adresse,zweiter
Wert,Erwerb,Speicherhash,lokale Werte,Scores,Bestand,Feldwert,
Vorentscheidung. Dort Prognose/Adresse, Produktvektor gemäß arms,
Maskenausgaben aktiv/ohne T/ohne A und Quellenreste. analysis.json
enthält Kosten, Antwortzahlen und Aufschlüsselung nach Rang und Fall.

9664 Kontakte, 28992 Integrationen, 31,060 s extern inkl. Prozess,
30,928 s intern vor Abschlussdatei, Spitze 45727744 Byte, Minimum
0,636529, größter Rest 3,220e-16 gerundet. Ein Worker und Rechenthread.
Messpunkte je Integration und Zweig bis Abschluss, Zwischenräume
und Auslauf nicht lückenlos erfasst. Nur bestehende Buchung aus
GRUPPIERUNG04_ENTSCHEIDUNG referenziert. Keine Nachziehung.
