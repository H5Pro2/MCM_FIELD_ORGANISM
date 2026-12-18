DEC-MECHANISCHERNACHWEIS-13 | 86ae7376-5484-41ea-9f11-4387d4625fca
Einmalig abgeschlossen. Historischer Pfad polar12 unverändert.
Quelle tests/research_polar12.py SHA256
3f13e6985e4a8b0312fcabfaf36ff43580a16d1db6a72d725f2abf46fae90267.
Statisch geprüft: frame plus Tick erfüllt die technische Kennung, normierte
Reize bis 0,2 und 4/255, Ticks 10n..10n+5..10n+10 bei 10 Hz.
RK4 256, Fluss aus Vorbestand. Erwerb nach Hinweis aus halber positiver
Betragsdifferenz der Ringvorgänger mal |d|, alpha und kleinerer freier
Kapazität. Keine Rückangebote an Hinweisen. Neu nur ID/Pfad, Quellenhash,
JSON-Zahlenkonversion und Kontrolle Netto=positiv-negativ an B,D
(keine leitenden Rückkanten). Matrix und Auswahl unverändert.
Ein Aufruf .venv/Scripts/python.exe -B -m tests.research_polar13
MKL_NUM_THREADS=OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=1, Exit 0.
4,10548 s Prozessaufruf. Nach jedem Kontakt Windows PeakWorkingSetSize
und perf_counter, 298 s und 256 MiB intern. Kein externer Wächter.
40529920 Byte Spitze, Minimum frei 0,9998895996311691. Maximaler
Prüfrest 1,20347e-16 bei Toleranz 1e-12, Entscheidungen exakt.
rows.jsonl 1408 Paare = 2816 Kontakte. SHA256 in complete.json.
a bezeichnet das A-Ziel, i den Hinweis, A/B/C/D=0/1/2/3, d in 1/255.
q vor Hinweis in Reihenfolge AB AD CB CD. gains nach Detail mit Kanten-ID.
pos und neg in Reihenfolge B D, neg ist Betrag. choice vor Detailabruf.

96 konstante Trainingsfolgen je 8 Paare. Je Vorzeichenpaar 96/192
Treffer und ebenso viele passende Neubildungen, keine falschen Kanten.
Erster Zyklus enthält noch Gleichstände. Danach je Hinweis eigener Abruf
aus gemeinsamem Endzustand (same). probe ab positivem Referenzzustand
je Spiegelung (+0,1 und +2/255). Detailvorzeichen getrennt ausgewertet.
H D    same Treffer/Gleichstände   probe Treffer/Gleichstände  je 48
+ +         48/0                         48/0
+ -         48/0                         48/0
- +         24/48                         0/0
- -         24/48                         0/0
Alle 192 negativen Abrufe haben passende Vorbindung und negativen
Zielzufluss. same negativ nur B-Wahl. probe negativ positiver Gegenort
mit Vorsprung 4,63452e-9 bis 7,90154e-8. Beispiel A, -0,1, Ziel B:
qAB=1,329639e-5, qCD=1,753517e-5, negB=3,004164e-7, posD=7,901543e-8.
Kontrollen bei +2/255 je 16/32 Treffer durch feste B-Wahl. removed 32
physische Gleichstände, cut 0 physische Gleichstände bei abgetrennter Nutzung.

Vier Wechselverläufe je 48 Paare. Suche 48/96. Fokus positiv 39/48,
davon 34 strikt richtig, 12 Gleichstände. Fokus negativ 14/48, alle
Treffer durch Gleichstand, 28 Gleichstände. Beträge an Phasen gekoppelt:
F1 0,025 S1 0,05 F2 0,1 S2 0,2. Kein isolierter Stärkeeffekt ableitbar.
Drei falsche C>B-Neubildungen bei A>B, h=+0,025, a=1, nullbasierte
Zeilenindizes innerhalb vary1 n=8,32 und vary-1 n=24. Zugang über B-Gleichstand.
Vorher jeweils C mit -0,2. Betragsvorsprung des Vorgängers trotz neuem A.
Lokale Hypothese: Summe der beiden eingehenden Komponentenbeträge je Ort
vor Verrechnung. Keine Umsetzung, kein Nachweis einer Vorzeichenprognose
oder einer Korrektur von Erwerbsfehlern. Keine statistische Verallgemeinerung.
