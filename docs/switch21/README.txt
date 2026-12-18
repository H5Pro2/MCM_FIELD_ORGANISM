DEC-MECHANISCHERNACHWEIS-21 | c5b52438-31c4-4425-8864-0a55551eb886
Einmalig abgeschlossen gemäß ../SWITCH21_PLAN.txt. Exit 0 aus workspace
.venv/Scripts/python.exe -B -m tests.research_switch21, OMP_NUM_THREADS,
OPENBLAS_NUM_THREADS und MKL_NUM_THREADS je 1. 15224 Integrationen,
16,4781 s Aufruf, 16,3560 s intern, Windows-Prozessspitze 42643456 Byte.
Messpunkte nach Integrationen ohne externen Wächter. Prüfrest 1,4052e-16,
Minimum frei 0,99989967. Skripthash in consumed.txt, Rohhash in complete.json.
rows.jsonl mit A/B/C/D=0/1/2/3, a=A-Ziel, d in 1/255, q nach Empfang
AB AD CB CD, scores vor Empfang B D, gains Quelle/Ziel. transitions.json
je Zweig, Arm und Bedingung. detect/gain/focus/stable sind erster Treffer,
passende Neubildung, richtiger Fokus und stabiler Fokus gegen das jeweils
aktuelle Ziel als [eigene C, äußere Gelegenheit]. Null = nicht erreicht
oder nicht anwendbar. obs und follow nur für one/two interpretieren.
Bei fair sind Rückkehrfenster auch nach instabilem Wechsel enthalten.

C-Treffer / verpasste vorhandene Fokusdetails je 16 Zweige mit zusammen
232 vorhandenen C-Details, davon 116 im Fokus. Suchtreffer jeweils 58.
Arm       gleich   einmal  zweimal  Wechsel  Rückkehr
both      174/0    164/10  152/22   145/29   148/26
fair      149/25   142/32  132/42   146/28   133/41
last      174/0    162/12  156/18   156/18   156/18
infer     174/0    160/14  156/18   160/14   160/14
cut                                  58/116

Both Wechsel und Rückkehr jeweils 16/16 stabil ab erstem strikten Sieg.
Ohne Ausfälle Entdeckung = Aufbau 1–4 C / 1–6 außen. Stabil Wechsel
2–8 / 2–14, Rückkehr 2–7 / 2–13. Mit Ausfällen beide Entdeckung 1–8 /
1–14, stabil 2–10 / 2–18. Beispiel a=3 Phase 3 mit Ausfällen erster
Aufbau bei 1/1, stabil erst 10/18. Cut integriert bis einschließlich
erster Neubildungsgelegenheit identische schnelle Antworten, verhindert
alle C-Neubildungen und korrigiert 0/16. A bleibt bei both in allen
640 Fokussen der fünf Fenster strikt richtig. Keine Fehlzuordnung.
Fair stabil 12/16 bzw. 14/16. Wechsel Phase 3 beider Orientierungen und
Ausfallregime verfehlt das Kriterium, Rückkehr Phase 3 bei a=1 ebenso.
Fair A-Fehler Wechsel/Rückkehr 4/8, Fehlaufbau beider Quellen 41/25.
Last und infer jeweils 16/16 stabil, bei Ausfällen identische Information.

Einzelausnahme bei both 4/16 tatsächlich beobachtet, danach 2/4
regelrichtige Fokusse gegen 0/4 bei last und infer. a=3 Phase 3,
Hinweis +.05, Detail -1/255. CB 2,717e-5 > CD 4,602e-6 nach Ausnahme,
nächster Fokus B mit 1,202e-6 gegen 2,036e-7. a=1 Phase 1, +.2 und
2/255, CB 3,681e-5 > CD 2,166e-5, wieder B, hier falsch. Bei dauerhaftem
Wechsel kehrt sich der Nutzen dieser identischen Vorbereitung um.
Zwei Abweichungen bei both 8-mal verborgen, 6-mal eine, 2-mal beide
gemessen. Nach mindestens einer Beobachtung 4/8 nächste Fokusse richtig.
Die Spiegelbedingungen unterscheiden sich im Suchzeitpunkt und damit
der Reizgeschichte. Keine isolierte Wirkung einzelner Stärken, keine
statistischen Häufigkeiten. Ruhe ausschließlich vor Rückkehr. CCAA koppelt
Wiederholungen an die jeweilige Eintrittsphase innerhalb eines Zweigs.
