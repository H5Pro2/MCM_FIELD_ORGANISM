DEC-AUSWAHL-06-EINMAL | dd1cf430-419e-4b70-8409-0d64258efd31
18.12.2026 | Regulär beendet, einmalige Freigabe verbraucht.
Buchung nur referenziert gemäß ../AUSWAHL06_ENTSCHEIDUNG.txt.

1. Tatsächlich gemessener Ertrag
Je Verfahren zwei eigene fortlaufende Geschichten, 18 Kontakte.
Zehn geplante Leerangebote einschließlich zweier leerer Suchkontakte,
sechs volle Suchen und zwei freie Endentscheidungen. Die Außenregel
legte vorab den seltener voll angebotenen Ort fest, P3 und Q1.
Verfahren                     Wahl P/Q   Ende   Zweittreffer
Differenzfokus                   3/1       2/2      8/18
Getrennter Kontrastnachhall      3/3       1/2      7/18
Vollmessnachhall                 3/3       1/2      7/18
Lokale Ermüdungsregel            3/1       2/2      8/18
Beide Nachhalle verfehlten Q. Alle vier wählten auch bei Gleichstand.
Kein Zusatzlerner im Feld. Die Orte im Hauptfeld waren vor der
Endwahl in beiden Geschichten 1,1,1,3,1,1,1,3. Auch die Folgen aus
Ort und absoluter Detailsumme waren identisch, einschließlich U.

2. Vom frühen Kontakt zur tatsächlichen Wahl
U bei 1 in P bzw. 3 in Q ergab (+1,−1)/256 und band 0,181269247
ohne jeden gerichteten Zuwachs. Nach Takt 3 lagen in P an Ort 1
p=0,099482672 und r=0,069522965, in Q an Ort 3 p=0,181269247 und
r=0. Nach sieben weiteren Halbschritten ab dem jeweiligen U waren
vor dem G desselben Ortes nur 0,852660322 frei. Der Kontrast von G
war jeweils 2/256. Die Hinweisstärke betrug bei 5 für beide 0,2,
sonst 0,1. Messwerte vor Detail und neuer gerichteter Bestand
Fall/Takt   frei 0     frei Ziel  Minimum   Δ0−Δ2       Zuwachs ×10⁶
P 5         1          0,852660   Ziel 1    0,05179132   31,26923
Q 5         1          1          beide     0,05179132   36,67255
P 7         0,999985   1          Quelle    0,02589556   18,33593
Q 7         0,999982   0,852660   Ziel 3    0,02589554   15,63455
Die erste Kante alterte mit B⁴=0,548812 bis vor Hinweis 8.
Gerichtete Bestände (01,03) ×10⁶, Scores (1,3) ×10⁷ und Abstand 3−1
P   (17,16092, 18,33593)   (3,79716, 4,05715)   +2,599914e−8
Q   (20,12632, 15,63455)   (4,45331, 3,45942)   −9,938830e−8
Beide Abstände lagen robust über 1e−12 im Betrag. Die Phasenadresse
−1 lieferte tatsächlich in P +1/256 und in Q −1/256 als zweites Zeichen.

3. Isolierte Eingriffe, getrennt vom Hauptertrag
Nach 3 jeweils Takte 4–8 neu integriert. Endort, Abstand, volle Treffer
Tausch            P                           Q
p                 1 −4,94806e−8  2/5          3 +3,81500e−8  2/5
r                 1 −1,09381e−8  2/5          1 −9,93883e−8  3/5
p und r           1 −8,64240e−8  2/5          3 +3,81500e−8  2/5
Bei P änderte schon r allein die Zuwächse auf 33,15801 und 17,70316
in Millionsteln. Bei Q war der r-Tausch wirkungslos, die vollständige
Fortsetzung identisch. Nur p und Gesamttausch wirken dort gleich.
Erst vor 8 p und r gemeinsam bei festen Kanten getauscht ergab die
beiden ursprünglichen Abstände und 2/2 Treffer. Richtungsumkehr an
beiden Quellkanten ergab zweimal exakt null Abstand und Wahl 1,
also 1/2 durch Gleichstandsregel. Keine robuste Wahl nach Umkehr.
Die Kopien erhielten alle übrigen Zustände, lokale Kapazitäten und
Gesamtmittel. Der freie Rest wurde je Ort neu bilanziert. Alle Tausche
waren vor Integration umkehrbar. Keine abweichende Wirkungsfolge.

4. Grenzen und Gegenrechnungen
Vor der Wahl war der Kontrastnachhall in beiden Fällen (0,004288,
0,007813). Der Vollmessnachhall war in P (0,71411,1), in Q
(0,54881,1,30119). Inverse Wahl liefert jeweils nur P falsch statt Q.
Die lokale Alternative gewichtete ohne Feldzugriff mit eigener
Verfügbarkeit und Hinweisstärke. Werte P (0,0007312,0,0007813)
und Q (0,0008575,0,0006661). Gemeinsame Feldrechnung in Binär64,
vier Aktivierungen, vier Kanten mit je drei Beständen, je Ort
Gesamtbindung und Erholung, vier Phasenzähler. Zusatzwerte der
Entscheidung in Binär64 für Feld 0, getrennt 4, voll 2, lokal 6,
also 0/256/128/384 logische Bits ohne Objektaufwand. scores in
Kontrolldateien sind Feldwerte vor Ersetzung, prior ist der eigene
Kontrollzustand vor Fortschreibung.

Nur analytisch ergibt ein ungewichteter Vollzähler P (2,1), Q (1,2)
und mit Wahl des kleineren Werts beide Treffer. Das erste positive
Zeichen bei 1 oder 3 verrät ebenfalls die frühere Belegung. Ein fester
Endtakt allein trennt nicht. Zwei vorgeschaltete Leertakte drehen die
Suchorte, bei mitgespiegelten Zielen und angepasster Endadresse
erwartet man vertauschte Präferenzen. Bei gleich starken Hinweisen
würde B⁴ den jüngeren Ort 3 in beiden Fällen begünstigen.
Der kausale Befund betrifft eine zeitlich getrennte Wechselwirkung.
Kontrastfreie Erfahrung änderte die spätere Kantenbildung über lokale
Bindung und Erholung. Die Umwelt begünstigt Ermüdung. Keine Evidenz
für eine gelernte Auswahlregel oder Überlegenheit gegenüber Zählung.

5. Nachweise
../../tests/research_auswahl06.py, PLAN.txt, matrix.json mit Sicht,
Phasen und Kopierprüfung, JSON-Rücklesen, consumed.json mit Quellhashes.
Je Verfahren und Welt enthält die Datei Hauptzeilen und Kopien.
before, half und after dokumentieren beide Halbschritte. measured.json
vor Auswertung, analysis.json mit g (frei Quelle, frei Ziel, Δ0−Δ2,
Zuwachs), complete.json mit Abschlusswerten. verify.py prüfte separat
Hashes, Zustandsfolgen und lokale Ressourcenbilanzen.
72 Haupt- und 34 Kopienkontakte mit 4+2, 318 Integrationen. Ein Worker
und Rechenthread. Außen 1,186 s von 30 s, intern 1,063 von 25 s.
Spitze 38.219.776 Byte von 256 MiB, Minimum 0,59475434, maximaler
Bilanzrest 4,441e−16 unter 1e−12. Beleggrenze 2 MiB einschließlich
256 KiB Reserve. Messpunkte je Integration und Zweig bis Abschluss,
Zwischenräume und Auslauf unsicher. Keine Nachziehung oder Übernahme.
