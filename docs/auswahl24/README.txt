DEC-AUSWAHL-24-EINMAL | 63d36906-69ab-4048-8e07-44c0ad37b15e
Verbraucht gemäß ../AUSWAHL24_ENTSCHEIDUNG.txt und ../AUSWAHL23.txt.
Isoliert in tests/research_auswahl24.py. Keine Übernahme oder Nachziehung.

1. Eigenständige fortlaufende Messpfade
Je 756 Kontakte. Gruppe 116, Einzelzellen 112. Je Pfad 16 Suchfunde,
157 beidseits leere Takte und 16 freie Angebote. Auf den ersten sechs
Paaren jeweils neun freie Treffer und drei Erwerbsfehler. Danach
Gruppe vier, Einzelzellen drei freie Treffer. Bis einschließlich 158
96/636 gegen 94/636. Die Teilbilanz ist im Gesamtwert enthalten.

Orte in der Reihenfolge 158,160,186,188. U Umkehr, G gleich.
Welt   Gruppe   Einzel   Verweis bei 157   gemeinsamer Wert   Gesamt
IU      3311     1311           +                 −           29/28
IIU     1133     1113           −                 +           29/28
IG      1133     1113           +                 +           29/28
IIG     3311     1311           −                 −           29/28
Treffer 158 bei cb 4 gegen 2, zweite Chance 4 gegen 4.
Bei d'b 186 und 188 nochmals 4 gegen 2 und 4 gegen 4. Dieser Vergleich
folgt auf die cb-Erfahrung und ist kein unabhängiger Ersttransfer.

2. Herkunft der Entscheidung
Die Spalten entstanden bei tatsächlichen freien Vollfunden. Der erste
bei 14 legte Betrag 2 als Vergleich fest. Unter dieser Bedingung
ergaben die vier direkten Zeilen in I (+,−,+,−), in II (+,−,−,+).
Der direkt belegte Wert adressiert die Gruppe. Unter Betrag 3
schrieben a und b die gemeinsamen Einträge, sortiert nach −,+ in U
(+1,−1), in G (−1,+1). In allen acht Hauptpfaden war vor 158 das
Fenster (4,3), Prüfbit null, direkte cb- und d'b-Zelle offen.
Die Gruppe las bei 157 tatsächlich shared, Einzelzellen default +.
Belege in den jeweiligen JSON-Zeilen unter mem, raw, post und extra.
raw.write benennt Zeile ab null, Spalte ab null und Messzeichen.
Die Listen unter −1 bzw. 1 im Schreibprotokoll nennen die tragenden
Zeilen. Keine Bestätigung aus leeren Zugriffen.

3. Isolierte Kopien von IU
groupcopy1 änderte nach Messung 157 allein den Leseverweis von + auf −.
Das Angebot wechselte von 0→3 auf 0→1. Vor 158 änderte sich q03−q01
von +1,096754e−5 auf −9,032461e−6 und Score 3 minus 1 von
+2,426753e−7 auf −1,998584e−7. Wahl 1 statt 3, 0/2 Treffer.
groupcopy2 reproduzierte nach sofortigem Rücktausch beide Zeilen
exakt, 1/2. groupcopy3 setzte vor 158 den umgeleiteten Leseverweis
bei erhaltenen Kanten. Wahl und Abstand blieben gleich, 1/1.
Der Fokus liest keine Verweise. Nach dem Fund hatte beim folgenden
Schreiben die direkte Zelle Vorrang vor diesem späten Verweis.

Gegenwelt nur mit geändertem cb-Ziel. groupcopy4 verfehlte 158 an 3.
Der gemeinsame Bestand blieb (+1,−1), nur das Prüfbit kippte.
Erst der Vollfund an 1 bei 160 sperrte die positive Vergleichsgruppe.
Bestand (+1,2), Code 2 gesperrt. ab=−1 und cb=+1 blieben getrennt,
die negative Gruppe blieb nutzbar. 1/3 gegen 2/3 bei singlecopy4
mit beiden Wahlen an 1. Keine spätere Sperrwirkung geprüft.
Alle Kopien zusammen 5/11, separat von den Hauptpfaden.

4. Aussagegrenzen
Der erworbene Verweis wirkte über die Kanten auf die erste Wahl.
Die gemeinsame Fortsetzung ist eine Annahme. Der Gegenfall zeigt
ihren Preis. Das geordnete Zweierfenster, erste Vergleichsspalte,
Gleichheitsbildung, zwei Ergebnisrichtungen und Prüfwechsel sind
vorgegeben. 33 gegenüber 29 logischen Bits, keine physische Bilanz
des Python-Objekts. Eine Ankertabelle kann über ca und aa den passenden
b-Wert direkt lesen. Schon das Gleich-/Umkehrbit aus aa und ab reicht
zusammen mit ca für cb. Auch Auswahl unter den drei vorbereiteten
Paarpartitionen genügt bei bekannter Gruppengröße. Keine notwendige
Speicherform oder freie Erfindung der Kategorienregel nachgewiesen.

5. Integrität und Aufwand
matrix.json enthält Plan und Sicht. consumed.json sichert Quellen vor
Verbrauch, measured.json das Messende vor Auswertung. verify.py prüfte
Fenster, Einzelbelege, gemeinsame Zellen und Übergänge aus den eigenen
Messungen. analysis.json enthält Einzelbilanzen. Alle Hashes aus
consumed und complete separat geprüft. README nach Abschluss.
Nur exakte Gleichstände bei 0 je Hauptpfad, keine weiteren Margen
bis 1e−12. Min G >0,02212670, relative Spreizung <0,00000596,
Zulassung eins. Minimum frei >0,64132970, Bilanzrest <3,05e−16.
1523 Kontakte, 4569 Integrationen, 6,248 s einschließlich Prozessstart,
intern 6,132 s, Spitze 46669824 Byte, 4824540 Byte vor README.
Messpunktkontrollen lassen Zwischenräume und Prozessauslauf unsicher.
