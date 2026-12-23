# Einbau und Rückweg

*[English](INSTALL.md)*

**CarPlay muss schon installiert sein und laufen.** Du brauchst den Stick, mit dem du CarPlay installiert hast, also den aus
[bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases), wo dein Ordner `MFI` mit deiner eigenen Identität schon drauf liegt.

**Welche Datei?** Jede ist genau für eine CarPlay-Version gebaut:

| Deine CarPlay-Version | Datei | Stand |
|---|---|---|
| **2026.12.19-pr2** | `carplay-hud-v1.3.zip` | empfohlen, Android Auto mit Google Maps im E60 getestet |
| **2026.12.16** | `carplay-hud-v1.1.zip` | Apple Maps im E60 auf der Straße getestet |

Passt beides nicht zusammen, meldet CarPlay [Installation passt nicht](#carplay-meldet-installation-passt-nicht) (englisch
„Unsupported Install“). Für andere Versionen wie 2026.12.19-pr1 ist keine der beiden Dateien gebaut.

## 1. Passt dein Auto?

| HmiMain-Version | HUD-Anzeige |
|---|---|
| `B1107-501-1121A` | im E60 mit Werks-HUD getestet, im E70 laut Rückmeldung mit v1.2 |
| `B1107-501-1123B` | Prüfung sollte bestehen, mit Head-up-Display **nicht** getestet |
| `B1107-501-1123S` | ab v1.2, zum Beispiel F10, F13, F30 mit CIC. **Nicht** im Auto getestet |
| andere | bleibt aus. Dafür müsste die Version erst ergänzt werden |

CICs der Variante „Asn“ (zum Beispiel aus dem Nahen Osten) haben ein anderes Navi-Programm. Dort bleibt das HUD aus, auch wenn die
HmiMain-Version passt.

Die Prüfung im Plugin entscheidet, nicht diese Tabelle. Das Head-up-Display muss ab Werk verbaut sein.

**So findest du deine Version:** Ist das Protokoll von CarPlay eingeschaltet, steht sie in der `plugin.log`, in der Zeile
`meta: on for B1107-501-....`. Die Datei kopiert der Installer beim Einstecken in den Ordner `CPLOGS` auf dem Stick.
Ohne Protokoll geht es über **Extract FS0** im Installationsmenü, dann steht sie in `CICVER/L6Version.txt`.
`fs0.img` niemals weitergeben, darin sind private Fahrzeugdaten.

## 2. Einbau

1. **Sicherung:** Kopiere den ganzen Inhalt deines CarPlay-Sticks in einen Ordner auf dem PC. Den brauchst du für den Rückweg.
2. Lade die passende Datei herunter und entpacke sie: [`carplay-hud-v1.3.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/carplay-hud-v1.3.zip) oder
   [`carplay-hud-v1.1.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/releases/download/V1.1/carplay-hud-v1.1.zip).
3. Kopiere den Inhalt auf den Stick und lass vorhandene Dateien **überschreiben**. Ersetzt werden `CPL/libcicplay.so`,
   bei v1.3 auch `CPL/CPPlugin.so` und `CPL/CPPlugin.xml`, und `CPLSET/switches.list`, neu ist `CPLSET/arrows.on`. Alles andere bleibt, auch dein Ordner `MFI`.
4. Auto abstellen, Handy trennen, Navi ganz hochfahren lassen. Dann den Stick in den USB-Anschluss stecken.
5. Kommt das Installationsmenü, wähle **Update CarPlay**. Ohne Menü läuft es von selbst.
6. Warte, bis das Navi neu gestartet ist. Zündung und Stick solange nicht anfassen.

**Von v1.2 auf v1.3:** genauso, einfach über den vorhandenen Stick kopieren. Die Datei für Android Auto ist in v1.3 dieselbe wie in
v1.2, der Android-Auto-Stick muss dafür nicht noch einmal ins Auto.

**Balken aus:** eine Datei `arrows-bar.off` mit dem Inhalt `1` in `CPLSET` auf den Stick legen.

**F-Modell:** Für den Straßennamen im Head-up-Display lege zusätzlich eine Datei `street.on` mit dem Inhalt `1` in
`CPLSET` auf den Stick. Das ist noch in keinem Auto getestet. Der E60 braucht sie nicht.

## 3. Android Auto im HUD (ab v1.2)

Nur nötig, wenn du auch Android Auto auf dem CIC hast. Voraussetzungen:

- Punkt 2 ist mit **v1.3** erledigt. Gezeichnet wird vom CarPlay-Teil, ein iPhone brauchst du dafür nicht
- [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto/releases) in genau der Version **1.1.3** ist installiert und läuft

So geht es:

1. Sichere den Inhalt deines Android-Auto-Sticks auf dem PC.
2. Lade [`androidauto-hud-v1.3.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/androidauto-hud-v1.3.zip) herunter und entpacke es.
3. Kopiere den Inhalt auf den **Android-Auto-Stick** und lass überschreiben. Ersetzt wird nur `AAP/libcicaa.so`.
4. Auto abstellen, Handy trennen, Navi ganz hochfahren lassen, Stick einstecken und warten, bis das Navi neu gestartet ist.
5. Android-Handy anstecken und in Google Maps oder Waze eine Route starten.

Pfeile von Android Auto wieder aus: eine Datei `aaarrows.off` mit dem Inhalt `1` in `CPLSET` auf den CarPlay-Stick legen und CarPlay
aktualisieren. Ganz zurück: die alte `AAP/libcicaa.so` aus der Sicherung auf den Android-Auto-Stick kopieren und einstecken.

## 4. Läuft es?

- CarPlay verbinden und in Apple Maps eine Route starten. Pfeil, Straße und Entfernung erscheinen im Head-up-Display.
- Die Navigation von BMW darf dabei keine eigene Route haben, denn sie hat Vorrang.
- In der `plugin.log` steht bei Erfolg `cluster arrows ready=1`. Bei `cluster arrows: off` steht der Grund dahinter.

Ohne Route testen: siehe `arrowtest.on` in der [README](../README.md#einschalten).

### CarPlay läuft, aber das HUD bleibt dunkel

1. Starte eine Route im **BMW-Navi**. Kommen auch dessen Pfeile nicht ins HUD oder ist die Navigation ausgegraut, können
   unsere ebenfalls nicht erscheinen: Das BMW-Navi legt die Felder im HUD an. Bei einem nachgerüsteten CIC fehlen dafür oft
   die Freischaltcodes (FSC).
2. In der `plugin.log` steht dann `BMW's areas kind=1 connected=0` mit lauter Nullen und `areas were not found`. Bei
   einem passenden Auto steht dort `connected=1` und dahinter die Nummern der Felder.
3. Kommen die BMW-Pfeile, unsere aber nicht: Mit v1.1 und v1.2 nach dem Start 3 Minuten warten, dann erst das Handy anstecken. v1.3 sucht
   von selbst weiter.

### CarPlay meldet „Installation passt nicht“

Auf Englisch heißt die Meldung „Unsupported Install“. Die CarPlay-Version im Navi und die `CPL/libcicplay.so` aus diesem Projekt
passen nicht zusammen. Nimm die Datei, die laut Tabelle oben zu deiner CarPlay-Version gehört. Oder geh auf die getestete
Version zurück:

1. Kopiere das komplette CarPlay **2026.12.16** aus den [Releases von bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases) auf den
   Stick, dazu deinen eigenen Ordner `MFI`.
2. Installiere es und prüfe, ob CarPlay normal verbindet.
3. Kopiere danach den Inhalt von `carplay-hud-v1.1.zip` auf denselben Stick und installiere noch einmal.

Willst du deine CarPlay-Version behalten, geh auf deren eigene `CPL/libcicplay.so` zurück, wie unter [Rückweg](#5-rückweg)
beschrieben. CarPlay läuft dann wie vorher, nur ohne Head-up-Display.

## 5. Rückweg

**Nur das HUD ausschalten:** Lösche `CPLSET/arrows.on` vom Stick, die `switches.list` bleibt. Stick einstecken,
**Update CarPlay** wählen und danach das Navi von Hand neu starten. CarPlay läuft normal weiter.

**Zurück auf das Original-CarPlay:** Lösche `CPLSET/arrows.on` und kopiere die alte `CPL/libcicplay.so` aus deiner Sicherung
auf den Stick, bei v1.3 auch die alten `CPL/CPPlugin.so` und `CPL/CPPlugin.xml`. Dann wie beim Einbau **Update CarPlay** wählen.

**CarPlay ganz entfernen:** Im Installationsmenü **Uninstall CarPlay** wählen oder den Stick `cic_cpl-recovery` aus den
[Releases von bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases) benutzen. Das löscht auch Einstellungen und Kopplung.

**Navi von Hand neu starten:** den Lautstärkeknopf etwa 25 Sekunden gedrückt halten.
