DEC-GRUPPIERUNG-30-EINMAL | fff1debe-3cef-4688-b91f-d2c38cfce1ba
Letzte Runde, regulär beendet, Freigabe verbraucht. Buchung nur
referenziert gemäß ../GRUPPIERUNG30_ENTSCHEIDUNG.txt.

1. Tatsächlich gemessene Entscheidungen
Orte 1 und 3 erreichten jeweils 128/128 feste Detailtreffer ohne Ersatz,
64/64 gegensätzliche Adresspaare und vier richtige Verweisketten.
Alle 16 Testvektoren pro Präfix waren auch unter Negation neu. Beide
Erstzeichen liefen aus getrennten versiegelten Kopien vor den sechs
frischen A/B-Quellen. Kein Testbeleg floss in den Erwerb zurück.

Je Ort in Reihenfolge P+, Q+, P−, Q− waren die Ketten
+01 → +46, +23 → +46, +01 → −46, +23 → −46.
6 ist der intern aus aktuellen Rohwerten berechnete C-Wert h.
Je Rang und Präfix sieben Vollbelege aus 14 Angeboten, insgesamt
je Ort 28 C und 28 T aus 112 Angeboten. Bei 56 T-Erwerbszugriffen
und 128 Endzugriffen je Ort wurde C tatsächlich vor der zweiten
Messung ausgelesen. Nur volle reale Erwerbsprodukte lieferten Evidenz.

2. Gleichheit und Informationsgrenze
Für jeden Ort und jedes Tau wurden P und Q über die vollständigen 504
T-Kontakte paarweise verglichen. Zeitpunkt, Phase, Puls, Richtung, Ort,
Erstzeichen, Prognose, Adresse, Detail und bei T auch h stimmten überein.
Dies schließt Leerstellen und Quellen ein. Bei den Testkopien stimmten
die äußeren Kontaktfolgen bis zur Wahl einschließlich erstem T-Zeichen
überein. Das intern ausgelesene h wechselte dort das Vorzeichen.
Gleichheit ganzer Felder ist weder Voraussetzung noch Befund.

Auf den T-Erwerbsvektoren gilt x0 x1 = x2 x3, im Test das Gegenteil.
Die unabhängige Suche über 40 signierte Tripel erhielt ausschließlich
die aus T-Phasenkontakten rekonstruierten vollen Rohprodukte. Es blieben
jeweils τ·x0 x1 x4 und τ·x2 x3 x4. Auf jedem Test widersprechen sie
einander. Jede auf identische T-Daten beschränkte feste Wahl kann pro
Paar exakt eine Adresse treffen. Zwei unterscheidbare frühere Zustände
sind für fehlerfreie Wahl nötig. Das C-Produkt bei Einzelnegation 0
unterscheidet beide bereits. Ein übertragenes Bit genügt.

3. Passive Auswertung je Ort, keine zusätzlichen Feldtreffer
T-Konsens 128 offen, feste erste Tripelwahl 64 richtig. Einzelspur x0,
Rohpaar 01 und h allein jeweils 64 richtig. Exakte und invertierte
Erinnerung jeweils 128 offen. Einbitwahl mit dem genannten C-Produkt
und gemeinsamer Diagnosevergleich der C-Kippstellen mit T-Grundwert
je 128 richtig. Beide nutzen Vorwissen über die Aufgabenfamilie,
insbesondere den Faktor x4. Der aktive Vergleich suchte über alle
signierten Paare der verfügbaren Quellen.
Bei fixiertem Kind ergab C-Entzug 128 offene und Gegentausch 128 falsche
Adressen. Reguläre Entfernung und Änderung löschten Kind und Evidenz.
Wiederbelegung ohne T-Nachweis ließ 128 offen. Fehlende aktuelle Quelle
sperrte 128 Abrufe, Wiederherstellung lieferte 128 richtige Auslesen.
Die Eingriffe waren Kopien. Die Notwendigkeit früherer Information gilt
für die gepaarten Welten. Die Speicherform ist austauschbar. Ränge,
Quellen, Vergleichsregel, Mindestzahl und Angebotsfolge sind vorgegeben.
Keine autonome Entstehung der Operation oder allgemeine Feldüberlegenheit.

4. Verbrauch und Nachweise
15.480 Kontakte 4+2, 46.440/51.840 Integrationen. Ein serieller Worker
und Rechenthread. Außen 48,090/120 s einschließlich Prozessstart,
intern 47,930/115 s. Prozessspitze 70.799.360 Byte unter 256 MiB.
Minimum 0,6365647555, maximaler Bilanzrest 3,137e−16 unter 1e−12.
Messpunkte je Integration, Zweig und Abschluss lassen Zwischenräume
und Auslauf unsicher. 88 logische Zusatzbits je Ort aus 12 Rohbits,
56 Evidenzbits, drei Füllbits, einem Eigentümerbit und zwei Achtbitverweisen.
Beleggrenze 16 MiB einschließlich 2 MiB Abschlussreserve.

Vor Verbrauch PLAN.txt, matrix.json, preflight.json und Quellhashes
in consumed.json. Typgleicher JSON-Rückweg inklusive 256 letzter
Angebotspaare, vier Zeichenmanipulationen erkannt. measured.json
sicherte vor Auswertung nach 47,590 s Ressourcen und 264 Blockhashes.
rows.gz enthält je Präfix einen Erwerbsblock und 32 Testblöcke.
Messzeilen enden mit Wahl, tatsächlich benutzten Quellen, Verweisen,
Kandidaten und Füllung vor sowie Zustand nach Detailzugriff.
analysis.json enthält stats, audit je Welt und comparisons je Paar
mit Stromhash. complete.json sichert den regulären Abschluss.
verify.py bestätigte separat alle Hashes und reproduzierte die Bilanz
aus den gespeicherten Daten. Isolierter Code in
../../tests/research_gruppierung30.py. Keine Nachziehung oder Übernahme.
