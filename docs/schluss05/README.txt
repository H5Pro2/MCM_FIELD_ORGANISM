DEC-SCHLUSSFOLGERUNGEN-05-EINMAL | 7e67f5b7-55f9-4e51-9b24-753227d39f25
17.12.2026 | Regulär abgeschlossen. Allgemeiner praktischer Mehrertrag
in B nicht nachgewiesen. Keine Übernahme oder Nachziehung empfohlen.

Primär B, 160 unabhängige Folgen, je 20 in acht Schichten. Suchsumme
minus Kontrolle, Prozentpunkte indirekte Treffer je Angebot, je Folge
gepaart, Schichtmittel gleich gewichtet. Kein Verlauf ohne Angebot.
Kontrolle   Differenz    SE      Bonferroni-Welch-Intervall  ungleich
link         +1.1025    .3288       +.3059 bis +1.8991          146
last         -.0020     .2550       -.6200 bis  +.6161          128
major        -.0758     .3381       -.8961 bis  +.7446          106
Zweiseitig je 98.333...%, Familie 5%. Richtungsgewinn gegen link,
Größe relativ zu +1 offen. Gegen last und major Richtung offen, beide
praktisch äquivalent innerhalb ±1. Keine Untergrenze über +1.
Mittelwerte und SE separat aus Trefferzahldifferenzen nachgerechnet.
Die folgenden gepoolten Zahlen gewichten Angebote statt Verläufe.

Welt Arm    indirekt/Angebot direkt gesamt falsch leer sichtbar Rückfall
A link       1093/3485       2087   3180    904   118   2383       -
  last       1551/3485       2087   3638      5    59   2383      79
  major      1551/3485       2087   3638      5    59   2383      79
  search     1514/3485       2087   3601     61   103   2383     250
B link       4808/17148     10465  15273   5547   654  11618       -
  last       4998/17148     10465  15463   5405   271  11618     418
  major      5015/17148     10465  15480   5436   281  11618     535
  search     5001/17148     10465  15466   5251   469  11618    2621
N link       1013/3498       2047   3060   1114    82   2383       -
  last        974/3498       2047   3021   1158    54   2383      86
  major       966/3498       2047   3013   1186    57   2383     108
  search      977/3498       2047   3024   1165    69   2383     577
B in Tabellenreihenfolge Abdeckung 94.37/97.67/97.58/95.96 Prozent,
Fehler unter Prognosen 50.59/47.63/47.95/47.10 Prozent, Verlust mit
halber Enthaltung 50.56/47.69/48.00/47.22 Prozent. In B gegen link
296 weniger Fehler und 185 weniger Enthaltungen. Suchentscheidungen
nutzen die Prognose nicht für die Adresse. Aus Prognoseunterschieden
folgt kein gleich großer Ertrag. A und N nur deskriptiv.

Externe Mengenkontrolle auf link vor Zugriff bei sichtbarem erstem
indirektem Wert. Exakte Gleichgewichtung aller Teilmengen von M aus H
bisherigen vollständigen Erfolgen, gleiche Rückfallregel. Erwartete
Einzelschritttreffer gegen passive Suchsumme A 1430 gegen 1430,
B 4423.75 gegen 4535, N 911.03 gegen 891. B Verlustsummen 5718.18
gegen 5485.50 bei 466.23 gegen 469 Enthaltungen. Das spricht in B
für Informationswert der Herkunft über die reine Anzahl hinaus.
Zeitlage bleibt verschieden. Keine alternative geschlossene Geschichte.
Die aktiven einfachen Erinnerungen nutzen mehr Erfolge und erreichen
praktisch gleichwertigen Ertrag. In A genügt schon ein vollständiges
Paar, die Suche wartet länger. Kein spezifischer Ressourcenvorteil.

Externe Schätzung positiver Parität K/M aus Sucherfolgen, bei M=0
Ersatz .5 (A/B/N 250/1175/234 Fälle). Brier .02623/.31601/.33723
gegen konstant .25. B Klassen n, mittlere Prognose, beobachteter Anteil
1567 .024 .486 | 2044 .288 .464 | 3652 .493 .489 | 2275 .677 .527 |
2080 .948 .565. Extreme Prognosen sind zu sicher. Im Mittel nur
1484/160=9.275 vollständige Sucherfolge pro B-Folge am Ende. Mittlere
Breite der exakten 95%-Intervalle in B vor Zugriff .779, simultan
über M=1..80 .924 (leer [0,1]). Keine kalibrierte Zuverlässigkeit.
Empfehlung für die fachliche Bilanz ist die Trennung von erworbener
Richtung, verbleibender Unsicherheit und echtem Ertrag. Einfacher
Direktabruf bleibt ausreichende Vergleichserklärung für den B-Ertrag.

Belege. PLAN und matrix vor Ziehung, consumed mit Quellen und Buchungs-
referenz über Entscheidungsdatei. rows.gz pro Schlüssel Umwelt, link,
last, major, search. Zeile Ort, erster Wert, Prognose, Adresse, Antwort,
Erwerb, vorherige und spätere Differenzen, Lokalbestand, frei, Fokuswerte,
Vorzähler (letzte, Gesamt-, Suchsumme, M), Entscheidungen. Bei link alle
vier vor Zugriff, nur erste wirksam. blocks und complete sichern Rohdaten.
analyze.py prüft alle 1120 Blöcke. trials je Verlauf, primary mit Schichten,
Welch-Freiheiten und t-Quantilen (numerische Integration mit doppelter
Auflösung gegengeprüft). secondary enthält tables für Phase, Zeit, Ort,
Richtung, calibration je M und Klasse, intervals je (K,M) punktweise
und simultan, matched für Mengenkontrolle. Fehlende Zählwerte null.
Logische Zusatzlast je Ort 0/1/2/2 Byte plus 2 für M diagnostisch.
Protokoll hält alle Zähler parallel, kein isolierter RAM-Vorteil gemessen.

224 Folgen, 896 Arme, 286720 Gelegenheiten, 860160 Integrationen.
843.74 s Hauptprozess bis Messende, Peak 71712768 Byte. Externe
Auswertung weitere 8.37 s, Peak 47128576 Byte. Maximaler Bilanzrest
3.65e-16. Seriell ein Rechenthread. Kontrollen nach Integration, Arm
und zum Abschluss, keine Garantie zwischen Messpunkten oder im Auslauf.
Einmalfreigabe verbraucht. Keine automatische Fortsetzung.
