DEC-AUSWAHL-09-EINMAL | 6fe6e059-0c8e-4d91-9d6f-144651f0fc19
Einmal verbraucht. Freigabe und Buchung siehe ../AUSWAHL09_ENTSCHEIDUNG.txt.
Sollwerte siehe PLAN.txt. Alle fachlichen Prognosen zum Kern und zu den
sechs Endorten erfüllt. Keine Übernahme. Nur tests/research_auswahl09.py
ergänzt den positiven lokalen Vorüberschuss mit Faktor 1/2 bei vollem Paar.
Original joint im Kontrollarm. Dessen getrennte Angebotsprotokollierung
mit Nullzusatz prüft denselben Endzustand. Keine weitere Integration.

Tatsächliche zweite Detailtreffer, einschließlich Gleichstandswahl
Reihenfolge P0 P2 Q0 Q2, Ziele 3 1 1 3. Je Hauptarm acht Suchtreffer
und 24 Leerangebote vor den vier Enden. Jeweils eigene Folgezustände.
Pfad                   Bestand              mit Voraktivierung
Haupt                  3131 10/36           3133 11/36
früh vor 2 und 6       3131 10/28           3331  9/28
sofort zurück          3131 10/28           3133 11/28
spät vor 8             3131  2/4            3133  3/4
Kopien zählen nur tatsächlich durchlaufene Kontakte ab 2 bzw. 8.
Rücktausch reproduzierte alle gespeicherten Folgezeilen exakt.
Im Bestand bei P2 und Q2 in allen vier Pfaden exakter Endgleichstand,
P2 trifft durch Wahl 1. Keine nur näherungsweisen Endgleichstände
bis 1e-12. Hauptabstände Score 3 minus Score 1 in Einheiten 1e-9
Bestand +210,036 / 0 / +210,036 / 0
Zusatz  +241,820 / −9,597 / +200,439 / +31,942
Q0 bleibt falsch. Die jüngere Bindung 0→3 dominiert weiterhin.

Wirkungsweg in 1_07P2.json und 1_07Q2.json
Bei P2 vor 2 ist a0−a2 gleich −0,00549043. Trotz aktuellem Hinweis 0
entsteht 2→1 mit 1,94384e−6 bei voller Zulassung. Vor 6 ist die
Differenz positiv. Bei Q2 dagegen entsteht erst bei 6 aus −0,00550401
die Kante 2→3 mit 1,94865e−6. Beide beeinflussen die freie Wahl bei 8.
Früher Tausch nur der beiden Aktivierungen kehrt die Endabstände auf
+31,785 und −9,597 in 1e−9 um. Beide Details fehlen dann. Später Tausch
erhält beide Treffer. Kleine Abstandsänderungen auch im Kontrollarm
belegen keine robuste Wahländerung. Der Eingriff wirkt auf den gesamten
weiteren Feldpfad. Die Kontrolle trennt ihn von bloßer Endaktivierung.

Verträglichkeit, nur neuer Arm gegen archivierte Originale
Fall   Ort alt=neu   Abstand alt → neu in 1e−9      Treffer alt=neu
04 P0      1           −49,684 → −30,310                6/11
04 P2      3          +182,304 → +177,037               6/11
04 Q0      3          +164,956 → +159,119               6/11
04 Q2      1           −54,909 → −37,379                6/11
06 P       3           +25,999 → +53,595                4/9
06 Q       1           −99,388 → −82,994                4/9
04 bleibt bei 24/44, 06 bei 8/18. Fünf kleinere absolute Abstände.
Bei 04 P0 fördert Takt 7 auch die für 0 falsche Kante 0→3 mit
1,59543e−6. Keine Garantie für andere Stärken oder Verzögerungen.

Die Zeitregel der Umwelt ist gesetzt. Eine Vorquelle plus gespeicherte
Fundzuordnung oder eine Tabelle erreicht rechnerisch 12/36. Erste Quelle
und bekannte Bijektion oder letzter Fund mit Vorquelle und Ausschluss
reichen hier ebenfalls. Ein signierter Nachhall kann die Quellendifferenz
im symmetrischen Grenzfall nachbilden. Nachgewiesen ist der Nutzen des
vorgegebenen Kopplungsterms in diesen Fällen. Weder Verzögerung noch
Kantenarten wurden gelernt. Keine allgemeine Überlegenheit.

Belege und Grenzen
matrix.json enthält Plan und Sichtprüfung. Dateien 0_ und 1_ enthalten
Hauptfolge und Kopien. offers gibt je Kante aktuell vorwärts/rückwärts,
Zusatz vorwärts/rückwärts und am Listenende die Zulassungsfaktoren an.
diff ist die Voraktivierungsdifferenz, rest die Abweichung von 08.
analysis.json enthält Kontakte, Treffer, Endort, Abstand, zweiten Wert
in Einheiten 1/256. measured.json vor Auswertung. Nachgelesen und
geprüft wurden 28/28 Hashes aus consumed und 20/20 aus complete.
README nach Abschluss separat. 699933 Byte vor diesem Bericht.
254 Kontakte mit 4+2, 762 Integrationen. Seriell, intern 1,698 s,
mit Prozessstart 1,827 s, beobachtete Spitze 41668608 Byte.
Kleinster freier Anteil 0,57533219, größter Prüfrest 3,70e−16.
Kontrollen nach Integrationen und Zweigen bis Abschluss. Zwischenräume
und Prozessauslauf sind nicht lückenlos überwacht.
