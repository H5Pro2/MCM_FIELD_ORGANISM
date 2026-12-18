DEC-MERKMALSVERKNUEPFUNG-18-EINMAL | b729567f-9287-487a-bb66-8f15eb0874bf
Einmalig abgeschlossen. PLAN.txt und matrix.json vor Start, consumed.json
mit Quellenhashes inklusive tests/research_merkmal18.py und Verweis auf
MERKMAL18_ENTSCHEIDUNG.txt. Keine Neubuchung. complete.json referenziert
Verbrauch und rows.jsonl.gz. Alle Hashes und 63744 Gelegenheiten geprüft.
check.py prüft ab workspace rein lesend analysis.json. n ist der nullbasierte
Matrixindex. firstCorrect und back sind richtige E-Auslesen nach Detail,
confirm/reconfirm echte passende Messungen. null bedeutet offen.
Rohdaten je Präfix, dann pro Gelegenheit cue, bei k9 control, commit
vor Zugriff, detail mit äußerer Szene nur zum nachträglichen Abgleich.

1 Mechanik
Je Arm alle 128 Präfixe vollständig, kein Ausschluss. 64 verschiedene
s-Paare im Feld, je vier Fortsetzungen. Alle 256 Vergleiche mit gleicher
Paarmultimenge, gleichem F und identischen letzten drei E-Werten samt
Zeiten ergeben gegensätzliche Prognosen. Eigene Ortsreserve mindestens
9,57e−8 bei k5, 5,25e−8 bei k7 und 2,35e−7 bei k9. k9 kleinste |D_E|
.00244484, |D_F| .0711955, Produkt .000174065. T .252090 bis .252094,
U .257396 bis .257397, frei .490494 bis .490500 (gerundet). Unterschiede
zwischen s-Zweigen bis 6,36e−7 in |ΔT|+|ΔU| und 5,87e−8 in maximaler
Aktivierungsdifferenz. Nullaktivierung lässt alle 512 Feldprognosen
unverändert, jede Pfadsperre beseitigt alle. Kein indirekter Erwerb.
Viertletzte E-Relation und invertierte erste E-Relation mit letzter F
reproduzieren je 512/512 Feldentscheidungen. Nur lesende Erklärung auf
derselben Geschichte bei k9. Kein eigener geschlossener Leistungsvergleich
mit diesen beiden Regeln und kein Nachweis spezifischen Ressourcennutzens.

2 Tatsächlich gelesene zweite Werte k9
Je Spiegelung identisches Ergebnis je 64 Zweige. Davon 32 verschiedene
Präfixe je Zelle, da Ausfall erst k12. Keine unabhängigen Wiederholungen.
                       s=t                  s=−t
                       Ausnahme  Umkehr     Ausnahme  Umkehr
Feld                     64         0          0       64
last, gap, exp jeweils    0        64          0       64
Gesamtmehrheit           64         0         64        0
Unverbunden              32        32         32       32
Beide Kriterien erfüllt. Bei s=t je Spiegelung +64 bzw. −64 gegenüber
allen drei primären Kontrollen. Bei s=−t Gleichstand mit diesen, nach
Ausnahme 64 weniger als Mehrheit. Jede Methode insgesamt 256/512.
Die Ersatzwahl ist nun in jeder Zelle ausgeglichen. Die Prognose s*r*m
ist eine Vorhersage aus dem Präfix, kein Zugriff auf die Folgewelt.

3 k9 bis k25, je Arm und Welt 4352 Gelegenheiten
                        Ausnahme              Umkehr bis k16
                        ind dir Fehladresse   ind dir Fehladresse
Feld                   1024 1312  864         736 1024 1440
last, gap, exp je       768 1152 1280         896 1088 1216
Gesamtmehrheit         1280 1472  448         672 1088 1440
Unverbunden             640 1312 1248         640 1024 1536
Je Welt 1280 indirekte und 3072 direkte Gelegenheiten, 2048 Suchen
mit 448 Treffern, 1024 planmäßige Gegenortwahlen, 128 fehlende Details.
Restliche Treffer im Fokus. Präfixe je sechs echte Treffer, davon vier
Suchen. Keine Verrechnung zu allgemeinem Nutzen. Die Mehrheit gewinnt
in der Ausnahmewelt auch über das volle Folgefenster gegenüber dem Feld.

Je Arm 256 schon k8 richtig für k9–16 und an k11 bestätigt, keine neue
Korrektur k11. Erste echte Bestätigung der übrigen 256 bei k12 in 64,
k16 in 128, offen 64 (alle mit Ausfall). Feld, unverbunden, last, gap
und exp korrigieren dabei unmittelbar. Mehrheit bleibt in 256 Fällen
ohne richtige Auslese bis k16, auch echte Kontakte können nur Gleichstand
herstellen. F in allen 3072 Zweigen erhalten. Wiedererwerb von t ab k17
je 512 Zweige, erste richtige Auslese und getrennt erste echte Bestätigung
                         schon k16  k19 k20 k24     echt k19 k20 k24
Feld und unverbunden je       256     0 160  96          256 160  96
last, gap, exp je             192     0 192 128          192 192 128
Mehrheit                      320   128   0  64          448   0  64
Keine offenen Rückkehrfälle k25. Die Tabellen beschreiben ausschließlich
diese deterministische Kreuzung. Keine Anschlussserie oder Übernahme.

191232 Integrationen, 183,801 s bis Berichtsmesspunkt, Peak 47493120
Byte, Minimum frei .46418968, maximaler Prüfrest 3,32e−16. Ein Worker,
ein Rechenthread. Messpunktkontrollen bis Abschluss, verbleibende
Unsicherheit zwischen Prüfungen und beim Prozessauslauf.
