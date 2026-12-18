DEC-GRUPPIERUNG-26-EINMAL | 17.12.2026 | 2850f130-4b41-48d9-b1b2-b1078001810e
Einmallauf verbraucht. Buchung ausschließlich gemäß ../GRUPPIERUNG26_ENTSCHEIDUNG.txt.

Je Ort 1 und 3 erreichte der Lerner 28/28 feste reale d1-Treffer mit beiden
Erstzeichen und 14/14 richtige Verweise. In allen 14 Zweigen blieb das Wort
des jeweils anderen Ortes bitgleich zum gemeinsamen Ausgangszustand.
Das betrifft nur dieses Wort. Jede Wurzel erwarb F zuerst dort, dann am
Prüfort, jeweils bei Angebot 5 mit dem vierten Vollbeleg aus 40 Gelegenheiten
mit insgesamt 20 Vollbelegen. G ist auch unmittelbar vor R separat geprüft.

Je Ort und Lage folgen für je 20 T-Angebote die Anzahl voller Belege,
Sperrung→Freigabe (Angebotsnummer ab eins), offene Prognosen und falsche
Prognosen sichtbar/verdeckt. Die Endproben zählen separat.
Fall und Endverweis       Lage −                     Lage +
S stabil +01              10   –     0  0/0          10   –     0  0/0
E Ausnahme +01            11  1→5    4  1/0           9   –     0  0/1
L Lücke +01               10   –     0  0/0           9   –     0  0/0
G ein Endpunkt +02        10  1→8    7  1/0          10  3→10   7  1/1
J beide Endpunkte +23     10  1→9    8  1/0          10  3→10   7  1/1
I Polarität −01           10  1→10   9  1/0          10  2→5    3  1/1
R von G zurück +01        10  3→12   9  1/1          10  1→10   9  1/0

Damit 139/280 Vollbelege, 63 offene und 9 sichtbar sowie 5 nur außen
erkennbare falsche Prognosen. Jeder sichtbare Fehler sperrte sofort.
Bis zur eindeutigen Freigabe einschließlich Auslöser brauchte I+ vier,
alle anderen Sperren fünf Vollbelege und höchstens neun weitere Angebote.
Keine falsche Neubildung. Unsichtbare Ausnahme und Lücken lieferten keine
Evidenz. Alle Ereignisse und Kandidatenzahlen stimmen mit matrix.json überein.

Passive Kontrollen je Ort auf denselben Vollmessungen
Festhalten am Zweigbeginn (bei R also G) liefert 12 richtige und 16 falsche
d1-Prognosen, Regel 24 liefert 10 richtige und 18 offene. Neustart ohne
Auslöser und Ausschlusstabelle erreichen ebenfalls je 28 richtige. Damit
belegt der Endwert keinen Vorteil gegenüber diesen einfachen Alternativen.
Sperre auf Kopien öffnet alle 28 Antworten, 14 Ersatzadressen passen.
Rücktausch zu F trifft 16 und verfehlt alle 12 geänderten Endproben.
d1 trennt die Änderungen nur von F. Alle 70 skalaren Auslesen über fünf
Diagnoseformen stimmen mit dem jeweiligen Gesetz überein. Diese Eingriffe
und Vergleiche erzeugen keine zusätzlichen Feldtreffer.

Mischfenster aus 25 rein skalar. Acht alte +01 mit x2=x1, acht neue +23
mit x0=x3 lassen bei Regel 24 allein die falsche +02 übrig. Lokal sperrt
Beleg 10. Die Restzahlen 16,8,4,3,2,2,2 lassen +02 und +23 offen.
Das schützt in diesem Beispiel, eine Garantie bei beliebigen Wechseln fehlt.

Vorgegeben bleiben sechs Spuren, signierter Paarvergleich, lokaler
Widerspruchstest, Altoption nach dem Auslöser, fünf frische Vollspalten
und Freigabe bei Eindeutigkeit. 60 logische Bits je Ort aus 12 Spur-,
35 Spalten-, 3 Füll-, 7 Verweis-, 2 Modusbits und einem Altoptionsbit.
Erworben sind Endpunkte und Vorzeichen. Gespiegelte Erstzeichen je
Fünfer ohne Bindung an A neu und gemeinsamer Quellplan begrenzen die Aussage
auf diese Sichtfolgen. Der Wechselzeitpunkt war dem Lerner unbekannt.

Prüfpfad und Verbrauch
PLAN.txt und matrix.json enthalten Vorhersagen, consumed.json die Marke.
blocks.json und rows.gz sichern Zweige und Rohdaten. analysis.json enthält
unter audit Ort, Fall, Zähler und je T Position, Prognose, Vollwert
(0 fehlt), Vor- und Nachzustand (Modus, Füllung, Altoption, Verweis),
Restzahl, Regel 24 und Neustart. verify.py reproduzierte die Auswertung
ohne Feldlauf. complete.json enthält Abschlusswerte und SHA-256-Prüfsummen.
26.754 Kontakte mit 4+2, 80.262/80.280 Integrationen, seriell ein Worker
und Rechenthread. Außen 80,47/150 s einschließlich Start, intern 80,33/145 s.
Gemessene Spitze 55.685.120 Byte unter 256 MiB. Kontrollen je Integration,
Zweig und Abschluss lassen Zwischenräume und Auslauf unsicher. Minimum
0,63657, maximaler Bilanzrest 3,782e−16 unter 1e−12. Kein Abbruch,
keine Nachziehung oder Übernahme.
