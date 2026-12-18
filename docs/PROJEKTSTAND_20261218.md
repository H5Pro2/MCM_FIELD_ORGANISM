# MCM-Forschungsstand vom 18. Dezember 2026

Das synthetische Feld kann frühere Erwartungen anhand eigener Messungen
prüfen. Wie oft es dabei richtiglag, beeinflusst die nächste Ortswahl.
Nach zwei bestätigten Fehlwahlen kann es älteren Erfahrungen weniger
Gewicht geben. Die Regeln dafür sind vorgegeben. Ob eine Serie von
Fehlern eine dauerhafte Änderung anzeigt, bleibt offen.

## Entwicklung seit dem [16. Dezember](PROJEKTSTAND_20261216.md)

| Frage | Befund und Beleg |
|---|---|
| Wo genauer messen? | Die [gelernte Ortswahl](main17/README.txt) verbessert im Versuch die Detailerfassung. [Mehrdeutige Leermessungen](cause27/README.txt) begrenzen den Nutzen. |
| Kann ein Teilhinweis die nächste Messung leiten? | [Merkmalsverknüpfung](MCMKI_MERKMALSVERKNUEPFUNG_BILANZ_20261217.txt) und [Schlussfolgerungen](MCMKI_SCHLUSSFOLGERUNGEN_BILANZ_20261217.txt) zeigen, wie gelernte Beziehungen mit vorgegebenen Regeln kombiniert werden können. |
| Welche Erfahrungen gehören zusammen? | [Gruppierung](MCMKI_ERFAHRUNGSGRUPPIERUNG_BILANZ_20261217.txt) und [Auswahl](MCMKI_ERFAHRUNGSAUSWAHL_BILANZ_20261218.txt) zeigen Übertragung und gezielte Korrektur. Eine einfachere Tabelle erzielte im [Vergleich](auswahl29/README.txt) denselben Ertrag. |

## Verlässlichkeit eigener Erfahrungen · 30 von 30 Runden

* **Prüfdeckung.** Zunächst war eine von einer geprüften Erwartung richtig.
  Nach der zweiten Prüfung blieb ein Treffer von zwei. Wer nur bereits
  bestätigte Fälle betrachtet, kann die eigene Zuverlässigkeit überschätzen.
  [Messung 07](verlaesslichkeit07/README.txt)
* **Erfahrungsdauer.** In der [Modellrechnung 26](VERLAESSLICHKEIT26.txt)
  blieb die anfangs unbekannte Umweltart für jeden Verlauf gleich. Bei
  hälftiger Mischung beider Arten ergaben sich nach 144 Blöcken im Mittel
  681,63 Funde gegenüber 678,35 bei der besten gemeinsamen festen Warnhandlung.
  Der mittlere quadratische Prognosefehler bei Warnungen sank gegenüber
  der besten gemeinsamen festen Quote von 0,24987 auf 0,23522.
  [Versuch 27](verlaesslichkeit27/README.txt) belegt den Einfluss der
  Zähler auf die Wahl. Alle vier Regeln erreichten dort 154 von 412 Funden.
* **Veralten.** Im [Versuch 29](verlaesslichkeit29/README.txt) veränderte
  der Entzug eines gespeicherten Fehlers die spätere Wahl. Bei beiden
  Schlussfolgen zusammen erreichte jede Regel 107 Funde bei 302 Kontakten.
  In den [acht Wechselbedingungen](VERLAESSLICHKEIT30.txt) übertraf die
  Abschwächung rechnerisch den fortlaufenden Zähler. Mindestens eines der
  beiden festen Fenster war jeweils mindestens ebenso gut.

Die neun Einmalversuche umfassten 11.552 berechnete Kontakte und 34.656
Integrationen. In [Runde 10](verlaesslichkeit10/README.txt) entfielen zwei
Zellkontrollen. [Runde 22](verlaesslichkeit22/README.txt) dokumentiert
zwei abweichende Gesamtprognosen. Der Summenfehler in [Runde 29](verlaesslichkeit29/PLAN.txt)
wurde vor der ersten Integration berichtigt.

## Umfang der Veröffentlichung

Die nummerierten Texte enthalten Herleitungen und Versuchsentscheidungen.
Die Versuchsordner enthalten Ergebnisberichte und ausgewählte kompakte
Auswertungen. Die Prüfsummen in den Abschlussdateien beziehen sich auf die
ursprünglichen lokalen Archive einschließlich ausgelassener Rohdaten.
Eine vollständige Archivprüfung erfordert diese Originale.
Die Quellen unter `tests/research_*` und `mcm_field_organism/research_*`
dokumentieren isolierte Forschungsversuche. Die Einmalfreigaben sind
verbraucht. Es wurde keine neue Regel in die Hauptarchitektur übernommen.
