DEC-MECHANISCHERNACHWEIS-11 | cc09ddbb-addc-4ffb-8a74-5baf021af695
Einmalig verbraucht. .venv/Scripts/python.exe -B -m tests.research_rest11
Exit 0. MKL_NUM_THREADS, OPENBLAS_NUM_THREADS und OMP_NUM_THREADS je 1.
Referenz-RK4 256, T=0,5 s. Zwei Orientierungen, je zwölf A,C-Paare
mit Hinweis 0,1 und jeweils 2/255 an abwechselnder Detailposition.
96 Erwerbskontakte, 512 Ruhekontakte, 132 getrennte Hinweisproben.
Keine Fortschreibung der Phasen in Ruhe, keine nachfolgende Detailabfrage.
Je Orientierung identischer erworbener Zustand als Ausgang beider Ruhepfade.
common = gemeinsame Nullzeit, zero = vier gültige Grundnullen, absent =
vollständige Rezeptorentkopplung, in beiden Fällen keine Detailmessung.
rows.jsonl enthält je Ruhepunkt z, Spannweite, q in Reihenfolge A,C,
refraktäre Kanten, freie Ressourcen, beide Zuflüsse (B,D), Adresse,
Abstand, halben Abstand und ULP am größeren Zufluss. A,B,C,D = 0,1,2,3.
removed verschiebt leitende Belegung in refraktär bei unverändertem z
und freier Kapazität. empty ist unbelastet. Je Kontrolle 44 Gleichstände
mit Wahl B, davon 22 passend. Gelernt 44 von 44 richtig ohne Gleichstand.

Ruhedauern   kleinster Abstand   halber Abstand (strikte Grenze, gerundet)
  0          3,120803e-7         1,560401e-7
  4          1,759192e-7         8,795962e-8
 16          2,909539e-8         1,454770e-8
 32          2,639476e-9         1,319738e-9
 64          2,172222e-11        1,086111e-11
128          1,471218e-15        7,356092e-16

Für additive Fehler je Kanal mit Betrag b ist 2b<Abstand hinreichend
und scharf für strikte Ordnung. Bei Gleichheit ist Gleichstand möglich.
Beispiel b=1e-12 sichert alle geprüften Wahlen bis 64, keine bei 128.
Keine Störung eingespeist. ULP ist keine Schranke des Integrationsfehlers.
q(n)=q(0) exp(-0,15n), relative Toleranz 1e-12, keine Neubildung.
Bei Grundnull fällt der Mittelwert gemäß exp(-0,5n), bei Entkopplung
bleibt er durch innere Gegenbuchung erhalten. Bei 128 Grundnullen
max |z| 1,42917e-30, Spannweite null. Entkoppelt max |z| 0,00891107,
Spannweite höchstens 4,45e-16. Kein Nachweis unbegrenzter technischer Dauer.
Bilanzrest max 2,22045e-16, Minimum frei 0,99996552225.
Prozessaufruf 20,206 s, intern 20,110 s, PeakWorkingSetSize 36605952 Byte.
Messpunkte nach jedem Kontakt mit 178 s interner Schwelle und 256 MiB.
Keine lückenlose externe Überwachung. Keine statistische Serie.
