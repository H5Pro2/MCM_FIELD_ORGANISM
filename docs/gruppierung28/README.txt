DEC-GRUPPIERUNG-28-EINMAL | 3fffdb2e-f298-4665-9a58-f4d1457fd8bd
Technischer Abbruch nach vollständiger Messung. Freigabe verbraucht.
Buchung nur gemäß ../GRUPPIERUNG28_ENTSCHEIDUNG.txt.

1. Belegstatus
Der Prozess endete mit Code 1 nach allen 46.440 Integrationen. Die
abschließende Planprüfung verglich in reference.py Zeile 38 ein
JSON-Array als Liste mit einem Tupel. Vor dem Lauf lagen Tupel vor.
failed.json, Originalprüfer, Quellbestände und Messungen blieben erhalten.
Kein complete.json und keine reguläre Abschlussmessung. postcheck.py
wandelt allein das letzte Angebotspaar jeder Testfolge wieder in ein
Tupel um und führt die bestehenden Prüfungen rein lesend auf den
Messdaten aus. postcheck.json enthält die gesonderte Auswertung.
Alle Quellhashes aus consumed.json, Vorabpläne, 264 Blockprüfsummen,
Kopiebezüge, Messwerte, Restmengen und Zugriffsprüfungen bestanden.
Nachträgliche Dateihashes ersetzen kein ursprüngliches Abschlusssiegel.

2. Befund je Ort 1 und 3 gleich
Vier richtige Ketten, 128/128 feste reale Treffer, darunter 88/88
auch unter Negation ungesehene Fälle. Je 28 volle C und T aus je 56
Gelegenheiten. Jeder T-Zugriff las vor der zweiten Messung die Basis
aus den sechs frischen A/B-Produkten aus, 56-mal im Erwerb und 128-mal
im Test. Nur die 28 vollen T aktualisierten die zweite Evidenz.
Je Welt C, T (6 bezeichnet C), Freigaben als laufende Angebotsnummern
0   +01   +26   14 28
1   −02   −16   11 28
2   +13   −06   14 27
3   −23   +16   12 26
Welt 0 und 1 liefern beide +x0 x1 x2 mit verschiedenen tatsächlichen
Zwischenverweisen. Kein aktuelles C wurde vor T angeboten.

3. Passive Eingriffe, keine zusätzlichen Feldtreffer
Bei fixiertem Kind ergab Basisentzug 128 offene Prognosen, Umkehr
128 falsche und Austausch 64 falsche Adressen. Regulärer Entzug und
Änderung löschten Kind und Evidenz. Auch nach Wiederbelegung blieben
128 offen. Fehlende Quelle sperrte jeweils nur den Abruf, Wiederherstellung
ergab 128 richtige. Dies waren Zustandskopien ohne realen Umweltwechsel.
Die aus T allein ermittelte Direktform blieb bei allen Verweiseingriffen
128-mal richtig. Sie erhält den vollständigen ursprünglichen Rohvektor.
Die Diagnosetabelle traf 128, x0, x0 x1 und h jeweils 64. Exakte Erinnerung
deckte keinen Fall ab, Inversion 40 richtige und 88 offene.
Die Nutzung ist durch die instrumentierte Auslese und ihre Eingriffe
belegt. Die Leistung ist algebraisch direkt erreichbar. Rollen, Ränge,
Paarvergleich, sieben Vollbelege, Sichtplan und Sperrpfad sind vorgegeben.
Keine autonome Rangbildung oder Überlegenheit des Feldes abgeleitet.

4. Aufwand und Leseschlüssel
15.480 Kontakte mit 4+2, 46.440/51.840 Integrationen, 47,06/120 s
einschließlich Prozessstart. Seriell ein Worker und Rechenthread.
88 Bits je Ort aus 12 Rohbits, 56 Evidenzbits, drei Füllbits, einem
Eigentümerbit und zwei Achtbitverweisen. Bis zum letzten Messblock
kein Grenzfehler bei 115 s intern, 256 MiB und 1e−12 Bilanzgrenze.
Exakte Prozessspitze, Minimum und maximaler Rest fehlen durch Abbruch.
Zwischenräume und Auslauf unsicher. 16 MiB inklusive 2 MiB Reserve.
Kein Neustart, keine Nachziehung oder Übernahme.

matrix.json enthält Plan und Sollpositionen. rows.gz enthält je Präfix
einen Erwerbsblock und 32 Testblöcke. Letztes Messzeilenelement ist
die vor Detailzugriff gebildete Wahl samt Adresse, Quellenvektor,
Basis, Zielverweis, Füllstand und Kandidaten, danach der Folgezustand.
Testblöcke enthalten zusätzlich die Kopien mit Wort und Auslese.
postcheck.json unter audit nennt Ort, Welt, Ereignisse (Kontakt ab null,
Richtung, Sicht, Füllung vorher/nachher, Restzahl, beide Verweise),
Direktform und Diagnose. Originalcode in ../../tests/research_gruppierung28.py.
