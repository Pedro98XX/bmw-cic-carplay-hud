# Wie das HUD im E60 angesprochen wird

*[English](PROTOCOL.md)*

Alle Werte stammen aus **einem** E60 LCI mit CIC HIGH, HmiMain `B1107-501-1121A`. In anderen Autos können Adresse und
Nummern abweichen. Das Plugin liest sie deshalb zur Laufzeit aus und benutzt keine festen Werte.

## Gerät

| | Wert |
|---|---|
| FBlock | `0x82` (HUDTerminal), Instanz 0 |
| Geräteadresse im MOST-Ring | `0x0102` |
| Renderer in der BMW-Navigation | Art 1 (F11-Kombi: Art 2) |
| Zeichenfläche für den Pfeil | 126 × 126 Punkte |

## Felder

| Nummer | Inhalt |
|---|---|
| 1 | Rahmen |
| 2 | Straße |
| 3 | Entfernung mit Einheit in einem Text |
| 4, 5 | Pfeil, zwei Flächen im Wechsel |
| 6 | Balken (ab v1.3 benutzt) |

Anders als im F11 gibt es kein eigenes Feld für die Einheit und keinen zweiten Rahmen. Die Felder sind auch ohne aktive
BMW-Route sichtbar.

## Nachricht

12 Byte Kopf, dann die Daten. Zahlen sind big-endian.

```
Länge(2) | 02 | Subtyp | Gerät(2) | 82 | Instanz | Funktion(2) | 06 | Flags | Feld(2) | Daten
```

Subtyp und Flags stehen auf 1. Bei anderem Subtyp ersetzt das Gateway der BMW-Navigation die Feldnummer durch eine eigene.

| Funktion | Daten | Wirkung |
|---|---|---|
| `204` | `00` oder `01` | Feld aus / an |
| `20E` | neues Feld (2) | statt des alten zeigen |
| `210` | `00`, Text UTF-16BE, `0000` | Text setzen |
| `21B` | Farbe | Farbe der nächsten Vielecke |
| `227` | Wert (4), `02` | Balken, Wert 0 bis 255 |
| `21D` | Nummer (2), `03`, n, n × (x, y) | gefülltes konvexes Vieleck |
| `220` | – | Feld leeren |

## Straßenfeld

- Umgebrochen wird nur an Leerzeichen.
- Ein Wort, das breiter als die Zeile ist, wird am Rand abgeschnitten. Platz ist für etwa 13 Großbuchstaben.
- Deshalb verteilt das Plugin den Namen selbst auf zwei Zeilen. Die Buchstabenbreiten sind geschätzt.

## Warum aus HmiMain heraus?

Versuche mit einem eigenen Programm, das direkt an den Kanal der BMW-Navigation schreibt, haben die Headunit neu gestartet:

1. Trennt sich ein Programm vom Kanal, schließt die Navigation den ganzen Kanal.
2. Auch ohne Trennen startete das CIC direkt nach der ersten Anzeige neu. Wahrscheinliche, aber nicht bewiesene Ursache:
   HmiMain bekommt die Antwort des HUD und kennt die Funktion nicht.

Das Plugin sendet deshalb wie im F11-Projekt über HmiMains eigenen Kanal und fängt die Antworten ab. Bitte nicht mit
eigenen Sendeprogrammen im Auto nachmachen.

## Daten vom iPhone

Apple Maps liefert über iAP2 die Nachrichten `0x5201` (Zustand, Entfernung, nächstes Manöver) und `0x5202` (Manöver mit
Art, Straße und Winkel). In den Aufzeichnungen kam `0x5201` etwa einmal pro Sekunde, auch im Stand. Die längste Pause
während einer Führung war 4 Sekunden.

## Daten vom Android-Handy (ab v1.2)

Google Maps und Waze senden auf dem Kanal für die Navigation den Status (`0x8003`), die nächste Abbiegung (`0x8004`) und danach
die Entfernung dazu (`0x8005`). Aus Protokollen eines E61, gefunden von
[seriyodessit](https://github.com/seriyodessit/bmw-cic-androidauto):

- Die Entfernung kommt bis zu 2 Sekunden nach der neuen Abbiegung. So lange zeigen wir keine, statt der alten.
- Im Kreisverkehr nennt die Seite die Fahrtrichtung im Kreis, nicht die Seite der Ausfahrt.
- „Geradeaus“ mit einem anderen Winkel widerspricht sich, dafür gibt es keinen Pfeil.
- Waze kann bis zu einer Minute schweigen.

`libcicaa.so` legt die Daten in den gemeinsamen Speicher `/cicaa_nav`, `libcicplay.so` liest sie dort und zeichnet.
