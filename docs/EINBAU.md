# Einbau und Rückweg

*[English](INSTALL.md)*

**CarPlay muss schon installiert sein und laufen.** Du brauchst den Stick, mit dem du CarPlay installiert hast, also den aus
[bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases), Version **2026.12.16**. Dein Ordner `MFI` mit deiner eigenen Identität liegt dort schon drauf.

## 1. Passt dein Auto?

| HmiMain-Version | HUD-Anzeige |
|---|---|
| `B1107-501-1121A` | im E60 mit Werks-HUD getestet |
| `B1107-501-1123B` | Prüfung sollte bestehen, mit Head-up-Display **nicht** getestet |
| andere | bleibt aus. Dafür müsste die Version erst ergänzt werden |

Die Prüfung im Plugin entscheidet, nicht diese Tabelle. Das Head-up-Display muss ab Werk verbaut sein.

**So findest du deine Version:** Ist das Protokoll von CarPlay eingeschaltet, steht sie in der `plugin.log`, in der Zeile
`meta: on for B1107-501-....`. Die Datei kopiert der Installer beim Einstecken in den Ordner `CPLOGS` auf dem Stick.
Ohne Protokoll geht es über **Extract FS0** im Installationsmenü, dann steht sie in `CICVER/L6Version.txt`.
`fs0.img` niemals weitergeben, darin sind private Fahrzeugdaten.

## 2. Einbau

1. **Sicherung:** Kopiere den ganzen Inhalt deines CarPlay-Sticks in einen Ordner auf dem PC. Den brauchst du für den Rückweg.
2. Lade [`carplay-hud-v1.1.zip`](../download/carplay-hud-v1.1.zip) herunter und entpacke es. Auf der Seite, die sich öffnet, geht das mit dem
   Pfeil **Download raw file**.
3. Kopiere den Inhalt auf den Stick und lass vorhandene Dateien **überschreiben**. Ersetzt werden `CPL/libcicplay.so` und
   `CPLSET/switches.list`, neu ist `CPLSET/arrows.on`. Alles andere bleibt, auch dein Ordner `MFI`.
4. Auto abstellen, Handy trennen, Navi ganz hochfahren lassen. Dann den Stick in den USB-Anschluss stecken.
5. Kommt das Installationsmenü, wähle **Update CarPlay**. Ohne Menü läuft es von selbst.
6. Warte, bis das Navi neu gestartet ist. Zündung und Stick solange nicht anfassen.

## 3. Läuft es?

- CarPlay verbinden und in Apple Maps eine Route starten. Pfeil, Straße und Entfernung erscheinen im Head-up-Display.
- Die Navigation von BMW darf dabei keine eigene Route haben, denn sie hat Vorrang.
- In der `plugin.log` steht bei Erfolg `cluster arrows ready=1`. Bei `cluster arrows: off` steht der Grund dahinter.

Ohne Route testen: siehe `arrowtest.on` in der [README](../README.md#einschalten).

## 4. Rückweg

**Nur das HUD ausschalten:** Lösche `CPLSET/arrows.on` vom Stick, die `switches.list` bleibt. Stick einstecken,
**Update CarPlay** wählen und danach das Navi von Hand neu starten. CarPlay läuft normal weiter.

**Zurück auf das Original-CarPlay:** Lösche `CPLSET/arrows.on` und kopiere die alte `CPL/libcicplay.so` aus deiner Sicherung
auf den Stick. Dann wie beim Einbau **Update CarPlay** wählen.

**CarPlay ganz entfernen:** Im Installationsmenü **Uninstall CarPlay** wählen oder den Stick `cic_cpl-recovery` aus den
[Releases von bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases) benutzen. Das löscht auch Einstellungen und Kopplung.

**Navi von Hand neu starten:** den Lautstärkeknopf etwa 25 Sekunden gedrückt halten.
