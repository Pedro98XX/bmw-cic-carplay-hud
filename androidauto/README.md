# Android Auto im Head-up-Display / in the head-up display (v1.2 to v1.5)

**Deutsch:** Diese Patches ändern [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto) 1.1.3 von josemalm32. `libcicaa.so`
fragt damit beim Handy die Navigation ab und legt Abbiegung, Straße und Entfernung in den gemeinsamen Speicher `/cicaa_nav`.
Gezeichnet wird vom CarPlay-Teil dieses Projekts. Ohne die Datei `arrows.on` von CarPlay fragt sie nichts ab.

**English:** These patches change [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto) 1.1.3 by josemalm32. With them
`libcicaa.so` asks the phone for its navigation and puts turn, street and distance into the shared memory `/cicaa_nav`. The
CarPlay part of this project does the drawing. Without CarPlay's file `arrows.on` it asks for nothing.

**v1.4** (`androidauto-hud-only`) bringt dieselbe `libcicaa.so` mit und zeichnet ohne CarPlay. **v1.4** contains the same `libcicaa.so` and
draws without CarPlay.

```sh
git clone --recursive https://github.com/josemalm32/bmw-cic-androidauto
cd bmw-cic-androidauto
git checkout 1.1.3
git submodule update --init --recursive
git apply /path/to/androidauto/patches/*.patch
python3 tools/build.py
```

Einbau / Installation: [Deutsch](../docs/EINBAU.md#3-android-auto-im-hud-ab-v12) ·
[English](../docs/INSTALL.md#3-android-auto-in-the-head-up-display-from-v12-on)

**Stand / status:** Die Pfeile laufen in einem E60 und laut [Rückmeldung](https://github.com/Pedro98XX/bmw-cic-hud-carplay/issues/1) in einem E70 mit
Yandex Navigator. v1.2 und v1.3 enthalten dieselbe `libcicaa.so`. The arrows work in an E60 and, according to a report, in an E70 with
Yandex Navigator. v1.2 and v1.3 contain the same `libcicaa.so`.

Was Google Maps und Waze wirklich senden, hat [seriyodessit](https://github.com/seriyodessit/bmw-cic-androidauto) in seinem E61
herausgefunden. Sein Code wurde nicht übernommen. What Google Maps and Waze really send was found by seriyodessit in his E61. None
of his code was copied.

**`cicaalive/` (v1.5):** Ein Patch für `cpl/src/dsp/cicaalive` in bmw-cic-mmi, das aus AAPlugin stammt. Das Bild von CarPlay holt damit schneller auf. A
patch for `cpl/src/dsp/cicaalive` in bmw-cic-mmi, which comes from AAPlugin. With it CarPlay's picture catches up sooner. It is not for AAPlugin itself.

**Lizenz / licence:** wie AAPlugin / like AAPlugin: [PolyForm Noncommercial 1.0.0](LICENSE.md), siehe / see [NOTICE.md](NOTICE.md).
Nur nichtkommerziell. Noncommercial use only.
