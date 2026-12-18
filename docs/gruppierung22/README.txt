DEC-GRUPPIERUNG-22-EINMAL | 0b048c17-cc42-4748-a0dd-bc42f9d1d0b8
Einmallauf verbraucht. Buchung nur gemäß GRUPPIERUNG22_ENTSCHEIDUNG.
Alle acht Geschichten erfüllen die Primärkriterien. EEEE, WWEE,
EEWW und WWWW an Ort 1 und 3, ohne Rücksetzung im Hauptstrom.

Tatsächliche Fokusvergleiche je Geschichte     Folge    voll  Ausfall Fehlgriff
Erwerb zweier Zellen                         variabel   4/6     0       2
S stabil                                      111       3/3     0       0
A Einzelausfall                               011       2/3     1       0
W Umkehr                                      001       1/3     0       2
N erneute Nutzung                             111       3/3     0       0
M unabhängiges Minus                          111       3/3     0       0
R Rückkehr                                    001       1/3     0       2
L isolierter Kontrollzweig                    0001      1/4     2       1

Je Ort 3248/3264 volle Suchpaare, 16 regulär leere Grundlernwerte.
Fokus je Ort 16/24 Erwerb, 52/72 Hauptprüfung, 4/16 Kontrolle.
Zusammen 72/112, zwölf physische Ausfälle und 28 Fehlgriffe bei
vorhandenem Wert. Keine Fehlorte. 44 Buchungen je Ort einschließlich
Kontrollzweig. Das sind vier Erwerbsfälle, sechs Hauptfälle und
eine alternative Fortsetzung je Geschichte. Spätere volle Messungen
im selben geklärten Fall sind keine weiteren Kontextbuchungen.

Beim Öffnen Einzelachse a merken, Maske N,B und Versuch null.
P ist die im jeweiligen Kontext bisher bestätigte Seite, auch
wenn diese b ist. W und L haben dasselbe Elternsiegel. verify.py
vergleicht die beiden ersten vollständigen Messprotokolle und alle
Quellkontakte der dritten Probe sowie vor deren Zweitwert Grundreiz,
Rolle, Ort, erstes Zeichen, Wahl, Adresse, lokale Vorwerte, Fokuswerte
und Vorentscheidung. Identisch in allen acht Paaren. In beiden
Folgen P,P,G. Null erhöht nur die Suchstufe modulo drei, Maske
und Zellen bleiben erhalten. W3 liefert den ersten trennenden
Vollwert und dreht die Plus-Zelle. L3 bleibt leer, L4 trifft P
und bestätigt den alten Wert. Der Hauptpfad setzt an W3 fort.
N1 nutzt die Korrektur sofort. R3 stellt die alte Zuordnung wieder
her. Die Minus-Zelle blieb bei allen Plus-Ereignissen unverändert
und M1 traf sofort. Keine unbegründete Umschaltung. Die Umkehr
der Prüfpräferenz ist von der im jeweiligen Fall bestätigten
Grundachse zu unterscheiden.

Kontrollen je Ort, keine zusätzlichen Feldläufe
Die aus Messwerten nachgeführte Tabelle mit Prüfzustand stimmt
bei 112/112 Fokusentscheidungen mit der aktiven Wahl überein.
Für S1 trifft die lokale Erstwahl 4/4. Das letzte globale Paar
mit Komplementannahme trifft 2/4, jede bloße letzte Minus-Antwort
lässt beide Plus-Werte gleich häufig zu. Gesamtsumme mit E bei
Gleichstand trifft 3/4. Die beiden gemischten Folgen haben dieselbe
Summe und gegensätzliche Plus-Präferenz. Diese Schranken gelten
für die Erfahrungsinformation vor Nutzung der Phasenbindung.

Bei W1 und W2 stimmt P in allen vier Geschichten pro Ort mit
Festhalten und der gesättigten Regel 20 überein. Nach der ersten
Null fällt 20 auf Phasenersatz, der hier weiterhin P trifft.
Bei W3 weichen beide von G ab. Bedingt auf denselben Fokus und
dieselbe Angebotsfolge bekämen beide erneut Null und blieben bei
fortgesetzter Bindung an P blockiert. Danach gibt es keine gemessene
Vergleichsfortsetzung dieser Verfahren. In L würde P bei Probe drei
bereits treffen. Die Gegenprüfung kostet dort einen Kontakt.
Die aktive Wahl hat keinen Zugriff auf die Phasenbindung als
Inhaltsregel. Die gewählten Erstzeichen verraten zusammen mit
Phase und Ort jedoch die bevorzugte Adresse. Eine Regel, die nur
die Phasenadresse nach zwei Nullwerten umkehrt, genügt daher auf
diesen Prüfzeilen ebenfalls. Der dritte Vergleich hat zudem ein
abweichendes C-Zeichen. Die Matrix isoliert keine notwendige
Speicherform. Sie misst weder die 28-Prozent-Schwelle noch die
Wartezeit bei freier Sicht oder unbekannten Ausfallprozessen.

Lokales Wort je Ort 20 Bits für Pegel und A, drei für die Maske,
ein U-Bit, zwei für die alte Achse, zwei für die Versuchsstufe
und fünf für beide fünfwertigen Zellen in Basis fünf. 33 Bits.
Zellen 0 unbekannt, −1/+1 einmal E/W, −2/+2 bestätigt. Nach
Erwerb zählt nur das erste volle trennende Produkt eines Falls.

26.120 Kontakte mit 4+2, 78.360 Integrationen. 79,5114342 s ab
Prozessstart, intern zuletzt 79,378506 s, Spitze 50.155.520 Byte.
Ein Worker und Rechenthread. Minimum 0,636522 abgerundet, Rest
unter 3,542e−16. Messpunkte je Integration, Zweig und Abschluss,
Zwischenräume und Auslauf unsicher. 2.396.334 Byte vor README,
Abschlussreserve gewahrt. Keine Nachziehung.

Ab workspace .venv/Scripts/python.exe -B docs/gruppierung22/verify.py
erfolgreich. complete.json sichert Laufdateien, consumed.json Quellen,
Plan und Matrix. Alle 336 Blöcke geprüft und analysis.json reproduziert.
rows.gz wie 20, Vorentscheidung zusätzlich mit Versuchsstufe.
matrix.json Schlüssel Ort, Plus- und Minusausgang (0 E, 1 W).
D Grundlernen, F Erwerbstrigger, P und Q Erwerbsproben. Weitere
Buchstaben wie oben, Ziffern ab eins für Fokusvergleiche. audit
enthält Schlüssel, Knoten, Vor- und Nachzustand aus Maske, U,
alter Achse, Versuch, Minus- und Plus-Zelle, danach Erstzeichen,
Wahl, Adresse, Zweitwert und Vorentscheidung.
