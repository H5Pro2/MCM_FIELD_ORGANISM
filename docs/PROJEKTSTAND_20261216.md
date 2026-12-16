# MCM-KI · Forschungsstand vom 16. Dezember 2026

Eine frühere Wahrnehmung kann verändern, wie weit ein späterer Reiz im Feld
wirkt. Offen ist, ob diese Veränderung gezielt zusammengehörige Eindrücke
verbindet. Der aktuelle Vergleich soll klären, wie viel sich bereits durch
räumliche Nähe und die Häufigkeit der einzelnen Reize erklären lässt.

## Was die bisherigen Rechnungen zeigen

Die Analysen betrachten eine offene Linie aus fünf Knoten mit passivem
Nachhall. Sie unterscheiden die im Repository implementierte Regel, bei der
räumliche Aktivierungsunterschiede zur Bindungsbildung beitragen, von einem
analytischen Gegenentwurf. In diesem Entwurf erlaubt nur ein positiver
Rezeptoraustausch neue Bindungen. Innere Aktivität kann ihren Abbau verlangsamen.

### Wie sich frühere Wahrnehmungen räumlich auswirken

Nach einem strukturierten ersten Eindruck und einer Ruhephase erhält nur der
mittlere Knoten einen neuen Reiz. Zum Vergleich wird derselbe Verlauf ohne
diesen Reiz betrachtet. Die Differenz isoliert die neue Antwort von der
verbliebenen Aktivität.

Bei kleinen Reizstärken erreicht die neue Antwort die beiden Endknoten stärker
als bei festen Grundraten. Die Antwort in der Mitte fällt schwächer aus.
Der Mittelwert bleibt gleich, die räumliche Varianz sinkt. Das gilt im
untersuchten Beispiel für beide Erwerbsregeln. Wie die veränderten Gefälle
die nächste Bindungsbildung beeinflussen, hängt dagegen von der Regel ab.

### Was zwischen zwei Eindrücken erhalten bleibt

Bei festen Grundraten und zwei Nullkontakten zwischen gleichgerichteten
Reizen nähert sich die Antwort am Kontaktende folgenden Werten an.

| Reizform | Einzelkontakt | Grenzwert bei Wiederholung | Anstieg |
|---|---:|---:|---:|
| Gleichmäßig | 0,393469 | 0,506480 | 28,7 % |
| Erste räumliche Eigenform | 0,361020 | 0,412978 | 14,4 % |

Die Werte sind Amplituden relativ zur Reizstärke bei einer Kontaktdauer von
0,5 und einer Rezeptorrate von 1. Bereits die lineare Überlagerung erklärt
den Anstieg. Bei gleichmäßiger Anregung bleibt die räumliche Varianz null.
Nach Ende der Anregung klingt die schnelle Aktivität bei Nullkontakten ab.
Bindungen können die Übertragung noch länger beeinflussen.

### Wie das Feld mit Widersprüchen umgeht

Bei festem Übertragungsoperator lösen entgegengesetzte Reize aus demselben
Vorzustand betragsgleiche, entgegengesetzte Zusatzantworten aus. Die spätere
Prägung hängt auch von der Restaktivität und den verfügbaren Ressourcen ab.
Im untersuchten Gegenentwurf konnte ein Widerspruch nach zwei Nullkontakten
die bisherige Bindungsrichtung umkehren. Nach erneuter äußerer Darbietung
blieb der größere Altbestand trotz stärkerer Korrektur richtungsbestimmend.

Die untersuchten Fälle belegen keine systematische Abwertung von Widersprüchen
durch innere Erhaltung. Der psychologische Wahrheitseffekt diente als Analogie.

## Aussagegrenzen und nächste Frage

Die fünf Untersuchungen beruhen auf analytischen Herleitungen und skalaren
Gegenrechnungen. Die unabhängige Prüfung der ersten drei bestätigte die
zentralen Vergleiche, erfasste aber nicht alle Terme höherer Ordnung.
Die beiden Untersuchungen zum Neutralzustand wurden separat hergeleitet.
Für diesen Abschnitt gab es keine neue Simulation oder Implementierung.

Die [aktuelle Leitfrage](MCMKI_SELEKTIVE_VERKNUEPFUNG_20261216.txt) betrifft
selektive Verknüpfung. Bei gleich häufigen Einzelreizen und vertauschten
Paarungen müsste die bevorzugte Antwort der erlebten Zuordnung folgen.
Eine weiter reichende Aktivierung allein genügt dafür nicht.

## Grundlagen

- [Vorheriger Projektstand](PROJEKTSTAND_20261129.md)
- [Erwerb und innere Verdichtung](MCMKI_ERWERB_UND_INNERE_VERDICHTUNG_20261216.txt)
- [Wahrheitseffekt und Neutralzustand](MCMKI_WAHRHEITSEFFEKT_UND_NEUTRALZUSTAND_20261216.txt)
- [Feldintegration](../mcm_field_organism/neutral_local_field_substrate.py) und [örtliche Beteiligung](../mcm_field_organism/dynamic_substrate_s1hk_edge_participation_contract.py)
- [Ressourcenbilanz](../mcm_field_organism/dynamic_substrate_dts1_step.py), [Leitfähigkeit](../mcm_field_organism/dynamic_substrate_dts1_backreaction.py) und [gekoppelte Fortschreibung](../mcm_field_organism/dynamic_substrate_dts1_coupled_step.py)
