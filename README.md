# CarPlay-Navigation im originalen Head-up-Display · BMW E60 mit CIC

*[English below](#english)*

Zeigt die Abbiegehinweise aus **Apple Maps** im werkseitigen Head-up-Display des BMW E60: Pfeil, Straßenname und
Entfernung. Gebaut als Erweiterung des CarPlay-Plugins aus
[wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi).

![Test im Auto](docs/hud-carplay-test.jpg)

*Testbild im E60. Darunter eine am PC berechnete Vorschau, keine Fotos:*

![Vorschau der Pfeile](docs/arrows.png)

## Stand

| | |
|---|---|
| Getestetes Auto | E60 535d LCI mit CIC HIGH und Werks-HUD (**ein** Auto) |
| Firmware | HmiMain `B1107-501-1121A` |
| Auf der Straße geprüft | Pfeil, Straße, Entfernung, zweizeilige Straßennamen, Ausfahrtnummer im Kreisverkehr, Ausblenden am Ende der Route (v1.1) |
| Noch nicht im Auto geprüft | Abschalten nach 10 s ohne Daten |
| Karten-App | nur Apple Maps getestet |

Das ist ein Hobbyprojekt ohne Garantie. Es verändert die Software der Headunit. Benutzung auf eigene Gefahr. Verlass
dich beim Fahren auf die Straße und die Schilder, nicht auf den Pfeil.

## Was es macht

- Pfeil für jede Manöverart, die das iPhone meldet, auch Kreisverkehr, Ausfahrten und Ziel
- Straßenname in Großbuchstaben auf zwei Zeilen. Lange Wörter werden getrennt, „STRASSE“ wird bei Bedarf zu „STR.“
- Im Kreisverkehr die Nummer der Ausfahrt vor dem Straßennamen
- Läuft eine Route im BMW-Navi, hat sie Vorrang
- Meldet das iPhone 10 Sekunden lang nichts mehr, verschwindet der Pfeil
- Vor dem Einschalten werden 12 Funktionen der Firmware per Prüfsumme verglichen. Passt etwas nicht, bleibt das HUD aus

**Grenzen:** Das Wort „Ausfahrt“ ist fest auf Deutsch. Android Auto zeigt nichts im HUD. Der Entfernungsbalken wird
nicht benutzt.

## Das wird gebraucht

1. Ein laufendes CarPlay-Plugin aus [bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi), samt der dort
   beschriebenen Codierung
2. **Eine eigene MFi-Identität.** Hier sind keine Zertifikate und keine Schlüssel enthalten. Bitte auch nicht per
   Issue danach fragen
3. Zum Bauen: QNX Momentics 6.3 mit den SH4-Werkzeugen, siehe Anleitung des Originalprojekts

## Bauen

```sh
git clone --recurse-submodules https://github.com/wdijahah/bmw-cic-mmi
cd bmw-cic-mmi
git checkout 0c9c3b1
git submodule update --init --recursive
git apply /pfad/zu/patches/0001-cluster-arrows-m-zeb-PR36.patch
git apply /pfad/zu/patches/0002-e60-head-up-display.patch
git apply /pfad/zu/patches/0003-german-status-line.patch     # optional
python3 cpl/tools/build.py
```

## Einschalten

Die Dateien aus `stick/CPLSET/` auf den CarPlay-Stick in den Ordner `CPLSET` legen. Steht dort schon eine
`switches.list`, die beiden Zeilen ergänzen. Zum Ausschalten `arrows.on` vom Stick löschen, neu einstecken und das Navi
neu starten.

Für einen Test ohne Route zusätzlich eine Datei `arrowtest.on` mit dem Inhalt `1` in `CPLSET` anlegen. Nach dem Verbinden erscheint
dann rund 24 Sekunden lang ein Rechtspfeil mit „CARPLAY TEST“.

## Anderes Auto oder andere Firmware?

Berichte sind willkommen. Bitte HmiMain-Version, Fahrzeug, Baujahr und die Zeilen mit `cluster arrows` aus der
`plugin.log` angeben. **Logs vorher durchsehen:** Sie können Routen, Straßennamen und Gerätedaten enthalten.

Wie das HUD angesprochen wird, steht in [docs/PROTOKOLL.md](docs/PROTOKOLL.md).

## Danke

- [wdijahah](https://github.com/wdijahah/bmw-cic-mmi) und Mitwirkende für CarPlay auf dem CIC
- [m-zeb](https://github.com/m-zeb) für die Abbiegepfeile im F11
  ([Pull Request 36](https://github.com/wdijahah/bmw-cic-mmi/pull/36)). Darauf baut dieses Projekt auf
- [JayJay3071/nbt-android-auto](https://github.com/JayJay3071/nbt-android-auto) für die Dokumentation des HUD-Terminals
- [@isaacrivas10](https://github.com/isaacrivas10) für die Hilfe bei der Analyse

## Lizenz

GPL-3.0, siehe [LICENSE](LICENSE) und [NOTICE](NOTICE). Kein Produkt von BMW oder Apple und nicht mit ihnen verbunden.
BMW, Apple, CarPlay und Apple Maps sind Marken ihrer Inhaber. BMW-Firmware ist nicht enthalten.

---

## English

Shows **Apple Maps** turn-by-turn guidance (arrow, street, distance) in the factory head-up display of a BMW E60 with
the CIC head unit. It extends the CarPlay plugin of [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) and
is based on m-zeb's cluster arrows for the F11
([PR 36](https://github.com/wdijahah/bmw-cic-mmi/pull/36)).

**Status:** tested in **one** car: E60 535d LCI, CIC HIGH, factory HUD, HmiMain `B1107-501-1121A`. Version 1.1 was
checked on the road: arrow, distance, two-line street names, roundabout exit numbers, and the display clearing when the
route ends. Only the switch-off after 10 s without data has not been tested in the car yet.

**Safety checks:** twelve firmware functions are compared by checksum before anything is switched on. If one differs, the
HUD stays off. BMW's own guidance always goes first.

**Limits:** the word "Ausfahrt" (exit) is fixed German text, only Apple Maps has been tested, and the distance bar is
not used.

**Needed:** a working CarPlay plugin from bmw-cic-mmi and **your own MFi identity**. No certificates or keys are
included; please do not ask for them. Build and switch it on with the commands above. The protocol notes are in
[docs/PROTOKOLL.md](docs/PROTOKOLL.md) (German).

**Thanks:** wdijahah and contributors, m-zeb, JayJay3071, and [@isaacrivas10](https://github.com/isaacrivas10) for help with
the analysis.

Hobby project, no warranty, use at your own risk. Not affiliated with BMW or Apple. GPL-3.0.
