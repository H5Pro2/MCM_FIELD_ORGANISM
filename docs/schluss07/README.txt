DEC-SCHLUSSFOLGERUNGEN-07 | 2842d6de-fb52-474d-add8-c0e2f283b398
17.12.2026 | Sekundärauswertung. Gemeinsame Intervallregel beenden.

Quelle schluss05/complete.json und sämtliche dort referenzierten Hashes,
1120 Blockprüfsummen, 224 Folgen und 896 Armgeschichten mit 286720
Zugriffen. Keine neue Integration oder Ziehung. analyze.py liest je
Arm ab leerem Gedächtnis. Vor jedem zweiten Zugriff für den gewählten
Ort und alle drei Paare negative Produkte und Umfang vollständiger
Suchprodukte aus früheren ungeraden Phasen. Beide Leserichtungen
zusammen. Erst nach Entscheidung aktualisieren. Kein Fokusprodukt in
Suchintervallen, keine Null als Vorzeichen. YZ-Zähler gegen gespeicherten
Vorzustand geprüft. Verdecktes nur für externe Wertung und Integrität.

SCHLUSS06 mit festen Plusreferenzen. Exakte Binomialinversion je Schwanz
.025/240 über drei Paare und 80 Suchumfänge, leer [0,1]. Für die
Fehlerintervalle [a,b],[c,h] der anderen Paare folgt [max(0,a-h,c-b),
min(1,b+h,2-a-c)]. Schnitt mit direktem Intervall. Leer Widerspruch,
ganz unter .5 Plus, ganz darüber Minus, sonst Enthaltung. Keine neue
Ersatzwahl bei Enthaltung. Nur bei abgesicherter Richtung, sichtbarem
ersten Wert x und Fokus den Slot (2-i)x mal Richtung vergleichen.
Suche unverändert. Ohne x keine adressierbare Inhaltsentscheidung.

Je Arm dieselben Ort-, Sicht- und Suchstände für die gefragte Beziehung
und dieselben Richtungen, pro Zugriff gegengeprüft. Daher je Folge nur
einmal zählen. Fokus und sicherer Fokus jeweils Teilmengen.
Welt Paar Angebot sichtbar  +  -  enthalten Fokus sicherer Fokus
A    XY     3368    2269    0  0    2269    1512    0
A    XZ     3387    2263    0  0    2263    1512    0
A    YZ     3485    2383   37  0    2346    1582   29
B    XY    17153   11566    0  0   11566    7704    0
B    XZ    16899   11343    0  0   11343    7490    0
B    YZ    17148   11618    0  0   11618    7712    0
N    XY     3335    2251    0  0    2251    1500    0
N    XZ     3407    2260    0  0    2260    1479    0
N    YZ     3498    2383    0  0    2383    1591    0

Von 71680 Angeboten 23344 ohne erstes Zeichen, 48299 Enthaltungen
unter 48336 sichtbaren. Null Widersprüche, null abgesicherte Richtungen
aus den anderen beiden Kanten, null Verengungen über 1e-12 an sichtbaren
Stellen. Alle 37 direkt abgesicherten positiven YZ-Fälle liegen in
(A,3,-1,-1,3), darunter acht Suchen. Erste sichere Fokuswahl k202 mit
14 positiven von 14 Suchprodukten. Bei 13 reichen selbst lauter positive
noch nicht, denn 2^-13 > .025/240 > 2^-14. Die 29 von 32082 sichtbaren
Fokusfällen (0.0904 Prozent) sind keine unabhängigen Wiederholungen.

Nur A/YZ gegen link weicht ab. Von 29 sicheren Fokusstellen 12 gleiche,
17 andere Adressen, 13 Gewinne, null Verluste, vier zweite Ausfälle.
Damit höchstens 17 weitere Treffer ohne Kenntnis der Ausfälle, exakt
13 als Obergrenze selbst bei nachträglich optimaler Teilwahl mit
tatsächlicher Belegung (+0.373 Prozentpunkte je A/YZ-Angebot,
+0.127 je A-Gelegenheit). Gegen last und major null Abweichungen,
Gewinne oder Verluste. Gilt sowohl für alle Auslesen auf identischer
link-Vorgeschichte als auch jeweils gegenüber der Originalentscheidung
im eigenen Arm. Überall sonst sämtliche Abweichungs- und Gewinnzahlen
null. Der gemeinsame Schnitt allein liefert maximal null Zusatztreffer
über direkte Absicherung hinaus. Keine Fortschreibung alternativer
Zustände und keine Aussage über deren geschlossenen Ertrag.

results.json enthält access je Originalarm, actual gegenüber eigenem
Arm, same gegenüber vorab protokollierten Auslesen auf link, pair als
Zusatzkontrolle letztes/Mehrheit für jedes Paar auf link (leer zurück
zur Basis). Historisch nutzen last/major für XY/XZ dieselbe Feldregel
wie link. Fehlende Zählwerte null. focus je sicherem Zugriff mit
Schlüssel, Arm, k, Paar, Richtung, negativen und gesamten Sucherfolgen,
alter/neuer Adresse, altem/neuem Treffer. Vier Armkopien nicht addieren.

Offene Frage mit eigenständigem Mechanismus. Kann ein bereits real
gemessener, zwischen Szenen fortbestehender Kontext anzeigen, welche
Teilerfahrungen zusammengehören, wenn dieselben globalen Paarquoten
verschiedene lokale Mehrheiten verdecken? Zuerst analytisch prüfen,
ob ein solcher Hinweis vor der Wahl überhaupt zugänglich ist. In 05
sind frische Zeichen und Fehler unabhängig von der Vergangenheit, der
feste Ort trennt keine wechselnden Kontexte. Ein künftiger Nachweis
müsste gegen direkte kontextgetrennte Paarerinnerung und vertauschte
Hinweise bei gleichem Budget bestehen. Kein verstecktes Kontextlabel,
keine bloße Lockerung der Grenzen. Kein Folgeversuch gestartet.
