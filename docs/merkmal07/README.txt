DEC-MERKMALSVERKNUEPFUNG-07 | 1f898d8c-399d-4cec-afe3-39d352a4c00d
Einmalserie abgeschlossen. Primäres mechanisches Kriterium erfüllt.

Bei stabiler Beziehung erfasste das Feld am linken Ziel 78 statt 48
und am gespiegelten Ziel 70 statt 43 von je 128 zweiten Details gegenüber
beiden Kontrollen. Zusammen 57 zusätzliche Treffer pro 256 Gelegenheiten
(+22,27 Prozentpunkte). Alle 256 Ortsentscheidungen waren jeweils gleich.
Gegen cut führten genau 57 verschiedene zweite Adressen zu 57 Gewinnen.
Gegen balanced gab es 59 Gewinne, 2 Verluste und 10 ergebnisgleiche
Adresswechsel. Alle Unterschiede lagen im Fokus. Die 128 Suchentscheidungen
waren identisch. 116 von 118 Fokusgelegenheiten mit sichtbarem x und
vorhandenem y gelangen. Die zwei übrigen scheiterten ohne Erfahrung.
Die Ortswahl verfehlte im Fokus zehnmal den Zielort.

Mechanik und Nachprüfung
Eine Zeile mit x,p,d legt die Wahl vor dem zweiten Zugriff fest, die
Folgezeile enthält y und Erwerb. Nachprüfung aller 7680 Paare gegen
matrix.json bestätigt ausschließlich die gewählte Position, gleiche
Ereignisse und 32 Gelegenheiten pro Verlauf. Vier Grundwerte und zwei
Detailwerte ergeben 7680 Außenwerte je Verfahren, auch bei Null.
Das Feld lernt den Zusammenhang von x und y. Die räumliche Trennung
der Vorzeichen ist vorgegeben und gespiegelt. Sie ermöglicht erst die
Umsetzung in eine Adresse. Bei einer einzigen ungeteilten Position
wäre daraus kein solcher Auswahlgewinn ableitbar. Synthetische Messung.

Je Fall 8 Verläufe, 256 Gelegenheiten einschließlich Fehlwahl und Ausfall.
Reihenfolge Feld, gesperrt, ausgeglichen, letzte, viertletzte, exponentiell.
Jede Zelle enthält Treffer gesamt / früh k0..7 / Fokus / falsche Prognosen
/ Enthaltungen. Prognosen einschließlich Suche nur bei tatsächlich
sichtbarem x und vorhandenem y. Feste Wahlen gelten als prognoselos.
Spät (192 Gelegenheiten) = gesamt minus früh (64), Suche = gesamt minus
Fokus (je 128). Vorhanden 256 außer loss mit 192.

stable  148/28/116/0/12  91/19/59/0/182  91/19/59/0/182
        148/28/116/0/12 132/19/100/0/60 148/28/116/0/12
except  140/28/108/8/12  91/19/59/0/182  91/19/59/0/182
        140/28/108/8/12 124/19/92/8/60  140/28/108/8/12
switch  128/28/96/32/12  91/19/59/0/182  91/19/59/0/182
        128/28/96/32/12  68/19/36/96/60 116/28/84/50/12
ind     108/28/76/64/12  91/19/59/0/182  91/19/59/0/182
        108/28/76/64/12  63/19/31/107/60 108/28/76/64/12
loss    108/28/84/0/12   67/19/43/0/134  67/19/43/0/134
        108/28/84/0/12   91/19/67/0/61  108/28/84/0/12

Erster vollständiger Treffer in Matrixreihenfolge je Fall einsbasiert
2,1,1,2,4,5,5,4 außer balanced 1,3,3,1,4,7,7,4. Die erste Ausnahme
bei k16 blieb für das Feld achtmal unbeobachtet. Anschließend kein
Folgeschaden gegenüber stable. Null bei verfehlter Position, räumliches
Verfehlen, nur fehlendes y und vollständiger Ausfall bleiben durch
Umweltprotokoll unterscheidbar. Die Mechanik sieht nur gültige Messungen,
bei Doppelnull keine Information über deren Ursache. Keine Bestätigung
durch erwartete Werte oder Null. Ungültige Kontakte waren kein Testfall.

Umkehr ab k16, erste neue Messung für Feld, letzte, vierte und exp
6,2,2,6,8,4,4,8 ausschließlich durch Suche. Bei cut 1,2,2,1,3,1,1,3
und balanced 3,1,1,3,1,3,3,1. Erster richtiger prognosegeleiteter
Fokus Feld und letzte 7,3,3,7,9,5,5,9, exp 7,15,15,7,9,5,5,9.
Vierte in keinem Verlauf erreicht, feste Wahlen ohne Prognose.
Zweite Hälfte 60,48,48,60,16,48 Treffer pro 128. Trotz sichtbarem x
blieben 36,48,48,36,80,48 neue Paare ungelesen. Beim Feld entfielen
20 dieser 36 auf falschen Fokus, 16 auf Suche. Ohne Gegenbeobachtung
altert der alte Unterschied proportional und behält sein Vorzeichen.
Bei dauerhaft ungünstiger Phasenkopplung garantiert Suche keine Korrektur.

Grenzen
Letzte Relation wählte über alle 1280 Gelegenheiten dieselben zweiten
Adressen wie das Feld. Kein eigenständiger Ressourcenvorteil. Bei ind
sind alle vier Paare je Phase gleich häufig. Die Relation bleibt aber
blockweise konstant. 108 statt 91 Treffer können so aus zeitlicher
Regelmäßigkeit entstehen. Im Fokus 40 Fehlprognosen bei 118 Gelegenheiten
mit x und vorhandenem y. Kein Nachweis bei zeitlich unabhängigen Ziehungen.
Auch ausgeglichene Umweltadressen garantieren nach Ortsselektion keine
hälftige Trefferquote. Deterministische Gegenprobe ohne statistische Aussage.

Aufwand und Nachweise
Je Verfahren 3840 Integrationen. Armzeiten in obiger Reihenfolge inklusive
Kontrollen und Protokoll 3,5636 / 3,6219 / 3,5827 / 3,5386 / 3,5604 /
3,5460 s. Gemeinsamer Prozesspeak bei jedem Arm bis 43290624 Byte,
keine isolierte Speicherzuordnung. Gemeinsames Feld einschließlich
vier lokaler Tripel (12 Skalare) auch in den Vergleichsarmen. Zusätzlich
je möglichem Ziel für last eine Relation, fourth bis vier Relationen,
exp ein Skalar. Feld, cut und balanced ohne weiteres Beziehungsgedächtnis.
23040 Integrationen in 21,902 s intern, 22,040 s mit Prozessstart,
ein Worker und Rechenthread. Minimum frei 0,39534752, größter Bilanzrest
3,53e-16. Messpunktkontrollen nach jeder Integration und jedem Arm
lassen Zwischenzeiten und Prozessauslauf offen. Kein Kostenranking.
SHA-256 in consumed.json und complete.json nachgeprüft. Plan unter
../MERKMAL07_PLAN.txt, Steuerung ../../tests/research_merkmal07.py,
matrix.json und rows.jsonl enthalten Umwelt und getrennte Messgeschichten.

Nächste Entscheidung
Bleibt bei gleicher Geometrie und gleichem Budget nach einer tatsächlich
in der Suche beobachteten Einzelabweichung ein Vorteil gegenüber der
letzten Relation, wenn der identische Beginn auch eine dauerhafte Umkehr
einleiten kann? Hier blieb die Einzelabweichung ungelesen.
