DEC-AUSWAHL-17-EINMAL | 5e700bc4-f04f-4a5e-9513-d5f62f145cf7
Einmal verbraucht. Buchung gemäß ../AUSWAHL17_ENTSCHEIDUNG.txt.
Soll in PLAN.txt und ../AUSWAHL16.txt. Code tests/research_auswahl17.py.
Primärkriterien erfüllt. Keine Änderung der gemeinsamen Module.

1. Rekonstruktion vor Verbrauch
Vorprüfung bestanden bei c.count=0. matrix.json/proof enthält den
rekonstruierten Zustand, Lasten, Zeit, ursprüngliche und umgerechnete
Spuren und Gewichte. Alle 14 Abschluss- und 20 Quellhashes aus 13
geprüft. Keine Integration für die Wiederherstellung. Verwendet wurden
1_Bm.json[0][52].before und mem, exakt gleich 51.after und post.
Weder Ziel noch Folgezustand gingen in restore ein.

DetailState besteht aus field und edges. Geometrie, vier IDs und
Reihenfolge, Positionen 0–3, Offsets −3,−1,1,3, keine periodische
Achse, Dock und Trägerzuordnung aus DirectedDetailTests.setUp.
SharedMCMField.advance und MCMNeuronLayer.advance erhalten diese
Anatomie sowie die in der Ausgangskonstruktion inaktiven Komponenten
substrate und development. Vier geordnete Endpunktpaare einzeln
abgeglichen, beide Richtungen und Refraktäranteil aus before.edges.
Lokale Tripel, Aktivierungen und Phasen aus before. Freie Mittel aus
der Anatomie abzüglich lokaler Last neu berechnet. Serialisierter
Rückvergleich aller ledger-Felder ohne Toleranz. Alte Zeichen −,−,
Gewichte −16,+16 ergeben S=0,D=−16 in Sechzehnteln. Beide neuen
Prüfbits wie vorgeschrieben gelöscht.

Zeitnachweis aus research_auswahl13.contact und research_shared19.
Pro Kontakt zwei übernommene Halbschritte. Die passive Rechnung
übernimmt keinen Feldzustand. Vor 52 daher Neuronentick 104.
Letzter Basiskontakt contact(515) ohne Quelle, frame515, vier Nullen,
organism.test 515–520 bei 10 Hz. Detailwerte sind separate Eingänge
des Integrators. _commit in research_detail_contact übernimmt das
Nachbild unverändert, daher durchgehend null ab Initialisierung.
Wahrnehmung bei 104 hat Basiskontakt null und lokale Samples aus 103.
Deren Aktivierung stammt aus 51.half, nicht aus 51.after. Sample-IDs,
Feld-ID, Vorzeit, relative Positionen, Aktivierung und Nachbild direkt
konstruiert und für jedes Neuron mit _perception_for gegengeprüft.
Die dafür benutzte Quellansicht bei 103 liefert nur die dort
gelesenen Größen. Sie ist kein zusätzlicher historischer Start.
Kopie, Bilanz, JSON-Rücklesen, Phasen und Sicht vor Marke geprüft.
Die Invarianten folgen aus dem Code, kein historischer Vollobjekthash.
Zusätzlich nach Start exakter Abgleich der Kontakte 52–58 und beider
59 bis vor Umbuchung mit dem Archiv, einschließlich der numerischen
Antworten und äquivalent umgerechneten Gewichte. Keine Präfixabweichung.

2. Reale Messungen, einschließlich der erfolglosen Zugriffe
common.json 52–58 einmal gemeinsam, vier Treffer bei 53,55,56,58.
Je sechs Kontakte 59–64 ab eigener Kopie. Lediglich die sieben
gemeinsamen Kontakte werden in beiden Ertragsquoten berücksichtigt.
Arm             Orte 59–64     Treffer dort       Ertrag 52–64
Schutz 15       3 3 1 1 3 3    61,63                 6/13
Abschwächung    3 1 1 1 3 1    60,61,63,64           8/13
Zwei zusätzliche Treffer, kein bisheriger Treffer verloren.
Historische Takte vor 52 sind nicht in den Quoten enthalten.

52 setzt das erste Bit. Bei 52,54,57 folgt jeweils Konflikt, daher
keine Umbuchung. Die Suche 59 an 3 ist erneut leer und die folgende
Gleichheit noch offen. Nach Abbau werden 4,602234496e−6 allein von
0→3 in die Refraktärlast derselben Kante übertragen. Gleiche Last
an beiden Enden, keine erneute Erholung, keine Gewichtsänderung.
Kein Gegenort im Lernpfad. Die freie Wahl bleibt research_change.focus.

Bei 60 kippt Score 3 minus Score 1 von +171,121 auf −32,545 in
1e−9. Der echte Fund (+1,−1)/256 an 1 setzt S auf 12/16. Bei 61
und 63 nur Konfliktfunde, bei 62 Fehlwahl 1 trotz Angebot nach 3.
D bleibt −1, S bleibt 12/16. Bei 63 schreibt die neue Gleichheit
7,5e−6 nach 1. Bei 64 Abstand −5,818e−9, echter Fund an 1, erst
danach S=15/16. Schutz allein +99,729e−9 und leer an 3.

cut.json ab vor 63. Gleiche Messung und Gewichte bei 63, allein
das geplante S-Angebot entfällt vor gemeinsamer Zulassung. Bei 64
Abstand +160,133e−9 und leer an 3. Damit ist der spätere Beitrag
des aus 60 erworbenen Werts von bloßer Restermüdung getrennt.
Ein Treffer aus zwei Kopienkontakten gegenüber zwei im Original.
loss.json ab vor 61. Nur 61 beidseits leer. K-Prüfbit gesetzt,
D unverändert. 62 gleicher Fehler, 63 bestätigt K und löscht das
Bit, 64 trifft. 2/4 gegen 3/4. Beide Kopien sind abhängige Kontrollen.
Leere unterscheidet intern Ausfall und Fehlort nicht. Ein tatsächlicher
widersprechender Vollfund lag in diesem Teilversuch nicht vor.

3. Einfachere Erklärungen
Nur skalare eigene Sicht ab gemeinsamer Messung 59. Bei 60–64 sind
die Ziele 1,1,3,3,1 und die festen Suchen 61 und 63 treffen.
Freier Wechsel 1,3,1 erreicht 5/5, Gegenphase 3,1,3 erreicht 2/5.
Wer nach leerem E an 3 bei offenem E die andere Seite prüft und
nach eigenem Fund die bestätigte Polarität direkt nutzt, erreicht
5/5. Lokale Ermüdung nach größter freier Kapazität ergibt ebenfalls
5/5. Aus den eigenen Funden bei 60,61 an 1 und 62,63 an 3 folgt
wie in 16 gerundet freie Kapazität 1/3 bei 60 0,719/0,664,
62 0,553/0,739 und 64 0,643/0,561. Die Kantenlast liegt weit
unter den Abständen. Jeweils zuzüglich vier Treffer bis 59 also
9/13 oder 6/13. Keine weiteren Feldläufe. Eine einfache Halbierung
nach 59 erzeugt denselben Erstzugang. Die zwei Prüfbits sind hier
nicht als notwendig erwiesen. 17 logische Bits einschließlich
Schutz, keine physische Speicherabrechnung. Keine allgemeine
Überlegenheit oder Garantie bei fehlender Konkurrenz.

4. Aufwand und Integrität
7+12+4+2=25 Kontakte, 75 Integrationen bei 4+2. 0,676 s intern,
0,781 s mit Prozessstart, seriell, beobachtete Spitze 38043648 Byte.
Kleinster freier Anteil 0,53333, größter Prüfrest 1,968e−16.
Alle Zulassungen eins. Gradienten über 0,02212, relative Spreizung
unter 2,069e−6, gerichtete Quellsumme unter 3,112κ. Alle Abstände
betragsmäßig über 1e−12. Kontrollen nach Integrationen und Zweigen
bis Abschluss, Zwischenräume und Auslauf unsicher.
consumed vor erster Integration, measured vor Auswertung. 38/38
Quell- und 11/11 Abschluss-Hashes nachgelesen und bestätigt.
112055 Byte vor diesem separaten Bericht. Pro Zeile mem/post für
Spuren und S,D, flags und flags_after für die Bits, unbooked/after
vor und nach Umbuchung, planned/extra für Soll- und Istangebot.
Keine Wiederholung, Nachjustierung oder Übernahme.
