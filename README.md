# CarPlay-Navigation im originalen Head-up-Display · BMW E60 mit CIC

**[English version](#english)**

Zeigt die Abbiegehinweise aus **Apple Maps** im werkseitigen Head-up-Display des BMW E60: Pfeil, Straßenname und
Entfernung. Gebaut als Erweiterung des CarPlay-Plugins aus
[wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi).

> [!IMPORTANT]
> **CarPlay muss vorher schon installiert sein und laufen.** Dieses Projekt rüstet kein CarPlay nach, es bringt nur die
> Navigation von CarPlay ins Head-up-Display. Installiere zuerst [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi)
> und prüfe, dass CarPlay auf dem CIC funktioniert. Erst danach kommt dieses Projekt dazu.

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

## Was ist hier neu?

m-zeb zeigt die Abbiegepfeile vom iPhone im **Kombiinstrument** eines F11. Von ihm kommen das Auslesen der Route, die
Pfeilbilder und der Weg durch HmiMain. Neu in diesem Projekt ist:

- das **Head-up-Display** des E60 als Anzeige, mit eigenen Feldern und eigener Adresse
- die Firmware `B1107-501-1121A` mit eigenen Prüfsummen
- der Straßenname, auf zwei Zeilen verteilt
- die Nummer der Ausfahrt im Kreisverkehr
- Entfernung und Einheit in einem Feld
- das Abschalten nach 10 Sekunden ohne Daten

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

1. **Zuerst CarPlay:** ein bereits installiertes und laufendes CarPlay-Plugin aus [bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi), samt der dort
   beschriebenen Codierung
2. **Eine eigene MFi-Identität.** Hier sind keine Zertifikate und keine Schlüssel enthalten. Bitte auch nicht per
   Issue danach fragen
3. Nur zum Selberbauen: QNX Momentics 6.3 mit den SH4-Werkzeugen, siehe Anleitung des Originalprojekts

## Einbauen

Am einfachsten geht es mit der fertigen Datei `carplay-hud-v1.1.zip` aus dem [Release V1.1](https://github.com/Pedro98XX/bmw-cic-carplay-hud/releases/tag/V1.1). Sie wird auf den vorhandenen CarPlay-Stick
kopiert. Schritt für Schritt, mit Versionsprüfung und Rückweg: **[docs/EINBAU.md](docs/EINBAU.md)**

## Selbst bauen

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
`switches.list`, die Zeilen `arrows.on` und `arrowtest.on` ergänzen. In der fertigen Datei ist das schon erledigt. Zum
Ausschalten siehe [Rückweg](docs/EINBAU.md#4-rückweg).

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
- **Claude**, die KI von [Anthropic](https://www.anthropic.com), für die Hilfe bei Analyse, Code und Anleitung. Getestet hat
  alles ein Mensch im echten Auto

## Lizenz

GPL-3.0, siehe [LICENSE](LICENSE) und [NOTICE](NOTICE). Kein Produkt von BMW oder Apple und nicht mit ihnen verbunden.
BMW, Apple, CarPlay und Apple Maps sind Marken ihrer Inhaber. BMW-Firmware ist nicht enthalten.

---

## English

Shows **Apple Maps** turn-by-turn guidance in the factory head-up display of the BMW E60: arrow, street name and distance.
Built as an extension of the CarPlay plugin from
[wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi). The first picture at the top is a test image in the car.
The second one is a preview of the arrows, drawn on a PC.

> [!IMPORTANT]
> **CarPlay must already be installed and working.** This project does not add CarPlay to the car, it only brings
> CarPlay's navigation to the head-up display. First install [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi)
> and make sure CarPlay runs on your CIC. Only then add this project.

### Status

| | |
|---|---|
| Tested car | E60 535d LCI with CIC HIGH and factory HUD (**one** car) |
| Firmware | HmiMain `B1107-501-1121A` |
| Checked on the road | arrow, street, distance, two-line street names, roundabout exit number, clearing at the end of the route (v1.1) |
| Not yet checked in the car | switch-off after 10 s without data |
| Maps app | only Apple Maps tested |

This is a hobby project without any warranty. It changes the software of the head unit. Use it at your own risk. While
driving, trust the road and the signs, not the arrow.

### What is new here?

m-zeb shows the iPhone's turn arrows in the **instrument cluster** of an F11. Reading the route, the arrow pictures and the
way through HmiMain are his work. New in this project:

- the **head-up display** of the E60 as the target, with its own areas and address
- the firmware `B1107-501-1121A` with its own checksums
- the street name, laid out on two lines
- the exit number at roundabouts
- distance and unit in a single area
- the switch-off after 10 seconds without data

### What it does

- An arrow for every kind of maneuver the iPhone reports, including roundabouts, exits and the destination
- The street name in capitals on two lines. Long words are hyphenated, and "STRASSE" becomes "STR." when needed
- At roundabouts, the exit number in front of the street name
- A route in BMW's own navigation always has priority
- If the iPhone sends nothing for 10 seconds, the arrow disappears
- Before anything is switched on, 12 firmware functions are compared by checksum. If one differs, the HUD stays off

**Limits:** The word "Ausfahrt" (exit) is fixed German text. Android Auto shows nothing in the HUD. The distance bar is not
used.

### How it works

1. Apple Maps sends the route to the CarPlay plugin as data (iAP2 route guidance). Nothing is read from the picture.
2. The plugin picks the arrow, lays out the street name and builds the drawing commands.
3. It sends them through HmiMain's own channel to the HUD (MOST FBlock `0x82`), into the areas BMW's navigation made there.

The details are in [docs/PROTOCOL.md](docs/PROTOCOL.md).

### What you need

1. **CarPlay first:** an already installed and working CarPlay plugin from [bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi), including the coding described
   there
2. **Your own MFi identity.** No certificates or keys are included here. Please do not open issues asking for them
3. Only to build it yourself: QNX Momentics 6.3 with the SH4 tools, see the instructions of the original project

### Install

The easiest way is the ready-made file `carplay-hud-v1.1.zip` from the [V1.1 release](https://github.com/Pedro98XX/bmw-cic-carplay-hud/releases/tag/V1.1). It is copied to your existing CarPlay stick. Step
by step, including the version check and the way back: **[docs/INSTALL.md](docs/INSTALL.md)**

### Build it yourself

```sh
git clone --recurse-submodules https://github.com/wdijahah/bmw-cic-mmi
cd bmw-cic-mmi
git checkout 0c9c3b1
git submodule update --init --recursive
git apply /path/to/patches/0001-cluster-arrows-m-zeb-PR36.patch
git apply /path/to/patches/0002-e60-head-up-display.patch
git apply /path/to/patches/0003-german-status-line.patch     # optional, changes German menu words only
python3 cpl/tools/build.py
```

### Switch it on

Copy the files from `stick/CPLSET/` into the `CPLSET` folder of your CarPlay stick. If there already is a `switches.list`,
add the lines `arrows.on` and `arrowtest.on` to it. The ready-made file already contains this. To switch it off, see
[Way back](docs/INSTALL.md#4-way-back).

To test it without a route, also create a file `arrowtest.on` containing `1` in `CPLSET`. After connecting, a right arrow
with "CARPLAY TEST" is shown for about 24 seconds.

### Another car or firmware?

Reports are welcome. Please include the HmiMain version, the car, its model year and the lines with `cluster arrows` from
`plugin.log`. **Check your logs first:** they may contain routes, street names and device data.

### Thanks

- [wdijahah](https://github.com/wdijahah/bmw-cic-mmi) and contributors for CarPlay on the CIC
- [m-zeb](https://github.com/m-zeb) for the turn arrows in the F11
  ([pull request 36](https://github.com/wdijahah/bmw-cic-mmi/pull/36)), which this project is based on
- [JayJay3071/nbt-android-auto](https://github.com/JayJay3071/nbt-android-auto) for documenting the HUD terminal
- [@isaacrivas10](https://github.com/isaacrivas10) for his help with the analysis
- **Claude**, the AI made by [Anthropic](https://www.anthropic.com), for help with the analysis, the code and the guides. All
  testing in the car was done by a human

### Licence

GPL-3.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE). Not a product of BMW or Apple and not affiliated with them. BMW, Apple,
CarPlay and Apple Maps are trademarks of their owners. No BMW firmware is included.
