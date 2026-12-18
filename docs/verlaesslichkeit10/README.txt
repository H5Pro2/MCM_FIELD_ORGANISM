DEC-VERLAESSLICHKEIT-10-EINMAL | d04d609f-0888-4641-b6f1-72271ae04a94
Einmallauf verbraucht. Vier Hauptpfade und drei Q-Kopien gemessen.
Zwei Zellkopien fehlen. complete.json bescheinigt die geschriebenen
Dateien und Integrationszahl, keine vollständige Interventionsmatrix.

Abweichung und konkrete Prüflücke
09 Abschnitt 2 fordert bei bestätigtem Q und |R|=1 eine Gegenprüfung.
Das gilt auch bei R=−1 vor fb. Die Rechnung in Abschnitt 3 übersah
dies. B kehrt bei 286 die Präferenz 1 um, trifft 3 und markiert fb
(Index 5). X wählt 1 leer, trifft erst 288 an 3. Daher je B-Pfad
ein Mehrfund. Nach 222 eigener Gegenfund an 1, Q zunächst offen.
B bestätigt bei 238 am selben Schlüssel, X hat dort nur Leere und
widerlegt erst bei 240 mit 3. Kein Q-Update bei 254/256. Die spätere
Suche macht den neuen fb-Zeiger in B vergleichsbereit. Er bleibt
belegt, weil fb nicht erneut geprüft wird. BD schreibt hb bei 318
direkt auf 1, sperrt den Pool und behält regelgemäß den fb-Zeiger.

Ich habe in execute und remove fälschlich einen hb-Zeiger als
Voraussetzung für den Entzug verlangt. Bei 322 lag (5,true) statt
(7,true) vor. Deshalb wurden withdraw und restore übersprungen.
Die Vorprüfung hatte bei 286 manuell Ort 1 eingesetzt und den
abweichenden Fall nicht abgedeckt. Zulässig wäre gewesen, den
unabhängigen fb-Zeiger zu bewahren. Es liegt kein isolierter Nachweis
für den Zellbeleg vor. BD.json zeigt die direkte Nutzung bei 334 und
350, aber keinen Gegenlauf ohne diesen Beleg. Kein Nachholen oder
Ändern der verbrauchten Ausführung. 26 Kontakte blieben ungenutzt.

Hauptbilanz
Pfad   bis317  Suche gesamt   Wahl 318/334/350   sofort/später  Ist/Soll
BD       73         44              111              1/2          80/79
BS       73         44              111              0/0          77/76
XD       72         44              333              0/0          76/76
XS       72         44              333              1/2          79/79
312/1404 statt 310. Je Pfad 51 bis 221, weitere 16 Suchfunde,
vier db-Funde und sechs bzw. fünf eb/fb/gb-Funde. BS verliert alle
drei stabilen Angebote, XD alle drei geänderten. BD und XS lesen
nach 318 zweimal direkt. Regel I und X' wurden nicht ausgeführt.
Analytisch würde I nach einmaliger Umkehr bei db ab fb wie X handeln.
Für X' mit 133 würde B einmal und X zweimal treffen. Kein im Feld
beobachtbarer Alternativertrag, keine allgemeine Überlegenheit.

Deckung
Je Pfad fünf offene R-Urteile mit Ankerersatz bei 158,174,190,270,
302, davon vier Ersttreffer. bb ab 149 verworfen, vorläufige Fenster
145 und 161 separat verworfen. Bestimmte R-Urteile bei db,fb,hb
lauten 1,0,1. Bei BS und XD erneute hb-Urteile 1 bei 334 und 350,
nach Verwerfen bei 321 und 337 bleibt das letzte offen. B prüft
bei allen bestimmten Erstwahlen gegen, X nur bei db. Bei X/fb ist
288 Prüfwechsel zum alten Urteil. Keine zweite Wertung direkter Funde.
Pfad   Grund richtig/geschlossen/Hauptfenster    R richtig/geschlossen/bestimmt
BD                 5/7/8                                  0/3/3
BS                 5/6/10                                 0/2/5
XD                 5/6/10                                 0/2/5
XS                 6/7/8                                  1/3/3
Die Grundprognose ist stets 3. Gegenprüfungen können bei falschem
R-Urteil treffen. Offene Fälle erlauben keine eigene Gütewertung.

Kontrollen
D/S je Geschichte bis vor Detailzugriff 318 identisch einschließlich
Zustand, Wahl und Scores. Über B/X gleiche Tabelle, Anker 3, L=R=1,
Warnung und Prüfbit null, letzter Abschluss 302, Alter 16. Verschieden
sind Q, Zeiger und Kanten. Vor 318 liegen 01/03 in Einheiten 1e−5
bei B 2,46149/1,39681 und X 1,34884/2,50945. Kein isolierter
Vergleich zwischen den Geschichten selbst.

Vollständige BD-Kopien. Nach Suchmessung 309 nur Q von +1 auf das
erworbene −1 aus XD gesetzt. Angebot 1e−5 an 3 statt 1, Zulassung 1.
Vor 318 nun 1,34877/2,50953. Score3 minus Score1 von −2,35579e−7
auf +2,56839e−7, Wahl 3 leer. Rücktausch vor Angebot reproduziert
Original exakt bis auf Eingriffsvermerk. Spät vor 318 bleibt trotz
Präferenz 3 der ursprüngliche Abstand und die Wahl 1. Damit ist der
Einfluss von Q über die Angebote auf die Wahl bei festem fb-Zeiger
belegt. Die drei Kopien liefern 1+2+1 Funde außerhalb der Hauptbilanz.

Belege
BD/BS/XD/XS und early/back/late jeweils .json. mem/post enthalten
Fenster, Spalten, Zellen, Pool, Prüfbit, (L,R), Vormerkung, Leerzähler,
Warnbits, Q, Zeiger und Suchfreigabe. pre vor Detailmessung, raw
mit Vergleich und Eingriff, extra, offers, gain, before/half/after,
delta, grad, scores und gap. changes.json für späten Austausch.
PLAN.txt, matrix.json, consumed.json, measured.json vor Auswertung,
analysis.json, complete.json mit 13 nachgeprüften Hashes.
Vorprüfung ohne Integration. 1425 Kontakte, 4275 Integrationen.
6,117 s intern bis Schlusskontrolle, 6,232 s einschließlich Start,
62.980.096 Byte gemessene Spitze, 4.841.593 Byte vor Bericht.
Minimum G 0,0221267, Spreizung maximal 5,985e−6, volle Zulassung,
freie Gleichstände nur bei 0. Minimum freie Ressource 0,54403,
maximaler Rest 2,73521e−16 unterschritten. Messzwischenräume und
Prozessauslauf ungesichert. Keine Wiederholung oder Übernahme.
