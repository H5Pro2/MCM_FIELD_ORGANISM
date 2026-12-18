DEC-MERKMALSVERKNUEPFUNG-08 | 199214bd-cfd9-4ca8-82bd-bbcabb84d891
Einmalserie abgeschlossen. Primär A erfüllt. In n1..8 bei j1 Feld 40/64
gegen last 16/64, bei j3 28/64 gegen 16/64. A insgesamt 68 gegen 32
(+36 von 128). B bei j1 16 gegen 40, j3 28 gegen 40, insgesamt 44
gegen 80 (-36 von 128). Je Lückenstufe +18 in A und -18 in B. Alle
36 Differenzen je Zweig betreffen dieselbe Ortswahl, verschiedene zweite
Adressen im Fokus und tatsächliche Treffer. Keine Gewichtung von A und B.

Mechanismus
Alle 96 Präfixe endeten mit dem vollständigen Suchtreffer x=s, y=-1.
Für jedes Verfahren teilen sich A und B diesen einen Zustand. Nur acht
verschiedene äußere Präfixe, o variiert erst danach. Keine Statistik.
Zeilen vor und nach jedem zweiten Zugriff in rows.jsonl, Schlüssel
[Lücke,j,s,o,P/A/B]. Alle 4128 Messpaare und SHA-256 nachgeprüft.
Werte für Feld bei W, je beide o. Spalten sD vor Detail, erhaltener Teil,
g, sD danach, nächste Adresse Feld/last für o=-1 (bei +1 beide invertiert).
L j s     vor       alt       g         danach       d
0 1 -   .2271933  .1955471  .0839580   .1115891   -/+
1 1 -   .1498787  .1290018  .1002404   .0287614   -/+
0 1 +   .2271871  .1955417  .0839553   .1115864   -/+
1 1 +   .1498748  .1289984  .1002381   .0287604   -/+
0 3 -   .0731924  .0629973  .1428224  -.0798251   -/-
1 3 -   .0731924  .0629973  .1428224  -.0798251   -/-
0 3 +   .2354476  .2026516  .0860841   .1165675   +/-
1 3 +   .1549776  .1333905  .1030319   .0303586   +/-

In 12/16 Fällen erste Abweichung n1 in beiden Zweigen. Die Lücke
verlängert dort den letzten Abstand von zwei auf sechs Kontaktdauern,
senkt den Altbestand und erhöht die freie Zulassung. Das Vorzeichen
bleibt erhalten. Vier Fälle j3,s=-1 ohne Adressabweichung über alle 16
Folgeschritte. Beide Suchpaare bei W-8 und W-4 summieren sich zu null.
Beide Fokuswerte bleiben null, Gleichstand wählt Ort 1. Somit keine
Fokusbestätigung an Ort 3, auch ohne geplante Lücke. Acht Kontaktdauern
seit dem letzten Paar lassen bei W weniger Altbestand als Neuerwerb.
Die beiden geplanten Anordnungen fallen hier tatsächlich zusammen.
Der W-Kontakt selbst hat von null verschiedene Summe und eröffnet Fokus.

Treffer. P von 176 einmalig, A und B je 256, Spalten n1..4 / 5..8 /
9..16, Fokus/Suche je 128, verpasst trotz x, Gesamt mit P von 432,
Armzeit für P+A+B inklusive Protokoll und Kontrollen in Sekunden.
Arm       P      A                         B                       Zeit
field    98   32/36/80 116/32 44 246    16/28/80 92/32 68 222     1.9120
cut      80   24/24/48 64/32  96 176    24/24/48 64/32 96 176     1.8565
balanced 66   24/24/48 64/32  96 162    24/24/48 64/32 96 162     1.8660
last     98    8/24/80 80/32  80 210    40/40/80 128/32 32 258    1.8416
fourth   86   38/18/64 88/32  72 206    12/8/20   8/32 152 126    1.8278
exp      98   32/36/80 116/32 44 246    16/28/80 92/32 68 222     1.8922

Erste vollständige Folgebeobachtung und erster prognosegeleiteter
Fokustreffer in n (Angabe n×Anzahl). Feld und exp A 1×12,4×2,8×2
und 1×12,5×2,9×2. B 1×4,4×6,8×6 und 1×4,5×6,9×6.
Last A 4×8,8×8 und 5×8,9×8. B beides 1×16. Fourth A 1×14,3×2
und 1×12,3×2,5×2. B 1×2,3×2,4×6,8×6 und 13×2,14 unerreicht.
Cut und balanced je Zweig 1×8,3×8, kein prognosegeleiteter Fokus.
Erster Treffer belegt keine dauerhafte Stabilität. Fourth gewinnt
kurzzeitig in A n1..4 gegenüber dem Feld. Exp wählt in allen 688
Gelegenheiten dieselben Adressen wie das Feld. Ältere Information
hilft gegen last bei Ausnahme, ein Ressourcenvorteil ist nicht belegt.

Aufwand. 2064 Integrationen je Arm, 12384 gesamt, 11,643 s intern,
11,765 s mit Start, Peak 43356160 Byte, Minimum frei .38943279,
Bilanzrest maximal 3,97e-16. Seriell ein Rechenthread. Messpunkte
nach Integrationen und Durchläufen lassen Zwischenzeiten offen.
Plan ../MERKMAL08_PLAN.txt, Steuerung ../../tests/research_merkmal08.py,
Matrix matrix.json, Verbrauch und Quellhashes consumed.json,
Datenhash und Abschluss complete.json. Keine Änderung der Lernregeln.

Anschlussfrage. Bei welchen unregelmäßigen Abständen und fehlenden
zweiten Details bleibt nach beobachteter Ausnahme ein Treffergewinn
gegen last erhalten? A/B getrennt gegen exp prüfen und Ausbleiben der
Ortswahl von fehlender inhaltlicher Bestätigung unterscheiden.
