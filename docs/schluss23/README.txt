DEC-SCHLUSSFOLGERUNGEN-23-EINMAL | 2235046f-b488-4a3f-85e3-a2eed0f5f822
Alle Teilziele erfüllt. Nur gemeinsame Kandidatenprüfung aktiv.
Je Ort identisch. 20 Kernvorgeschichten, davon acht mit voller
Identifikation bei Puls 46 und zwölf bei Puls 60. Alle 22 Möglichkeiten
anfangs offen. Jede Messung ließ die wahre Möglichkeit bestehen.
80/80 tatsächliche Kerntreffer ohne Ersatz. A(2,0) und A(4,0)
beider Polaritäten doppelt gewichtet, keine neuen Wiederholungen.
Gewichtet 96/96. Passive Endadressen auf identischem Verlauf:
A-Tabelle 48, Wechselparität 48, Teilbarkeit 48 reine Ersatztreffer
(alle Abstände größer als fünf), jüngster Puls 48, Dreibit-Tabelle 96.
Letztes Produkt mit Bitänderung d=0..8: 48 64 48 48 48 48 64 48 48.
Optimale nachträgliche Gruppengrenze mit Signatur und Endfenster 48,
zusätzlich je einem festen Abstand 48 80 64 48 64 80 64 64 80.
Die Dreibit-Tabelle nutzt gemessene frühere Bits an 1,5,7 bei der
vierten Vollmessung und die feste Zuordnung der Signaturen. In der
statischen Vorprüfung korrigierter Übertragungsfehler der passiven
Zielbitliste bei L=5,r=1/2. Maßgeblich E wie SCHLUSS22. Kein Neustart.

Je Ort acht weitere Geschichten, je zwei pro Typ. agree zwei Kandidaten
mit offener Länge und acht korrekte feste Antworten. phase zwei
Kandidaten mit bekannter Länge fünf, split zwei mit offener Länge,
empty alle 22. Je acht Enthaltungen und vier Ersatztreffer pro
letztgenanntem Typ. Keine falsche feste Endantwort, kein Fehlort.
Je Ort 124 volle XZ-Paare bei 280 Diagnoseangeboten. Gemeinsam
176 richtige feste Antworten und 24 Ersatztreffer bei 48 Enthaltungen.
Keine Rückwirkung nach Endmessung. 35 logische Bits für Filter
und Pulsfenster, Python-Tupel und passive Messlisten zusätzlich.

tests/research_schluss23.py. rows.gz je Block Ort, Fall (Typ, Strom
0..3, L,r,b,Gewicht), Siegel, Folge, Messzeilen, zwei E-Zweige mit
Siegel, Folge, Messzeilen, Zielprodukt und beiden isolierten X-Abrufen.
Zeile Pegel, Pfad, Ort, X, Prognose, Adresse, Z, Erwerb, Spur nach
Messung, lokal, Ortsscores, Bestand, f, Vorentscheidungen gemäß
matrix.json. Spur jüngstes Bit zuerst, (L,Alter,b), passive Vollpaare.
analysis.json details je Geschichte erste Eindeutigkeit von L,r,b
und gesamtem Tripel in Pulsen und Kontakten sowie Restmenge nach
Diagnose in Anfangskoordinaten. Fehlender Zeitpunkt bedeutet offen.
verify.py aus workspace liest nur, prüft complete.json, alle
56 Blockhashes und Auswertung. Keine erneute Ausführung des Starters.

16296 Kontakte, 48888 Integrationen, 48,49 s ab runpy-Aufruf,
45613056 Byte Spitze, Minimum 0,817108, Rest maximal 3,201e-16
aufgerundet. Interne Uhr ab Moduleinstieg. Interpreterstart, Lücken
zwischen Messpunkten und Auslauf nicht lückenlos belegt. Buchung
gemäß SCHLUSS23_ENTSCHEIDUNG, keine weitere Buchung.
Deterministische Auswahl aus drei vorgegebenen Längen bei enger
Erstbitregel, günstiger Suche und einer Zeitform. Keine statistische
Übertragung oder freie Entdeckung. Empfehlung: analytisch prüfen,
ob eine auf XZ erschlossene Gruppierung auf getrennt erworbene
XY-Erfahrung und indirekten YZ-Abruf übertragen werden kann und
wann unabhängige Gruppierungen dieselben Beobachtungen erklären.
