DEC-MECHANISCHERNACHWEIS-24 | 18a6872f-9578-4c5f-b27e-25485572a50a
Einmallauf .venv/Scripts/python.exe -B -m tests.research_turn24, Exit 0.
Siehe ../TURN24_PLAN.txt und ../TURNOVER23.txt Abschnitt 3, Implementierung
mcm_field_organism/research_turn24.py. consumed.txt und complete.json
belegen Skript und Rohdaten. 18000 Integrationen, 17.394 s intern,
17.524 s Prozessaufruf, 42856448 Byte Peak, Messpunkte ohne Garantie
zwischen Kontrollen, kleinste freie Kapazität 0.9998956287967898,
maximaler absoluter Prüfrest 1.295e-16. Kein erneuter Lauf.

C-Treffer gesamt/Fokus, jeweils 6 Folgen à 32, davon 16 Fokus.
Ausfallzweig nur 162 verfügbare Details, davon 78 im Fokus.
              stabil   einmal   zweimal  Wechsel+zurück  Ausfall
Basis         144/96   144/90   142/88       124/76       120/78
Z             144/96   145/91   142/88       132/84       120/78
G             144/96   142/88   142/88       128/80       120/78
L             144/96   144/90   150/96       138/90       120/78
I             144/96   144/90   150/96       144/96       120/78
A je 720/960. Suche je Spalte 48, bei Ausfall 42. Zwei äußere
Ausnahmen garantieren nur die erste Beobachtung, C2 ist Fokus.
Erste bis Fensterende stabile Fokuswahl in eigenen C-Gelegenheiten,
außen jeweils doppelt. Je Tripel schwach/mittel/stark, a=1 und a=3.
              Wechsel             Rückkehr ab neuem Abschnitt
Basis         6 6 2 | 6 6 2       4 4 4 | 8 8 8
Z             6 4 2 | 6 4 2       4 4 4 | 4 4 4
G             6 2 2 | 6 2 2       4 4 4 | 8 8 8
L             2 2 2 | 2 2 2       4 4 4 | 4 4 4
I             2 2 2 | 2 2 2       2 2 2 | 2 2 2

G, a=1, C1, Einheiten 1e-6. Alt 20.55028, neu bei schwach
2.30094, X 2.30094, Alt bleibt vorn. Mittel neu 18.40750, X 2.86249,
Alt fällt auf 17.68779. C2 Reserve neu minus alt +1.17975e-8.
G gewinnt C2 bei Wechsel und verliert C2 nach derselben Einzelausnahme.
Stark neu 73.62999, schon regulär vorn. Spiegel bestätigt alle drei Fälle.
Kein zusätzlicher Gewinn aus dem starken Rangvorsprung. G schützt hier
vor Abbau bei Ausfall, nicht zuverlässig vor beobachteten Einzelabweichungen.
Z bucht in der Ausfallserie 24-mal insgesamt 1.65281e-5 ohne Trefferverlust
um, G nie. Fehlender Kontakt und Ruhe erzeugen keinen Zusatzumsatz.
Bei einmal/zwei/Wechsel Z 7/10/20 und G 12/13/17 Buchungen auf C.
G ohne zugelassenen Gegenerwerb exakt unverändert, Null ohne Erwerb.
Beide Richtungen gemeinsam zusätzlich arithmetisch geprüft, funktional
nur regulärer Erwerb. Keine Aussagen zu statistischem Nutzen.

rows.jsonl enthält phase als Stärkeklasse 0/1/2, p als Aufnahmephase,
scores in Reihenfolge B,D, gains und x mit gerichteten Indexpaaren,
R in Kantenreihenfolge und free nach jedem Detail. Das redundante Feld
q blieb null. conductive.jsonl ergänzt alle 5976 Feldzeilen als
[Rohzeile ab 1, AB, AD, CB, CD] aus regular minus x. Gegenprüfung
aller regulären Werte aus letztem Endbestand mal b² (b⁶ nach Ruhe)
plus gains, einschließlich Verzweigungen, maximal 1.356e-20 Differenz.
Gegenüber dem jeweiligen regulären Schritt bleibt freie Kapazität
unmittelbar erhalten. Spätere Freigabe über R bleibt pfadabhängig.
Fenster teilen Vorläufe, keine unabhängigen Wiederholungen.
