DEC-AUSWAHL-11-EINMAL | 2d9d5a96-10ee-4f4e-88d1-01ba4495bb91
Einmal verbraucht. Buchung nur gemäß ../AUSWAHL11_ENTSCHEIDUNG.txt.
Soll in PLAN.txt, Konstruktion in ../AUSWAHL10.txt. Isolierter Code
tests/research_auswahl11.py. Keine Änderung der gemeinsamen Module.

1. Tatsächlich erreichte zweite Detailwerte
Pro Welt und Verfahren 39 fortlaufende Kontakte. Je 17 erfolgreiche
Suchen, zwei leere Suchen und vier freie Leerangebote. Die übrigen
16 freien Angebote ergeben folgende Treffer nach Vierergruppen.
Verfahren    A          B          frei   Gesamt   verfehlte Angebote
Feld 09      2 2 0 3    0 1 3 1    12/32   46/78    9+11
Ermüdung     2 2 2 2    2 2 2 2    16/32   50/78    8+8
Zusatz       3 4 3 3    4 4 3 3    27/32   61/78    3+2
A und B im Zusatzarm 30 und 31. Gegen Feld +15, gegen Ermüdung +11.
Alle Arme hatten eigene Folgezustände mit Gamma 1/2. Kein Abzug der
Lernkosten. Zusatzarm in A/B auf allen freien Kontakten einschließlich
Leerstellen mit Fokus 0/2 und 0/2, Ersatzwahl 2/3 und 2/2,
Vorhersage 9/12 und 10/13, Gegenprüfung 2/3 und 2/3.

2. Takte ab null in trace_A.json und trace_B.json
Bei 4 bestätigt der erste volle freie Fund S=+1. Bei 6 verfehlt
die Ersatzwahl 3 in A. D bleibt offen bis zum Fund bei 10 (+1).
In B bestätigt schon 6 den Wert −1. Die leeren Suchen 13 und 15
verschieben keine Spur. Freie Leere bei 14 und 16 schaltet nur das
S-Prüfbit ein und wieder aus. Die Zeichen aus 11 und 17 bleiben
bei 18 verfügbar, Abstand sieben statt drei für das ältere Zeichen.
Beide sehen (+,−), S=+1, beide Prüfbits null. Auf demselben
Feldzustand ergibt die skalare Wahl 2+D·(−1) für D=+1 Ort 1,
für D=−1 Ort 3. Tatsächlich treffen A1 und B3. Nur D invertiert
ergibt A3 und B1, beide leer. Sofortiger Rücktausch reproduziert
beide vollständigen Originalzeilen. Vorzustand des Feldes, Zustand
nach Hinweis, Phase, Delta und Feldscores je Kopie gleich. Vier
Einzelkontakte mit zwei Treffern außerhalb der Hauptbilanz.

Bei 26 verfehlen A1 und B3 nach der Umkehr. D bleibt +1 bzw. −1.
Bei 28 trifft S, das D-Prüfbit bleibt gesetzt. Bei 30 wird gegen
die aktuelle Prognose A3/B1 geprüft. A1/B3 treffen und bestätigen
D=−1/+1. Nach Rückkehr verfehlen bei 34 A3/B1, bei 36 trifft S.
Erst die vollen Gegenfunde A3/B1 bei 38 bestätigen wieder +1/−1.
Damit ist die Rückkehr gespeichert. Eine spätere Nutzung nach 38
wurde nicht mehr gemessen. Keine Änderung einer Stimme durch Leere.

3. Welche Abkürzung bleibt?
Ein einfaches Wechseln des zuletzt verfehlten Ortes scheitert.
A wählt bei 26, 28 und 30 jeweils 1. Selbst beim nächsten Konflikt
30 behält sie den verfehlten Ort, weil das jüngere Zeichen wechselt.
In B entsprechend 3 bei 26 und 30. Auch eine globale Umkehr aller
Prognosen bei 26 würde S bei 28 fälschlich umkehren.

Dagegen ist je bekannter Vergleichsart die effektive Stimme
E = Stimme · (−1)^Prüfbit. Jeder leere Zugriff dreht E. Jeder volle
Fund bewahrt E, da der gewählte Ort gerade 2+E·n war. Damit ist
ab Erstbestätigung ein sofortiges Umschalten der jeweiligen Regel
bei Fehlschlag für die Handlungen exakt gleichwertig, auch bei den
zwei Leerstellen. Der Unterschied zwischen Verdacht und Bestätigung
ist im protokollierten Zustand belegt. Ein eigener Ertragsvorteil
dieser Trennung ist nicht belegt. Eine Tabelle für Gleichheit und
Konflikt reicht. Bei bekannter positiver Polarität genügt nach Erwerb
für die Konfliktwahl ein Bit nah/fern, zusätzlich zu den Messspuren.
Die offene Ersatzwahl und der Erwerbszeitpunkt sind separat nötig.
Feste weltunabhängige Pläne erreichen höchstens 24/32, da je acht
Konfliktpaare gegensätzliche Ziele haben. Immer nah oder immer fern
erreicht diese Grenze. Für die eigenen Feldpfade galt sie nicht.

4. Aussage und Belegformat
Bei zwei Spuren ersetzt die Zusatzregel den freien Feldentscheid.
Alle 32 ergiebigen freien Angebote fallen in diesen Bereich. Der
Ertragsgewinn belegt den Zusatzentscheider. Die Feldkopplung läuft
weiter, ihr eigener Beitrag zum Erwerb einer Verzögerung ist hier
nicht nachgewiesen. Die Lücke prüft Ereignisspeicherung. Eindeutige
Zielorte, feste Phasen und wiederholte Zeichenfolgen begrenzen die
Übertragbarkeit. Neun logische Bits (3 Spur, 4 Stimmen, 2 Prüfung)
sind eine Kodierungsgrenze. Python speichert Tupel. Für diesen
Speicher wurde keine physische Feldkapazität abgezogen.

matrix.json enthält Plan und Vorprüfung. Pfaddateien enthalten
Hauptliste und Kopien. mem/post sind Spur, S, D, Prüfbit S, Prüfbit D.
before/half/after zeigen freie und gebundene Mittel. scores enthält
immer Feldwerte. gap ist bei freier Wahl die Differenz 3 minus 1
im Feld oder in freier Kapazität, bei Zusatzwahl die signierte
Entscheidung nach Prüfung bzw. null bei offenem Ersatz. vote ist
die Stimme vor Prüfung mal jüngeres Zeichen. Exakte Gleichstände
auf 20 freien Kontakten je Welt im Feld 3/3, Ermüdung 1/1,
Zusatz 5/4 einschließlich offener Stimmen. Keine weiteren freien
Abstände bis 1e−12. Suchorte sind phasenfest.

5. Integrität und Aufwand
Exklusive Marke consumed.json vor Integration, measured.json vor
Auswertung. verify.py prüft Pfadkontinuität, Sicht und Übergänge.
19/19 Quell- und 12/12 Abschluss-Hashes nachgelesen und bestätigt.
README separat nach Abschluss. 705633 Byte vor Bericht. 234+4
Kontakte, 714 Integrationen, 4+2, seriell. 1,473 s intern, 1,590 s
einschließlich Prozessstart. Beobachtete Spitze 42127360 Byte.
Kleinster freier Anteil 0,45218987, größter Prüfrest 3,057e−16.
Kontrollen nach Integrationen und Zweigen bis Abschluss. Zwischenräume
und Auslauf bleiben unsicher. Keine Wiederholung oder Übernahme.
