DEC-MERKMALSVERKNUEPFUNG-23-EINMAL | 70c4f3e2-6dc5-4827-a641-b92a20119f72
Einmalversuch regulär abgeschlossen. Der frühe Gegenkontakt öffnet
bei echter Umkehr den Zugang zum Gegenbeleg. Das Warnsignal trennt
die Ursachen einer Null nicht. Keine allgemeine Übernahmeempfehlung.

1 Prüfvertrag
PLAN.txt, matrix.json und consumed.json vor Integration. Steuerung
tests/research_merkmal23.py. complete.json mit SHA256, Rücklese aller
384 Arme und erneuter Abgleich der Zustandsübergänge. Alle 96 Präfixe
je Verfahren erfolgreich, keine Auslese nach Erfolg. Je 32 Szenen je
Welt und Arm. 128 gleiche Beobachtungstripel über die drei Welten
jeweils innerhalb des Verfahrens bis einschließlich Entscheidung k9.
Hash über alle früheren lokalen Zeilen sowie Ort, erstes Merkmal,
Prognose, Adresse, Vororientierung, Ortswerte, Warnstufe, Prüfentscheidung
und schnelle Aktivierung bei k9. Kein zweiter k9-Wert darin.
k5 und k7 prognostizierter Slot gültig null bei echter Änderung wegen
verborgener Gegenadresse, sonst wegen Ausfall. In beiden Fällen gleiche
lokale Information. link ohne Prüfung. warn und last je 96 Prüfungen
bei k9, timed genau 96 bei k13. Jeweils eine pro Szene. Reguläre Suche
unverändert, kein Zusatzkontakt. warn und last stimmen in allen 2880
Gelegenheiten in Ort, Werten, Prognose, Adresse und Erwerbsmenge überein.

2 Reale zweite Treffer
Je Welt 32 Szenen. D und I ab k9 bis einschließlich k27, Nenner
480 direkt inklusive Gegenortsuche und 128 indirekt. Gesamt einschließlich
Präfix 960 Gelegenheiten. Bis k8 genau 96 direkte Treffer je Zeile.
Vor Suche nur betroffene direkte echte Bestätigungen der fortgeltenden
Relation und indirekte Treffer, k5 bis vor erster erfolgreicher E-Suche.
Diese liegt in jeder Zeile 16-mal bei k16 und 16-mal bei k20.
Welt         Verfahren    vor Suche E/I    D    I    Gesamt
Wechsel      link               0/0      176   80     352
             warn oder last    80/48     256  128     480
             timed             48/16     224   96     416
Stabil       link              80/48     256  128     480
             warn oder last    48/48     224  128     448
             timed             48/48     224  128     448
Ausnahme     link              48/48     224  128     448
             warn oder last     0/0      208   80     384
             timed             16/48     192  128     416

Vollständiger Zeitverlauf je Zeile, Zahl der Treffer je 32 Szenen.
k                 9 11 12 13 15 16 17 19 20 21 23 24 25 27
Wechsel link      0  0 16  0 32 16 16 16 16 32 32 16 32 32
Wechsel warn/last 32 32 16 32 32 16 32 32 16 32 32 16 32 32
Wechsel timed     0  0 16 32 32 16 32 32 16 32 32 16 32 32
Stabil link      32 32 16 32 32 16 32 32 16 32 32 16 32 32
Stabil warn/last  0 32 16 32 32 16 32 32 16 32 32 16 32 32
Stabil timed     32 32 16  0 32 16 32 32 16 32 32 16 32 32
Ausnahme link     0 32 16 32 32 16 32 32 16 32 32 16 32 32
Ausnahme warn/last 32 0 16 0 32 16 16 16 16 32 32 16 32 32
Ausnahme timed    0 32 16  0 32 16 32 32 16 32 32 16 32 32
Alle ausgelassenen k ab 9 sind Gegensuchen ohne Treffer. Vorher
nur k1,3,4 je 32. Die Ausnahme selbst zählt als echter Treffer bei k9,
aber nicht als Bestätigung der fortgeltenden alten Relation.

3 Bewertung
Dauerwechsel ab k5. Erste richtige Nachorientierung warn/last k9,
timed k13, link k16 oder k20. Der zusätzliche indirekte Ertrag vor
Suche beträgt 48 gegenüber link und 32 gegenüber timed. Die 80 frühen
Bestätigungen umfassen 32 erste und 48 spätere, keine 80 Wechsel.
Stabil kosten beide Prüfzeitpunkte 32 direkte Treffer ohne Umschaltung.
Die Einzelabweichung führt bei warn und last 32-mal zu falscher Bindung.
Gegenüber link +32 am Prüfkontakt, danach −48 direkt und −48 indirekt,
netto −64. Gegenüber timed netto −32. Falsche Nachorientierung ab k9
inklusive bis vor k16 oder k20, je 16-mal sieben bzw. elf Gelegenheiten.
Nur die echte Suchbestätigung stellt sie wieder her. Link und timed
bleiben bei der Ausnahme richtig. Keine offenen Fälle am Ende. Der andere
Pfad blieb in allen 384 Armen von k4 bis k27 richtig.

Der Nutzen ist mit früherer Exploration und einfacher letzter Erinnerung
vollständig vereinbar. In allen Szenen tritt das Signal zu derselben
Zeit ein. Eine fest bei k9 geplante identische Wahl wäre auf diesen
Geschichten ununterscheidbar. Der Abstand zu timed belegt einen Vorteil
des Zeitpunkts im Wechselzweig, keinen eigenständigen Informationswert
der Warnung. Keine Gewichtung der drei Welten und keine Statistik.
Eine spätere Entscheidung müsste variable, vom Kalender unabhängige
Nullfolgen mit gleichem Prüfaufwand und Kosten am stabilen Pfad prüfen.
Kein Anschluss gestartet.

4 Daten
rows.gz je [Szenenindex,Arm,Zeilen], Zeilen wie 20 ergänzt um Warnstufe
vorher, Prüfbit, Stufe danach und schnelle Aktivierung. analysis.json
je Index, Arm, Präfixhash, Kennzahlen. wrong zählt Nachzustände ab k9,
oriented ab k5, confirm erste echte passende Messung nach k9, restored
erste Wiederherstellung nach falschem Zustand, null auch wenn nie falsch.
34560 Integrationen in 35,14 s, Peak 46493696 Byte, freie Ressource
mindestens .45602, maximaler Prüfrest 3,03e−16. Messpunktkontrollen
bieten keine lückenlose Garantie zwischen Prüfungen und beim Auslauf.
