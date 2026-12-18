DEC-MERKMALSVERKNUEPFUNG-06 | a37b4985-658b-4458-9eb7-807787ba5049
Regulär abgeschlossen. Einmalfreigabe verbraucht. 144/144 richtig,
davon S 16/16 und K 128/128. Alle 36 Gegenpaare unterscheiden sich
für beide Prüfzeichen wie vorgegeben. Gezielte deterministische Abrufe
aus 72 Geschichten, keine unabhängigen statistischen Stichproben.

Nachprüfung an rows.jsonl gegen ../MERKMAL06_PLAN.txt und matrix.json
Alle 720 Detailzeilen entsprechen den Vorgaben. Die fünf vollständigen
Paare lagen jeweils am selbst gewählten Ziel j zu Tick 10(k+j)+5 bei
k=1,3,4,5,7. Die letzten drei stimmen je Gegenpaar samt Zeit und Ort
überein, die Multimenge aller fünf ebenfalls. S hat schrittweise gleiche
Summen. K zeigt je j,t,v für jeden Kanal identische Häufigkeiten ganzer
Wertfolgen über die Masken zwischen den Sollrichtungen. Alle Abrufe am
Ziel. 432 Festlegungen vor Öffnung des zweiten Slots für +, - und fehlend
stimmen überein. Kein Erwerb im Prüfzweig. Frischstart und gesperrte
Leiter je 144 Enthaltungen. Bei angeglichener schneller Aktivierung
144 richtig. Das prüft nur die Auslese nach Ortswahl, da predict allein
den sichtbaren Wert und die örtliche Bindung erhält.

Gemessene g über je 72 Geschichten neben den Grenzen aus MERKMAL05
k   Minimum       Maximum       analytisch
1   .181268416    .181268416    .1810879–.1812693
3   .149613048    .149614649    .1494339–.1496470
4   .124709352    .124710723    .1245253–.1247747
5   .105824769    .105826985    .1056300–.1059204
7   .099573839    .099576303    .0993647–.0996896
Der ältere Anteil mal s liegt bei .015099116–.015099599 innerhalb
.0150450–.0151392, der jüngere mal t bei .009206374–.009207542
innerhalb .0089097–.0094952. Selbst bei Gegenrichtung überwiegt
der ältere Rest. Minima sD7 .005891610 > .00554, sD8 .005070956
> .00477 und Zielabstand bei k=1,3,5,7 mindestens 1.11333e-7
> 1.87e-8. Konten je Kontakt in L, free, q und R (Detail).

Gegenrechnungen, richtige Abrufe S von 16 und K von 128
Letzte, vorletzte, drittletzte, Dreiermehrheit, Gesamtmehrheit je 8/64.
Viertletzte und natürliche Exponentialgewichtung je 16/128.
Einzelkanäle X und Y jeweils 16/64, Summenregel 8/128.
S allein lässt Amplituden- bzw. Vorzeichenhinweise zu, K allein eine
Summenlösung. Die Kontrollen ergänzen sich. Die älteren Beobachtungen
wirken über die letzten drei hinaus. Schon k3 allein trägt die Sollrichtung.
Auch die exponentielle Summe ohne Kapazitätsgrenze genügt trotz anderer
Gewichtung des Schlussblocks. Weder ein eigenständiger Leistungsvorteil
der Ressourcenbegrenzung noch die Notwendigkeit aller fünf Paare folgt.

Aufwand und Belege
Ein serieller Worker, ein Rechenthread. 792 Hinweise samt passivem
Vergleich und 720 Details ergeben 2304 Integrationen. Intern 2.718 s,
Peak 41476096 Byte, freie Ressource mindestens .47230072, maximaler
Bilanzrest 2.10e-16. Messpunktkontrollen nach jeder Integration lassen
Zeit bis zur nächsten Kontrolle und Prozessauslauf offen. SHA-256 der
Quellen, Matrix und Planung in consumed.json, dessen Hash und Datenhash
in complete.json nachgeprüft. Steuerung ../../tests/research_merkmal06.py.

Nächste Frage ohne Umsetzung
Erhöht die Erwartung nach einem sichtbaren Wert die Zahl tatsächlich
gemessener Details, wenn genau eine verbleibende Messung zwischen zwei
Adressen mit vorzeichenabhängiger Belegung zu verteilen ist? Bei gleichem
4+2-Budget gegen gesperrte Wirkung, ausgeglichene Wahl, k3 und exponentielle
Gewichtung prüfen, einschließlich Beziehungsumkehr und Ausfällen.
Nur externe Treffer zählen und nur gemessene Paare bestätigen.
