DEC-GRUPPIERUNG-15-EINMAL | 6c83fe75-072f-48f2-81a2-a1eeb5f787ea
Einmallauf verbraucht. Buchung nur gemäß GRUPPIERUNG15_ENTSCHEIDUNG.
Die beiden Orte 1 und 3 liefern getrennt dieselben Ergebnisse.

Je Ort drei Präfixe, unmittelbar 240/252 volle Suchpaare. Die zwölf
leeren zweiten Zeichen gehören zu den Doppelangeboten an T. Genau
vier volle T-Updates je Präfix, Endgewichte (4,0,0), (0,4,0), (0,0,4).
Testsuche 1824/1824 voll. Später 192/192 tatsächliche feste Endtreffer,
davon 64/64 gegen den jüngsten Inhalt. Keine Fehlorte, falschen
Festlegungen, Enthaltungen oder Ersatztreffer. 32 Fortsetzungen je
Präfix, je zwei getrennte Endzeichen. Keine unabhängigen Wiederholungen.
Gleiche Leerstellen 4 und 8 vor den beiden älteren A, keine weiteren
nach dem jüngsten A. Versiegelte Kopien, kein Rückfluss.

Vor Endspiegelung 96/96 richtige aktive Ränge je Ort. Bei gleichen
neuen Suchmessungen B gegen C 32/32 andere ältere Einträge, 16/32
andere Produkte und Adressen. In den übrigen 16 gleiche Inhalte.
Bei fester Inhaltsfolge und vertauschten alten Verläufen in den
beiden Verlaufswelten 32/32 Rangwechsel, 16/32 Adresswechsel.
Isolierte Umkehr des gewählten älteren Inhalts 32/32 Adresswechsel,
des anderen 0/32. Bei sonst gleichem Zustand passiv B/C-Gewichte
tauschen und allein den Score neu auslesen oder die zwei alten
Verläufe tauschen und neu zuordnen ergibt jeweils 64/64 Rangwechsel
in den Verlaufswelten und 32/64 Adresswechsel. Die passive Gewichtung
ignoriert dabei die Kompatibilitätssperre. Würde man die ursprüngliche
Sperre mit unveränderter Achse weiter anwenden, blieben die 32
widersprechenden Scores offen. Der aktive Rang ist aus der eindeutigen
kompatiblen Achse und den gemessenen Übereinstimmungen protokolliert.
Er ist keine unabhängige Messung einer internen Feldrepräsentation.

Produktvergleich je Ort vor Spiegelung        richtig falsch offen
Aktiv                                            96     0     0
N, B, C fest, ältester, mittlerer Rang je        64    32     0
Nächster A mit jüngerem bei Gleichstand          64    32     0
Mehrheit                                         72    24     0
Diagnose ohne alte Zuordnung, Einbit je          80    16     0
Letztes T                                        48    48     0
Nullgewichte, exakte Rohfolge je                  0     0    96
Direkte Tripel                                   48     0    48
Diagnose mit Auslese, Übergangstabelle,
direkt plus invertiert, nächste Tripel je        96     0     0
Gewichts- oder Verlaufstausch je                 64    32     0

Passive Zahlen sind keine Felderträge. Rohfolge bleibt konstruktiv
unbekannt (neue Endpegel), Nullkontrolle und Rohkontrolle deshalb
konstant offen. N realisiert die Schranke für jüngsten Inhalt plus
aktuellen Verlauf. Beide älteren Werte sind unabhängig davon.
Die Tabelle erhält je Achse und Zeichen den jüngsten passenden Wert.
Direkte und invertierte Tripel setzen die Inhaltszuordnung bereits
voraus. Der Diagnoseindex und auch die Kompatibilitätsmaske reichen
mit passender Auslese allein. Die additive Gewichtung ist daher
keine nachgewiesene notwendige Rechenform. Erforderlich ist Information
über frühere Relevanz, ältere Inhalte und ihre Zuordnung. Vorgegeben
sind Rollen, Fenster, eindeutige Treffer, Vergleich, stationäre
Gesetze und günstige Suche. Erstzeichen und erfolgreiche T-Hälfte
können Produkte verraten. Keine freie Merkmalsbildung, besondere
Speicherform oder Feldüberlegenheit belegt. Keine Pflichtlücke
aufgetreten. Fehlende T-Zweitwerte ändern die Gewichte nicht.

Je Ort 35 logische Bits im Integer vor Endzugriff. Vier ternäre
Pegel 8, drei Einträge 12, drei Zähler 12, Ausschlussmaske 3.
19.290 Kontakte mit 4+2, 57.870 Integrationen. 18 unter Obergrenze
durch kürzere Anfangsausrichtung an Ort 1. Ein Worker und Rechenthread.
58,610828 s einschließlich Prozessstart, intern letzter Bericht
58,471443 s, Spitze 50.196.480 Byte. Minimum 0,636522 abgerundet,
maximaler Rest unter 3,240e−16. Messpunkte je Integration, Zweig
und bis Abschluss, Zwischenräume und Auslauf unsicher. 1.759.995
Byte Belege vor README, Abschlussreserve gewahrt.

Prüfung ab workspace mit .venv/Scripts/python.exe -B docs/gruppierung15/verify.py
erfolgreich. complete.json sichert die sieben Laufdateien, consumed.json
die Quellen und Vorgaben. 198 SHA-256-Blöcke aus rows.gz gegen
blocks.json und matrix.json geprüft, analysis.json reproduziert.
Erster Block je Präfix enthält Schlüssel, Siegel und Messzeilen,
danach je Zweig Schlüssel, Nummer, Eltern- und Testsiegel, Messzeilen,
Sollprodukt und Endzeilen. Messzeile wie in gruppierung12/README,
letztes Element bei sichtbarem T enthält Vorentscheidung, Tripel,
Gewichte, Score, Rangliste und gewählten Rang (0 ältester, 2 jüngster).
Kein erneuter Feldstart.
