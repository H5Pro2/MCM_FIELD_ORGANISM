DEC-MERKMALSVERKNUEPFUNG-09 | 8cd2c717-7c6e-4233-8981-591b7803e501
Technik-Einmal verbraucht, regulär abgeschlossen. Keine Zufallsziehung,
Pilot- oder Hauptserie. Ergebnisse ausschließlich Funktionsbefunde.
Plan ../MERKMAL09_PLAN.txt. Steuerung ../../tests/research_merkmal09.py
mit design, events, trial, evaluate, compare. Direkte Ausführung ist
ausschließlich der gesperrte Einmaltest. Hauptlauf benötigt gesonderte
Entscheidung, eigenen Starter, Grenzen, Manifest und Abschlusskontrolle.
Keine Wiederverwendung des Technikverzeichnisses oder seiner Fälle.

Technikprüfung
12 äußere Folgen, 72 eigene Armverläufe, 1920 Gelegenheiten, 11520
externe Werte. Nachprüfung aller Commit-/Messpaare gegen Umwelt und
Auswahl und aller Fensterzählungen gegen tatsächliche Treffer. SHA-256
aus consumed.json und complete.json abgeglichen. In 5/12 Verläufen
unterschiedliche Adress- bzw. Trefferfolgen Feld gegen last, 12/12 gegen
cut, balanced und fourth. Exp und Feld durchgehend gleich trotz separater
Zustände. Identische Eingänge sind daher kein Beleg gemeinsamer Speicher.
Nullfixture hat alle vier Kombinationen pro Phase, prüft die technische
Zuordnung. Zeitliche Unabhängigkeit ist erst für den geplanten Generator
vorgesehen. Dessen Zufallszweig wurde nur statisch geprüft.

Über alle Arme und Fenster 603 Treffer (363 Fokus, 240 Suche), 588
Ortsfehler, 186 Ausfälle am gewählten richtigen Ort, 543 Fehladressen.
1680 vorhandene Details, 240 Ausfälle insgesamt. 192 Abweichungen,
36 gesehen, 156 ungesehen einschließlich Ausfällen. 96 Wechsel, davon
24 mit direktem Treffer, sechs Abschnitte ohne passende Bestätigung
bis Folgewechsel oder Ende. 329 Fehlprognosen, 600 Enthaltungen mit x
einschließlich prognoseloser Kontrollen. 252 ungelesene Gegenbelege bei
falscher vorhandener Prognose. Von 603 Bestätigungen 72 erste, dann
186/108/80/57/100 nach 2/4/6/8/>8 Kontakten. Die entsprechenden
Gelegenheitszahlen seit letzter Bestätigung sind 591/375/257/169/284.
Abstände hängen von der eigenen Wahl ab. Keine kausale Interpretation.

Die vier Fälle aus 08 gehören zu j3,s=-1, zwei Lücken mal zwei spätere
Reihenfolgen. Der Grund für das Ausbleiben früherer Fokusbestätigungen
liegt vor der Polaritätsauslese. x=-y ergibt |x+y|=0, folglich kein
Zuwachs der gerichteten Kante. Gleichzeitig bleibt sign(xy)=-1 und
positive freie Kapazität erlaubt lokalen Erwerb. Bei unbesetzten
Ortskanten gewinnt Ort 1 den Gleichstand. Deshalb wurde Ort 3 in 08
nur alle acht Kontakte bestätigt. Dort standen .0629973 erhaltener
Altanteil gegen .1428224 Neuerwerb. Im neuen Test alle 282 vollständigen
Nullsummen mit g>0 und |dq|<=1e-12. Im Teil mix,j3,s=-1,Feld acht
solche Fälle unter 20 Treffern und zehn Fokusgleichstände. Keine
Gleichsetzung von Nullsumme, fehlendem y und fehlender Ortswahl.

Statistische Gegenrechnung
Viermal [0,.04] ergibt Mittel .02, SE .01 und t1=101.855891.
Die acht technischen mix-Differenzen Feld minus last in Treffern
[-2,0],[0,-2],[0,0],[0,-5] bei je 24 Wertungen liefern direkt -9/192
und sqrt(4+4+0+25)/192=.0299195971 wie compare. Exp mit SE null bleibt
offen. Reine skalare Kontrolle mit vier Schichten zu je 24 Paaren
(+.01,-.01) ergibt t47=2.863015 und Intervall ±.0020881, praktisch
gleichwertig bei offener Richtung. Keine Leistungsentscheidung aus Tests.

Bedarf für getrennte Freigabe
5760 Integrationen, intern 5.592 s, extern 5.710 s, Peak 42274816 Byte,
Minimum frei .41434791, maximaler Rest 3.32e-16. Messpunkte je Integration
und Arm lassen Zwischenzeiten und Auslauf offen. 1161031 Byte rows.jsonl,
1174585 Byte Testbelege vor Bericht. Hauptplan 768 Haupt- und 32
Nullverläufe, 2880 Armverläufe, 921600 Gelegenheiten über alle Arme,
5529600 äußere Messwerte, genau 2764800 Integrationen. Faktor 480
ergibt etwa 2684 s intern bzw. 2741 s mit linear hochgerechnetem Start
und 557 MB dezimale Rohdaten. Die längeren Folgen amortisieren Start und
Fensterköpfe, variable Zahlenlängen und Datenträgerlast bleiben unsicher.
Seriell pro Verlauf schreiben, nur Quoten für compare behalten. Keine
Skalierung des gesamten Arbeitsspeichers mit der Fallzahl. Peak längerer
Verläufe ungemessen. Empfohlen 4200 s (4190 intern), 256 MiB Peak,
ein Worker und Rechenthread, 768 MiB Belegrahmen vorab prüfen, mit
Mengenkontrolle und Abbruch ohne Ersatz. Keine Buchung oder Freigabe hier.
Vor Gesamtaussage alle Schlüssel, Fenster und Anzahlen gegen design prüfen.
Sekundäre Kontrollen ausschließlich mit denselben n<8 paaren.
Die Planung kann kleine Feld-exp-Unterschiede offenlassen. Bei seltener
Divergenz zusätzlich Zahl und Verteilung tatsächlich verschiedener
Entscheidungen melden. Keine adaptive Verlängerung.
