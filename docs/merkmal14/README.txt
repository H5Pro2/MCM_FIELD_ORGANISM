DEC-MERKMALSVERKNUEPFUNG-14-EINMAL | bb22b4e1-1893-4cc4-92f3-893aa186d79e
Regulärer Abschluss. Deterministischer Nachweis innerhalb der kontrollierten
Erwerbsmatrix. Keine statistische Stichprobe. 128 K und 64 S, je zwölf
Abrufe aus fünf Zuständen (Präfix, zwei Änderungen, zwei Bestätigungen).
Sämtliche 11520 Prognosen des verketteten Feldes richtig, alle gewählten
zweiten Detailwerte tatsächlich erhalten. K 7680, S 3840. Je Zustandstyp
2304/2304, je Richtung 1920/1920. Kein YZ-Kontakt in Erwerb oder Korrektur.
Eigene Ortswahl immer am Ziel bei den Prüfungen. Doppelte und alternative
Endabrufe sind getrennte Zweige mit gemeinsamem Hinweis. Keine Rückführung.

Tatsächliche Treffer bei je 3840 direkten, umgekehrten und indirekten
Abfragen. Letzte Spalte Enthaltungen über alle 11520. Treffer durch
Fallback zählen zur Aufnahme und nie als richtige Prognose.
                       direkt  umgekehrt indirekt  Enthaltungen
link                    3840     3840      3840         0
single                  2880     2880      1920         0
separate                3840     3840      1920      3840
last und exp je         3840     3840      3840         0
fresh und fixed je      1920     1920      1920     11520
cutY und cutZ je        2880     2880      1920      7680
aligned                 3840     3840      3840         0
Indirekt je Ort 1920 statt 960 mit separate, also +960 je Spiegelung.
Jede Sperre beseitigt die Prognose für sämtliche Pfade durch die gesperrte
Bindung. Unbetroffene direkte und umgekehrte Antworten je Sperre 3840/3840.
Alle Vorentscheidungen von link invariant bei vertauschtem und abwesendem
zweitem Wert. Angleichung nur bei Auslese nach Ortswahl, fast ist dort
ohnehin kein Eingang. single nutzt Dxy+Dxz, algebraisch der gemeinsame
Leiterunterschied bei identischem Erwerb. Alle Kontrollen erhielten pro
Zweig dieselben vier Grundwerte und höchstens zwei echte Detailwerte.

Korrektur. Von 384 Umkehrzweigen kippten bei k7 genau die 192 mit
betroffenem P (letzte Bestätigung k4), kein Fall mit Q (k5). Bei k8 alle
384, je 192 XY und XZ. k9 jeweils richtige direkte, umgekehrte und
übertragene Erwartung bei Erhalt der anderen Beziehung. Vergleich mit 13
k8 maximale Altmasse .0764099291 < .07647, minimale neue Masse
.1635939592 > .1346. Unveränderte Mindestreserve k9 .0514352352 > .032.
Kleinster absoluter Einzelunterschied aller Prüfungen .0514352352,
kleinstes absolutes Produkt .0038597706. Minimale Ortsabstände bei
k1,3,5,7,9 der Reihe nach 2.029e-7,1.113e-7,6.110e-8,3.353e-8,1.840e-8
(gerundet). Die Schranke 05 bis k7 nicht auf k9 extrapolieren.

Mechanik. Gemeinsame Kapazität über T, Dxy, Dxz, U je Ort. joint aus
02 erhält die gleich belastende Darstellung (T,0,U) für Zulassung und
Ortsumsatz. Vier explizite Leiter und gemeinsames U separat aus dem
freien Vorbestand nachgerechnet. Kein zusätzlicher Ressourcenpool.
Vergleichsverlauf für last/exp und Schattenkonten ausschließlich Diagnose.
Kein persistentes X-Zwischenergebnis oder YZ-Konto. Die Produktregel und
Rezeptorgeometrie sind vorgegeben, die beiden Vorzeichenbeziehungen
erworben. Keine autonome Entdeckung der Regel oder allgemeine Inferenz.
Schon die verketteten letzten Paare genügen. Kein spezifischer Vorteil der
Ressourcenmechanik. Das Verfahren lernte aus direkt benannten Paaren und
wurde im terminalen Abruf geprüft, ohne geschlossene Folge von YZ-Wahlen.

Aufwand. 10176 Integrationen mit 256 RK4-Schritten, 22,242 s intern,
22,366 s einschließlich Start, Peak 47636480 Byte. Ein Worker/Rechenthread.
Minimum frei .43050958, maximaler Rest 2.10e-16. Bestände und Invariante
innerhalb 1e-12 geprüft. Messpunkte lassen Zwischenzeiten und Auslauf offen.
Plan ../MERKMAL14_PLAN.txt, Steuerung ../../tests/research_merkmal14.py,
matrix.json und consumed.json mit Quellenhashes, complete.json mit
Datenhash. Prüfsummen nachgelesen. rows.jsonl.gz enthält prefix, cue,
detail, mass und vor jedem received den commit, branch 0 regulär, 1
vertauscht, 2 abwesend. Zielkennungen und Masken siehe Vorabplan.

Kleinste Anschlussfrage. Eine einzelne tatsächlich beobachtete Abweichung
an einem Teilpfad gegen dauerhaftes Umschalten mit identischem erstem
Gegenkontakt prüfen. Zweite Bestätigung entweder vorhanden oder fehlend.
Bei gleichem Budget vor und nach dieser Gelegenheit indirekte Treffer
und Erhalt des anderen Pfads gegen last und exp getrennt ausweisen.
Fehlt jede Information über die Fortsetzung, kann kein Verfahren beide
Welten sicher unterscheiden. Keine Folgeprüfung gestartet.
