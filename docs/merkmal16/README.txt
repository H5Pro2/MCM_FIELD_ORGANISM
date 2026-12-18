DEC-MERKMALSVERKNUEPFUNG-16-EINMAL | 1c6c03b0-fdce-4ace-a918-3061080abb34
Einmallauf abgeschlossen. PLAN.txt und matrix.json vor Start, consumed.json
mit Quellenhashes, Steuerung tests/research_merkmal16.py. rows.jsonl.gz
enthält je Präfix und Gelegenheit cue, commit vor Zweitzugriff, detail.
complete.json und sämtliche darin referenzierten Hashes abgeglichen.
analysis.json enthält 640 Zweige und Summen. Schlüssel wie PLAN, danach
w,missing. first/back bezeichnen richtige Auslese, confirm/reconfirm echte
Bestätigung auf betroffener Kante. null bedeutet offen. correct11 ist
Zustand nach k11. hits zählt einschließlich gemeinsamem Präfix.

k8 Gegenpaar in allen 32 Präfixen je Verfahren durch Suche gemessen.
k9 Treffer je 16 Fortsetzungen je Spiegelung (je P=XY und XZ 8, beide
Reihenfolgen genau gleich). P/Q hier betroffene erste/zweite Kante.
                            P Ausnahme  P Umkehr  Q Ausnahme  Q Umkehr
Feld und Abstandsregel          0          16        16          0
Letzte und exponentiell         0          16         0         16
Unverbunden j=1                16           0         0         16
Unverbunden j=3                 0          16        16          0
Je zwei k12-Zweige teilen dieselbe k9-Vorgeschichte. Vollkreuzung hätte
256 statt 128 Fortsetzungen benötigt. Die vorab gewählte Halbfraktion
koppelt die richtige YZ-Adresse innerhalb der Gruppen an den Spiegel
und die Ersatzwahl. Grund ist m*a*b=(2-j)*(-1)^(P+e). Daher keine
isolierte Überlegenheit gegenüber Ersatzwahl aus diesen Zellen ableiten.
Die verketteten Arme wählen anhand eigener gelesener Paare. Q hält nach
k3,7 gegen k8 die ältere Richtung wie in MERKMAL15 §3, P nach k1,4 nicht.
Primärkriterium erfüllt, aber gap reproduziert alle 2528 Orts- und
Adressentscheidungen samt Treffern des Felds. Last und exp weichen
je 224-mal ab. Kein Nachweis eines spezifischen Ressourcenvorteils.

k9–25 je Welt und Arm 1088 Gelegenheiten. Je 320 indirekt, 768 direkt.
                        Ausnahme             Umkehr bis k16
                       ind dir Fehladresse   ind dir Fehladresse
link und gap           256 328 216           184 256 360
last und exp           192 288 320           224 272 304
separate               160 328 312           160 256 384
Je Spalte Welt 512 Suchen mit 112 Treffern, 256 planmäßige Gegenortwahlen,
32 fehlende Details. Alle übrigen Treffer Fokus. Präfix je Zweig fünf
Treffer k1,3,4,7,8, davon zwei Suche. Bis k25 insgesamt je 3584 logische
Gelegenheiten pro Arm. Feld/gap 1664, last/exp 1616, separate 1544.
Keine Gewichtung dieser künstlichen Welten als erwarteter Nutzen.

Korrektur und Lücken. Feld, gap und separate sind bei P-Umkehr und
Q-Ausnahme schon nach k8 richtig, k11 bestätigt alle 64. Last/exp
entsprechend bei beiden Umkehren. Bei keinem Verfahren kippt eine
falsche Auslese an k11, weil die falsche Adresse nur Null liefert.
Je verbleibender 32er Gruppe gelingt die erste korrekte Bestätigung
8-mal k12 und 16-mal k16, 8 bleiben bis k16 offen. Ohne Ausfall 8/8
auf k12/k16 verteilt, mit Ausfall 8 k16 und 8 offen. k15 bestätigt
nur die andere Kante. Diese bleibt in allen 640 Zweigen durchgehend
richtig. Nach Rückkehr ist das Feld in 64 Zweigen bereits richtig,
40 korrigieren k20, 24 k24 (gap/separate gleich). Last/exp 48 bereits,
48 k20, 32 k24. Erste echte Rückbestätigung über alle Arme 288 k19,
216 k20, 136 k24. Keine offenen Fälle k25. Indirekte Kontakte liefern
nur realen Ortskontrast, keine Paarbuchung über ein erschlossenes X.

37920 Integrationen einschließlich passiv, 36,748 s, Peak 44126208 Byte,
Minimum frei .471844, maximaler Prüfrest 3,39e-16. Messpunktkontrollen
decken Zwischenzeiten nicht lückenlos ab. Keine Wiederholung. Nächste
Frage wäre eine von Phase und Spiegel unabhängig gekreuzte Lückenfolge
mit selbstständigem Erwerb und unterschiedlichen früheren Bestandslasten
bei gleichem letzten Abstand. Keine Anschlussserie gestartet.
