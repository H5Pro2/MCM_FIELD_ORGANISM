DEC-AUSWAHL-13-EINMAL | 465e4f1a-78a9-4e8e-b1e3-3148e6de640b
Einmal verbraucht. Buchung und Grenzen gemäß ../AUSWAHL13_ENTSCHEIDUNG.txt.
Soll in PLAN.txt und ../AUSWAHL12.txt. Isoliert in tests/research_auswahl13.py.
Primärkriterium erfüllt. Keine Änderung gemeinsamer Module.

1. Tatsächlich erreichte Zweitwerte bei 0–49
p und m bezeichnen die beiden Eingangspolaritäten. Vier eigene Pfade
je Arm. Pro Pfad zwei anfängliche Leerangebote, zwölf Suchtreffer,
zwölf verfehlte Suchangebote und 24 freie Angebote.
Pfad   09/50  neu/50  freie Fehler neu        Orte 16 32 48
Ap       28     33    18 20 34                    1  3  1
Am       20     31    2 4 18 34 36                3  1  3
Bp       20     31    2 4 18 34 36                3  1  3
Bm       28     33    18 20 34                    1  3  1
09 erreicht 48/96 frei und 96/200 gesamt. Neu 80/96 und 128/200.
Also 32 zusätzliche Wahrnehmungen einschließlich Lernfehlern.
Alle zwölf Primärwahlen mit realem Fund. Abstände Score 3 minus 1
in 1e−9 bei 16,32,48 gemäß analysis.json
Ap  −251,882  +260,665  −257,689
Am  +128,714  −128,858  +130,308
Bp  +257,428  −257,715  +260,617
Bm  −125,941  +130,332  −128,844
Minimales Absolutmaß 1,2594e−7. Relative Gradientenspreizung im
neuen Arm einschließlich Fortsetzung unter 3e−6, Zulassung dort
immer eins. 09 hat nur exakte Gleichstände, 200 im Hauptteil, 48
in der Fortsetzung, freie Wahl stets 1. Neu 18 exakte im Hauptteil,
davon 10 frei einschließlich Start. Null im Anschluss, vier in
Kopien (Kantenumkehr). Keine weiteren Abstände bis 1e−12.

2. Vom Vollbeleg zur Kante
Erster Fund in jedem Abschnitt. F bedeutet freie Wahl, S reguläre
Suche. Zahlen in Klammern sind neuer Nahkoeffizient in Sechzehnteln,
Zielrichtung des unmittelbar folgenden Angebots und Betrag in 1e−6.
Der Fernkoeffizient ist im Hauptteil jeweils entgegengesetzt.
Ap   2F(+12 | 3 | 7,5)  21S(−8 | 3 | 5)  35S(+8 | 1 | 5)
Am   5S(+12 | 3 | 7,5)  19S(−8 | 1 | 5)  37S(+8 | 3 | 5)
Bp   5S(−12 | 3 | 7,5)  19S(+8 | 1 | 5)  37S(−8 | 3 | 5)
Bm   2F(−12 | 3 | 7,5)  21S(+8 | 3 | 5)  35S(−8 | 1 | 5)
Bei 47 sind die Nahwerte +16,+16,−16,−16. Auch ohne neuen Fund
können gemessene Basiswerte ein Angebot auslösen. Bei 47 Zuwachs
10e−6 nach 1 für Ap/Bm und nach 3 für Am/Bp. Vor 48 betragen die
Bestände 0→1 und 0→3 in 1e−6 bei Ap/Bm 22,079 und 16,256, bei
Am/Bp 16,123 und 22,012. Erst die Konkurrenz dieser Bestände mit
der aktuellen Differenzantwort wählt bei 48 den ergiebigen Ort.
Der Entscheidungsweg ruft unverändert research_change.focus auf.
Keine Koeffizienten im Score, kein Ersetzen der Wahl. Die alten
Angebote verschwinden wegen der gegensinnigen Detailzeichen.
Damit ist die neue Funktion hier besonders gut isoliert.

3. Unabhängige Kopien, außerhalb der Hauptbilanz
37 nach Aktualisierung vor Eintrag. Bei Ap/Bm geht das Angebot
8,75e−6 von 1 nach 3, bei Am/Bp 5e−6 von 3 nach 1. 37 bleibt
in allen Fällen dieselbe Suchwahl. 38 kippt viermal von Treffer
zu Fehler. Inklusive 37 somit 2/8 statt 6/8 beim sofortigen
Rücktausch, der beide Originalzeilen jeweils exakt reproduziert.
Vor 48 nur Koeffizienten getauscht ergibt identische Wahl und
Abstände, 4/4. Beide Quellkanten umgekehrt bei gleichen Lasten
und neuem Delta ergibt überall exakt null und Ort 1, 2/4.
Damit sind Entstehung und spätere Auslese getrennt belegt.

Leere bei 46 an beiden Orten. Kein Gewichtswechsel, Basiszeichen
weitergeschoben. 47 regulärer Fund bei Ap/Bm, reguläre Suchlücke
bei Am/Bp. 48 vier richtige freie Wahlen, insgesamt 6/12.
Die Beharrung schützt hier vor einer unnötigen Umkehr.

4. Ununterbrochene Fortsetzung 50–61
Gleichheit der beiden alten Zeichen bei 52,54,57,59,60. Konflikt
sonst, einschließlich 50 über die Grenze. Tatsächliche Treffer
jeweils Gleichheit von fünf und Konflikt von sieben
         09       neu
Ap       3 6      5 6
Am       2 1      3 3
Bp       3 1      3 2
Bm       2 6      0 7
Gesamt 09 10/20 und 14/28, neu 11/20 und 18/28. Separat 24/48
gegen 29/48. Bp verfehlt bei 58 den Zielort, Bm bleibt bei
Gleichheit ohne Beleg.

Vor 52 Summen null, Differenzen +32 bei A bzw. −32 bei B in
Sechzehnteln. Für 52 kein Zusatz aus 51. Altbestand trifft bei A
und verfehlt bei B. Ap/Am danach Summe 24, Differenz 8. Bei 54
treffen beide, danach 26/6 und 30/2 (Summe/Differenz). Bp erhält
erst bei 57 über Suche 24/−8, bei 59 über Suche 30/−2. Das Angebot
9,375e−6 nach 3 aus 59 wird bei 60 zusammen mit dem Altbestand
wirksam, freier Treffer und 32/0. Dort geht die Konfliktdifferenz
verloren. Bm bleibt durchgehend bei 0/−32. Das zeigt selektive
Beleglücken und Interferenz. Kein allgemeiner Transfervorteil.

5. Einfachere Erklärungen, ausschließlich skalare Gegenrechnung
Eigene hypothetische Handlungen und Sicht aus matrix.json, keine
Übernahme von Feldfunden. Reguläre Suchorte unverändert. Bis zum
ersten Konfliktfund offen und frei 1. Danach ein Vorzeichen z aus
(gewählter Ort−2) mal jüngeres Zeichen beim letzten vollen Konflikt.
Freie Wahl 2+z mal jüngeres Zeichen (also 2+(z·n)). Im alternierenden
Teil entspricht das einem Bit für die Seite auf gerader Phase.
Hauptwerte Ap Am Bp Bm 33 31 31 33, ebenfalls 128/200. Bei unverändert
fortgesetzter Regel 12 6 5 7, also 30/48. Mit bekannter positiver
Polarität bei Gleichheit direkt 2+n stattdessen 12 6 8 10, also
36/48. Ein Bit nach Erwerb setzt Spur und Gültigkeit voraus.
Bei sofortiger Inversion von bekanntem z nach jedem leeren freien
Konflikt, sonst wie erste Regel, 34 32 32 34, also 132/200 und
30/48 im Anschluss. Auf der isolierten Lücke dreht diese Variante
bei 46. 47 korrigiert nur Ap/Bm, 48 bleiben zwei Fehler. Diese
Vergleiche sind keine zusätzlichen Feldläufe. 11 hatte andere Daten.
Erworben sind Vorzeichen und Stärke der zeitlichen Beteiligungen,
daraus gerichtete Zuwächse auf vorhandenen Kanten. Zwei Verzögerungen,
Schwelle, Einzelfundannahme, Update und Konkurrenz sind vorgegeben.
15 logische Zusatzbits (3 Spur und zweimal 6) sind keine physische
Speicherabrechnung. Keine freie Verzögerung oder neue Topologie.

6. Nachweis
0_ und 1_ enthalten jeweils 62 Haupt- und Fortsetzungszeilen plus
separate Zweige. mem/post sind Spuren und Gewichte in Sechzehnteln,
raw vor Eingriff, extra für 1 und 3, offers je Kante aktueller und
früherer Anteil in beiden Richtungen, zuletzt Zulassung. gain nach
Abbaukorrektur. before/half/after enthalten Lasten und freie Mittel.
consumed vor erster Integration, measured vor Auswertung. 20/20
Quell- und 14/14 Abschluss-Hashes nachgelesen und bestätigt.
1535859 Byte vor diesem separaten Bericht. 400+24+96+12 Kontakte,
1596 Integrationen bei 4+2, seriell. Intern 2,436 s, mit Start
2,544 s, beobachtete Spitze 41209856 Byte. Kleinster freier Anteil
0,44567136, größter Prüfrest 3,259e−16. Messpunktkontrollen je
Integration und Zweig bis Abschluss. Zwischenräume und Auslauf
bleiben unsicher. Keine Wiederholung, Anpassung oder Übernahme.
