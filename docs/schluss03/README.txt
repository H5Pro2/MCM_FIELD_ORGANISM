DEC-SCHLUSSFOLGERUNGEN-03-EINMAL | ad92d85c-22e2-4756-9f9f-3b0a9b3c4735
17.12.2026 | Regulär abgeschlossen. Fortsetzungskriterium verfehlt.

Gepoolt je acht Verläufe. Reihenfolge Verkettung, letztes Paar,
Erfolgsmehrheit, Adressbilanz, Suchsumme. Enthaltung zählt halb.
Welt Arm   indirekt/Angebot  Gesamt  Fehler+Enthaltung/sichtbar  Verlust
A link       272/828         807     208+25/550                 .40091
  last       373/828         908      10+13/550                 .03000
  major      373/828         908      10+13/550                 .03000
  rate       372/828         907      10+14/550                 .03091
  search     366/828         901      23+20/550                 .06000
B link       233/855         735     278+46/572                 .52622
  last       228/855         730     290+12/572                 .51748
  major      224/855         726     307+12/572                 .54720
  rate       232/855         734     280+22/572                 .50874
  search     240/855         742     278+19/572                 .50262
N link       234/883         731     274+26/576                 .49826
  last       237/883         734     251+17/576                 .45052
  major      221/883         718     289+17/576                 .51649
  rate       237/883         734     255+20/576                 .46007
  search     238/883         735     251+24/576                 .45660

In B erfüllt rate alle drei Verlustvergleiche, aber nur zwei der drei
Treffervergleiche. Gegen link ein indirekter Treffer weniger. Die
Verlustverbesserung gegen link beruht auf weniger Enthaltungen bei
zwei zusätzlichen Fehlern. A erfüllt die Gesamtbedingung (+100).
Ein einziges vollständiges Paar genügt dort bei fester Parität.
Die einfachere Suchsumme liegt in B in beiden Größen vor rate.
Keine allgemeine Rangfolge. Schon N zeigt trotz frischer fairer
Parität erhebliche Abweichungen von .5 in dieser kleinen Matrix.

Auf der festen B-link-Geschichte ergeben die vorab festgelegten Auslesen
233/238/231/240/240 rechnerisch erreichbare Treffer, Verluste
.52622/.51049/.51923/.48077/.50262. Rate weicht an 143 Adressen ab.
Die passiven 240 sind externe Einzelschrittbewertungen. Die echten
232 zeigen die Grenze der Übertragung auf eigene Messgeschichten.
Im eigenen B-rate 43/170 früh, 189/685 spät, direkt insgesamt 502.
86/250 positive und 116/322 negative Prüfungen erfolgreich. Zweite
Treffer ohne ersten Wert zählen im Ertrag, nicht im Prüfgedächtnis.

Brier für P(YZ=+) auf eigener rate-Historie A/B/N normiert
.01136/.34028/.29026, rohe Erfolgsanteile .01091/.38730/.35193,
konstant .5 jeweils .25. Normiert 25/40/50 Ersatzwerte .5 mangels
beider Nenner oder jeglicher Treffer. Auch mit besetzten Nennern
keine Sicherheit. In B oberste Klasse 110 Prognosen im Mittel .994
bei .491 beobachtetem Plusanteil. Trefferchance der gewählten Adresse
separat in B Brier .25124 bei 556 vorerfahrenen Adressentscheidungen,
16 ohne Vorgeschichte. Keine Kalibrierungs- oder Wirksamkeitsbehauptung.

Tabellen.txt enthält alle Teilgruppen, H/N je Parität, frühe/späte
Phase, Suche/Fokus, Orte, Richtungen und Kalibrierung. Verlust ohne
sichtbare indirekte Fälle ist nicht definiert (Tabellenplatzhalter 0).
Passive Spalten sind externe Gegenrechnungen. norm mit Ersatz, supported
ohne Ersatz, raw mit Ersatz, slot nur mit Erfahrung. analysis.json
enthält ungerundete Summen und Nenner. analyze.py liest nur Ergebnisse.
rows.gz je Schlüssel Umwelt und fünf Arme, SHA256 je Block in blocks.json.
Zeilen Ort, erstes Zeichen, Prognose, Adresse, Antwort, Erwerb, Vor-
und Nachbindung, Lokalbestand, frei, Fokuswerte, Vorzähler (letzte,
Summe,N+,H+,N-,H-,Suchsumme), Vorentscheidungen. Nur link hat fünf
Vorentscheidungen, allein die erste bestimmt dort den Zugriff.
Konzeptionelle zusätzliche Nutzlast je Ort 0/1/2/8/2 Byte bei 16-Bit-
Zählern. Python protokolliert alle sieben Größen je Ort zur Prüfung,
keine physische Speicherersparnis der Einzelarme gemessen.

24 Folgen, 120 Arme, 38400 Gelegenheiten, 115200 Integrationen,
116,16 s bis zur letzten Kontrolle, Peak 46657536 Byte, maximaler
Bilanzrest 3,33e-16. Ein Worker und Rechenthread. Zwischen Messpunkten
und im Auslauf verbleibt Unsicherheit. Quellen, Verbrauch und Abschluss
in consumed.json und complete.json. Keine Wiederholung oder Übernahme.
