# Android Auto im Head-up-Display / in the head-up display (v1.2)

**Deutsch:** Diese Patches ändern [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto) 1.1.3 von josemalm32. `libcicaa.so`
fragt damit beim Handy die Navigation ab und legt Abbiegung, Straße und Entfernung in den gemeinsamen Speicher `/cicaa_nav`.
Gezeichnet wird vom CarPlay-Teil dieses Projekts. Ohne die Datei `arrows.on` von CarPlay fragt sie nichts ab.

**English:** These patches change [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto) 1.1.3 by josemalm32. With them
`libcicaa.so` asks the phone for its navigation and puts turn, street and distance into the shared memory `/cicaa_nav`. The
CarPlay part of this project does the drawing. Without CarPlay's file `arrows.on` it asks for nothing.

```sh
git clone --recursive https://github.com/josemalm32/bmw-cic-androidauto
cd bmw-cic-androidauto
git checkout 1.1.3
git submodule update --init --recursive
git apply /path/to/androidauto/patches/*.patch
python3 tools/build.py
```

Einbau / Installation: [Deutsch](../docs/EINBAU.md#3-android-auto-im-hud-nur-v12) ·
[English](../docs/INSTALL.md#3-android-auto-in-the-head-up-display-v12-only)

**Stand / status:** nur am PC geprüft, noch in keinem Auto. Only checked on a PC, not in any car yet.

Was Google Maps und Waze wirklich senden, hat [seriyodessit](https://github.com/seriyodessit/bmw-cic-androidauto) in seinem E61
herausgefunden. Sein Code wurde nicht übernommen. What Google Maps and Waze really send was found by seriyodessit in his E61. None
of his code was copied.

**Lizenz / licence:** wie AAPlugin / like AAPlugin: [PolyForm Noncommercial 1.0.0](LICENSE.md), siehe / see [NOTICE.md](NOTICE.md).
Nur nichtkommerziell. Noncommercial use only.
