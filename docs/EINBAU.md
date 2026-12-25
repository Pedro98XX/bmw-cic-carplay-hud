# Einbau und Rückweg

*[English](INSTALL.md)*

**Kein CarPlay, nur Android Auto?** Dann gilt nur [Punkt 6](#6-nur-android-auto-ohne-carplay-v14).

**Für alles andere muss CarPlay schon installiert sein und laufen.** Du brauchst den Stick, mit dem du CarPlay installiert hast, also den aus
[bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases), wo dein Ordner `MFI` mit deiner eigenen Identität schon drauf liegt.

**Welche Datei?** Jede ist genau für eine CarPlay-Version gebaut:

| Deine CarPlay-Version | Datei | Stand |
|---|---|---|
| **2026.12.19-pr2** | `carplay-hud-v1.3.zip` | bewährt, Android Auto mit Google Maps im E60 getestet |
| **2026.12.19-pr2** | `carplay-hud-v1.5.1.zip` | neu, in dieser Fassung noch nicht im Auto getestet |
| **2026.12.16** | `carplay-hud-v1.1.zip` | Apple Maps im E60 auf der Straße getestet |

Passt beides nicht zusammen, meldet CarPlay [Installation passt nicht](#carplay-meldet-installation-passt-nicht) (englisch
„Unsupported Install“). Für andere Versionen wie 2026.12.19-pr1 ist keine dieser Dateien gebaut.

## 1. Passt dein Auto?

| HmiMain-Version | HUD-Anzeige |
|---|---|
| `B1107-501-1121A` | im E60 mit Werks-HUD getestet, im E70 laut Rückmeldung mit v1.2 |
| `B1107-501-1123B` | Prüfung sollte bestehen, mit Head-up-Display **nicht** getestet |
| `B1107-501-1123S` | ab v1.2, zum Beispiel F10, F13, F30 mit CIC. Laut Rückmeldung läuft v1.4 in einem F13. Mit CarPlay läuft v1.3 in einem [F02](https://github.com/Pedro98XX/bmw-cic-hud-carplay/issues/4), dessen Version ist nicht bekannt |
| andere | bleibt aus. Dafür müsste die Version erst ergänzt werden |

CICs der Variante „Asn“ (zum Beispiel aus dem Nahen Osten) haben ein anderes Navi-Programm. Dort bleibt das HUD aus, auch wenn die
HmiMain-Version passt.

Die Prüfung im Plugin entscheidet, nicht diese Tabelle. Es muss ein originales BMW-Head-up-Display sein, ab Werk oder
nachgerüstet und codiert.

**So findest du deine Version:** Ist das Protokoll von CarPlay eingeschaltet, steht sie in der `plugin.log`, in der Zeile
`meta: on for B1107-501-....`. Die Datei kopiert der Installer beim Einstecken in den Ordner `CPLOGS` auf dem Stick.
Ohne Protokoll geht es über **Extract FS0** im Installationsmenü, dann steht sie in `CICVER/L6Version.txt`.
`fs0.img` niemals weitergeben, darin sind private Fahrzeugdaten.

## 2. Einbau

1. **Sicherung:** Kopiere den ganzen Inhalt deines CarPlay-Sticks in einen Ordner auf dem PC. Den brauchst du für den Rückweg.
2. Lade die passende Datei herunter und entpacke sie: [`carplay-hud-v1.3.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/carplay-hud-v1.3.zip),
   [`carplay-hud-v1.5.1.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/carplay-hud-v1.5.1.zip) oder
   [`carplay-hud-v1.1.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/releases/download/V1.1/carplay-hud-v1.1.zip).
3. Kopiere den Inhalt auf den Stick und lass vorhandene Dateien **überschreiben**. Ersetzt werden `CPL/libcicplay.so`,
   ab v1.3 auch `CPL/CPPlugin.so` und `CPL/CPPlugin.xml`, ab v1.5 auch `CPL/cicaalive`, und `CPLSET/switches.list`, neu ist `CPLSET/arrows.on`. Alles andere bleibt, auch dein Ordner `MFI`.
4. Auto abstellen, Handy trennen, Navi ganz hochfahren lassen. Dann den Stick in den USB-Anschluss stecken.
5. Kommt das Installationsmenü, wähle **Update CarPlay**. Ohne Menü läuft es von selbst.
6. Warte, bis das Navi neu gestartet ist. Zündung und Stick solange nicht anfassen.

**Von v1.2 auf v1.3:** genauso, einfach über den vorhandenen Stick kopieren. Die Datei für Android Auto ist in v1.3 dieselbe wie in
v1.2, der Android-Auto-Stick muss dafür nicht noch einmal ins Auto.

**Von v1.3 auf v1.5:** genauso. Der Android-Auto-Stick muss auch hier nicht noch einmal ins Auto. Heb die Sicherung deines Sticks auf, falls du zurück
willst.

**Balken aus:** eine Datei `arrows-bar.off` mit dem Inhalt `1` in `CPLSET` auf den Stick legen.

**F-Modell:** Ab v1.5.1 kommt der Straßenname von selbst, passend gekürzt für die kurze Zeile der F-Modelle. Mit CarPlay ist das noch in keinem
Auto bestätigt. Stört er in deinem Auto, lege eine Datei `street.off` mit dem Inhalt `1` in `CPLSET` auf den Stick. Bei v1.2 bis v1.5 ist er aus, dort
schaltet ihn die Datei `street.on` mit dem Inhalt `1` ein. Der E60 braucht beides nicht.

### Einstellungen ab v1.5

Jede Einstellung ist eine Datei im Ordner `CPLSET` auf dem CarPlay-Stick. Datei anlegen, Stick einstecken, **Update CarPlay** wählen. Fehlt die Datei
beim nächsten Aktualisieren, ist die Einstellung wieder aus.

| Datei | Inhalt | Wirkung |
|---|---|---|
| `boost.on` | `1` | Ladedruck-Uhr, solange keine Route läuft. Nur für den **M57 mit DDE 6**, zum Beispiel E60 535d. Bei jedem anderen Motor bleibt sie aus. Nach dem Start kann es ein bis zwei Minuten dauern, bis sie erscheint |
| `arrows-own.on` | `1` | legt die Felder im HUD selbst an, wenn das BMW-Navi es nie tut. Ein Versuch, in keinem Auto bestätigt. Prüfe vorher die [Codierung](#hud-richtig-codieren-e60-e61-e63-e64) |
| `sound.txt` | `300 16` | der alte, größere Tonpuffer. Nur wenn der Ton von CarPlay aussetzt |
| `pace.txt` | `0` | zeigt jedes Bild sofort wie in v1.3. Nur wenn das Bild ruckelt |

Die Uhr fragt das Motorsteuergerät über den Diagnosedienst im CIC, etwa viermal pro Sekunde und nur bei laufendem Motor. Sie liest nur. Steht
das Auto, hört sie nach 10 Minuten auf, damit die Batterie nicht leer wird.

## 3. Android Auto im HUD (ab v1.2)

Nur nötig, wenn du auch Android Auto auf dem CIC hast. Voraussetzungen:

- Punkt 2 ist mit **v1.3 oder v1.5** erledigt. Gezeichnet wird vom CarPlay-Teil, ein iPhone brauchst du dafür nicht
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

### HUD richtig codieren (E60, E61, E63, E64)

Bei einem Auto mit nachgerüstetem CIC stand im HUD-Steuergerät der falsche Wert. Danach kam der Testpfeil, nur durch das Codieren,
ohne eine andere Datei von hier. So prüfst und änderst du es mit NCS Expert:

1. Das Steuergerät **HUD** mit dem Job `coapiReadSgGetFswPsw` auslesen
2. Die `FSW_PSW.TRC` aus dem WORK-Ordner sichern und eine Kopie davon `FSW_PSW.MAN` nennen
3. In der MAN alle Zeilen drin lassen und nur diese Werte prüfen:

   | Wert | Richtig für Europa | Hinweis |
   |---|---|---|
   | `NAVI_AUSSTATTUNG` | `low_guiding` | `high_guiding` nimmt BMW nur für Japan, Korea, China und Taiwan. Damit bleibt das HUD dunkel |
   | `M_SPORT_HUD` | `nicht_aktiv` | Außer beim M5 und M6, nur die haben ab Werk eine M-Ansicht. Zum Testen reicht es, die normale Ansicht zu nehmen |

4. Mit `SG_CODIEREN` codieren, danach die Zündung aus- und wieder einschalten
5. Im CIC muss `HEADUP_DISPLAY = aktiv` und `GUIDING_KOMBI_HUD = rueko_mit_hud` stehen. In den iDrive-Einstellungen vom HUD muss
   die Navigation angehakt sein

Codieren machst du auf eigenes Risiko. Heb die gesicherte TRC auf, damit kommst du zurück.

### CarPlay läuft, aber das HUD bleibt dunkel

1. Prüfe die Codierung vom **HUD-Steuergerät** (E60/E61/E63/E64, NCS Expert): `NAVI_AUSSTATTUNG` muss `low_guiding` sein, siehe
   [HUD richtig codieren](#hud-richtig-codieren-e60-e61-e63-e64).
   `high_guiding` nimmt BMW nur für Japan, Korea, China und Taiwan, das HUD antwortet dann auf keinen Navi-Befehl. Bei einem
   Tester war das der Grund und nicht der fehlende Freischaltcode (FSC), anders als hier vorher stand. Nimm außerdem die normale
   Ansicht statt der M-Ansicht und setz in den iDrive-Einstellungen vom HUD den Haken bei Navigation. Starte dann eine Route im
   **BMW-Navi**, falls es freigeschaltet ist: Dessen Pfeile müssen ebenfalls kommen.
2. In der `plugin.log` steht dann `BMW's areas kind=1 connected=0` mit lauter Nullen und `areas were not found`. Bei
   einem passenden Auto steht dort `connected=1` und dahinter die Nummern der Felder.
3. Kommen die BMW-Pfeile, unsere aber nicht: Mit v1.1 und v1.2 nach dem Start 3 Minuten warten, dann erst das Handy anstecken. v1.3 sucht
   von selbst weiter.

### CarPlay meldet „Installation passt nicht“

Auf Englisch heißt die Meldung „Unsupported Install“. **Ist CarPlay nach dem Neustart ganz aus dem Menü verschwunden, prüfe zuerst
dasselbe:** v1.3 oder v1.5 über CarPlay 2026.12.16 passt nicht zusammen. Die CarPlay-Version im Navi und die `CPL/libcicplay.so` aus diesem Projekt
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
auf den Stick, ab v1.3 auch die alten `CPL/CPPlugin.so` und `CPL/CPPlugin.xml`, ab v1.5 auch `CPL/cicaalive`. Dann wie beim Einbau **Update CarPlay** wählen.

**CarPlay ganz entfernen:** Im Installationsmenü **Uninstall CarPlay** wählen oder den Stick `cic_cpl-recovery` aus den
[Releases von bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases) benutzen. Das löscht auch Einstellungen und Kopplung.

**Navi von Hand neu starten:** den Lautstärkeknopf etwa 25 Sekunden gedrückt halten.

## 6. Nur Android Auto, ohne CarPlay (v1.4)

Gilt genauso für v1.5. Für ein CIC, auf dem nur Android Auto läuft. CarPlay, ein iPhone und MFi-Dateien brauchst du nicht. Hast du CarPlay drauf, nimm
stattdessen [Punkt 2](#2-einbau) und [Punkt 3](#3-android-auto-im-hud-ab-v12).

**Voraussetzungen**

- CIC HIGH mit HmiMain `B1107-501-1121A`, `-1123B` oder `-1123S`. `-1123B` ist noch nicht im Auto bestätigt
- originales BMW-Head-up-Display, ab Werk oder nachgerüstet, codiert mit `NAVI_AUSSTATTUNG = low_guiding` (E60/E61/E63/E64). Noch nicht geprüft mit dieser Version: ein nicht freigeschaltetes BMW-Navi (FSC)
- [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto/releases) in genau der Version **1.1.3** ist installiert und läuft

**Einbau**

1. Lade [`androidauto-hud-only-v1.4.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/androidauto-hud-only-v1.4.zip) (im E61 und F13 getestet) oder
   [`androidauto-hud-only-v1.5.1.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/androidauto-hud-only-v1.5.1.zip) (neu, noch nicht im Auto getestet) herunter und entpacke es. v1.5.1 kommt einfach
   über v1.4.
2. Kopiere den Inhalt auf einen leeren FAT32-Stick. Nimm nicht deinen Android-Auto-Stick, sonst wird dort etwas überschrieben. `copie_scr.sh`
   muss in der obersten Ebene liegen.
3. Auto abstellen, Handy trennen, Zündung oder Motor an und etwa 2 Minuten warten, bis das CIC ganz hochgefahren ist.
4. Stick einstecken. Auf dem Schirm steht „ANDROID AUTO – INSTALLING…“, danach startet das CIC von selbst neu. Stick und Zündung bis dahin
   nicht anfassen. Bei „INSTALL FAILED“ steht der Grund dabei, das Auto bleibt dann, wie es war.
5. Stick abziehen, Android Auto verbinden und in Google Maps eine Route starten. Nach einem Kaltstart kann es bis zu 3 Minuten dauern.

Unter Multimedia gibt es jetzt **HUD Android Auto**. Dort stellst du den Balken, den Straßennamen für F-Modelle und die Logs ein. Die letzten
Zeilen zeigen, woran es gerade liegt, zum Beispiel „BMW-Navigation ist aktiv und hat Vorrang“.

**Ladedruck-Uhr (v1.5, nur M57 mit DDE 6):** vor dem Einstecken eine leere Datei `boost.on` in den Ordner `HUD` auf dem Stick legen. Wieder weg geht sie mit
`boost.off`. Genauso funktioniert `arrows-own.on`, siehe [Einstellungen](#einstellungen-ab-v15).

**Logs:** „Logs schreiben“ ankreuzen, fahren, Stick wieder einstecken. Sie liegen dann in `HUDLOGS`. Vor dem Weitergeben durchsehen, darin können
Straßennamen stehen.

**Rückweg:** Eine leere Datei `REMOVE.txt` in die oberste Ebene des Sticks legen und einstecken. Mach das auch, bevor du CarPlay oder eine andere
Version von AAPlugin installierst.
