DEC-SCHLUSSFOLGERUNGEN-09-EINMAL | 6a7b5532-309a-43a0-844b-3a4b4619b7b6
17.12.2026 | Regulär abgeschlossen. Primäres Kriterium erfüllt.

Reale zweite Treffer. Beide Orte 1 und 3 liefern jeweils dieselbe
Tabelle. An jeder Prüfgelegenheit Zielort erreicht. Kein Ausschluss.
Arm                         erster   weitere   Irrhinweis  Wechsel
                              /64      /192       /64       /64
link Feldprodukt               32        96        32        32
fresh leere Inhaltslese        32        96        32        32
last letzte Teilpaare          32        96        32        32
trace Teilpaare je Spur        64       192         0        64
lag vorige Spur                32        96        32        32
direct YZ je Spur              32        96        32        32

Je Spiegelung +32 beim ersten Angebot gegen jede Hauptkontrolle,
über alle vier regulären Abrufe +128 je Spiegelung. Je Leserichtung
32/32 erste Spurtreffer. Die Wahl der zweiten Adresse erklärt die
Trennung vollständig. Kein Ortsvorteil. Je Arm alle acht Präfixe mit
acht vollständig erworbenen Teilpaaren je Präfix. Frischstart der
Inhaltslese lässt Ortsfeld und Phase bestehen. fresh und direct
enthalten sich bei allen Prüfungen und erhalten Treffer über den
Ersatzslot. YZ wurde beim Erwerb nie angeboten und jedes Prüfmuster
kommt im normalen Zweig nur einmal vor. Kein Nachweis gegen bereits
trainierte direkte YZ-Erinnerung. Sonstige Arme ohne Enthaltungen.

Falscher Hinweis und echter Wechsel sind bis einschließlich der Wahl
beobachtungsidentisch. Bei invertierter erster Auslenkung dreht trace
die Erwartung in beiden Fällen. Nur der Wechsel dreht auch das Ziel.
Über beide Orte daher 128/128 gegen 0/128. Das ist die Grenze bei
gleicher zugänglicher Geschichte, keine erkannte Unzuverlässigkeit.

Informationsweg. Im privaten measured_loop wird derselbe gemappte
Grundwert 0 beim Empfang abgegriffen. Der Detektor erhält nur diesen
Wert. Zwei aufeinanderfolgende Abweichungen von .1 setzen das
Vorzeichenpaar, neutrale Werte halten es. Die Entscheidung verwendet
Spur, erhaltene Konten, Phase, Ort, Rezeptorpaar und ersten Wert.
Kein Zugriff auf Block, Rotation, Sollrelation oder Störmodus. Nur
der eigene vorab gewählte Slot wird gelesen. Volle reale Paare
aktualisieren die externen Konten. Keine erschlossene X-Buchung.
Ausleseregel, Spurerkennung und Speicher sind vorgegebene zusätzliche
Forschungsstruktur. Kein autonomes Entdecken und kein besonderer
Erfolg der unveränderten Feldmechanik.

Passiv auf link, pro Ort beim ersten Test 64/64 auch mit vier Zellen
(XY nach erstem Pegel und XZ nach zweitem) oder zwei gelernten
Koeffizienten (Teilprodukt mal jeweiliges Pegelzeichen, danach
Rückrechnung). Beide reproduzieren auch die Störungen und späteren
Ergebnisse der Spurregel. Bloßes Pegelprodukt, feste Slots und
Phasenwahl jeweils 32/64. Keine eigenen alternativen Folgeverläufe.
Stärkste Gegenerklärung ist diese vorgegebene Faktorisierung.
Spur zwei Zeichen plus Gültigkeit und angefangene Folge, lag zusätzlich
vorige Spur. Ternäre Zellen je Ort last 2, trace/lag 8, direct 4.
Zur Gegenprüfung führt der Forschungsprozess sämtliche Konten parallel
in jeder eigenständigen Kopie. Kein gemessener Speichervorteil je Arm.

Vorschlag zunächst analytisch prüfen, ob eine nicht faktorisierbare
Zuordnung bei variablen Pausen und identischen Einzelpegelhäufigkeiten
die vollständige Spur gegenüber den Abkürzungen erforderlich macht.
Feste Reihenfolge, garantierte Erwerbsabdeckung und synthetischer
Pegelcode begrenzen den Befund. Keine Generalisierung oder Übernahme.

Belege PLAN, matrix, consumed vor Integration. rows.gz enthält je Arm
und (j,a,b) ein Präfix mit Eingabe- und Zustandsdigest, dann je 16
Schlüssel normal/false/change mit Präfixverweis, Umwelt und Messzeilen.
Je Zeile Grundwert, Paar, Ort, erstes Zeichen, Prognose, Slot, zweites
Zeichen, Erwerb, Spurzustand, lokale Differenzen, Fokuswerte, Bestand,
frei und Vorentscheidungen in Tabellenfolge plus split/coef/product.
Vor jedem Zweig Deserialisierung des vollständigen eigenen Zustands,
Gleichheit und getrennte Objekte geprüft, Präfix nach Zweig unverändert.
Keine gemeinsame Fortsetzung zwischen Armen. 48 Präfixe, 2304 Zweige,
2352 Blöcke zurückgelesen, Hashes in blocks und complete. analyze.py
prüft zusätzlich die erste Wahl über alle Arme auf gleiche zugängliche
Voraussetzungen. analysis.json nach Ort, Modus, Richtung und Rotation.
Gemeinsame Präfixe sind keine unabhängigen Wiederholungen.

43008 Gelegenheiten, 129024 Integrationen, 131.29 s bis Schlussmessung,
Peak 45740032 Byte, maximaler Bilanzrest 3.13e-16. Ein Worker und Thread.
Messpunkte nach Integration, Zweig und Abschluss, verbleibende Unsicherheit
zwischen Punkten und beim Prozessauslauf. Freigabe verbraucht.
