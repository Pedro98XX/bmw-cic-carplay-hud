# Installation and way back

*[Deutsch](EINBAU.md)*

**CarPlay must already be installed and working.** You need the stick you installed CarPlay with, the one from
[bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases), with your own identity in the `MFI` folder.

**Which file?** Each one is made for exactly one CarPlay version:

| Your CarPlay version | File | Status |
|---|---|---|
| **2026.12.19-pr2** | `carplay-hud-v1.3.zip` | recommended, Android Auto with Google Maps tested in an E60 |
| **2026.12.16** | `carplay-hud-v1.1.zip` | Apple Maps tested on the road in an E60 |

If they do not match, CarPlay says [Unsupported Install](#carplay-says-unsupported-install). Neither file is made for
other versions such as 2026.12.19-pr1.

## 1. Does your car fit?

| HmiMain version | HUD display |
|---|---|
| `B1107-501-1121A` | tested in an E60 with the factory HUD, and in an E70 with v1.2 according to a report |
| `B1107-501-1123B` | the check should pass, **not** tested with a head-up display |
| `B1107-501-1123S` | from v1.2 on, for example F10, F13, F30 with CIC. **Not** tested in a car |
| any other | stays off. The version would have to be added first |

A CIC of the "Asn" variant (for example from the Middle East) has a different navigation program. The head-up display stays off there even
if the HmiMain version fits.

The check in the plugin decides, not this table. The head-up display has to be a factory one.

**How to find your version:** With CarPlay's logging on, it is in `plugin.log`, in the line `meta: on for B1107-501-....`.
The installer copies that file to the `CPLOGS` folder on the stick when you plug it in. Without logging, use **Extract FS0** in
the install menu; the version is then in `CICVER/L6Version.txt`. Never pass on `fs0.img`, it contains private vehicle data.

## 2. Installation

1. **Backup:** copy everything on your CarPlay stick to a folder on your PC. You need it for the way back.
2. Download the file that fits and unpack it: [`carplay-hud-v1.3.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/carplay-hud-v1.3.zip) or
   [`carplay-hud-v1.1.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/releases/download/V1.1/carplay-hud-v1.1.zip).
3. Copy the contents to the stick and let them **overwrite** existing files. This replaces `CPL/libcicplay.so`, with
   v1.3 also `CPL/CPPlugin.so` and `CPL/CPPlugin.xml`, and `CPLSET/switches.list`, and adds `CPLSET/arrows.on`. Everything else stays, including your `MFI` folder.
4. Park the car, disconnect the phone and let the head unit start up completely. Then plug the stick into the USB port.
5. If the install menu comes up, choose **Update CarPlay**. Without the menu it runs by itself.
6. Wait until the head unit has restarted. Leave the ignition and the stick alone until then.

**From v1.2 to v1.3:** the same way, just copy it over the stick you have. The file for Android Auto is the same in v1.3 as in v1.2, so the
Android Auto stick does not have to go into the car again.

**Bar off:** put a file `arrows-bar.off` containing `1` into `CPLSET` on the stick.

**F model:** for the street name in the head-up display, also put a file `street.on` containing `1` into `CPLSET` on the
stick. This has not been tested in any car yet. The E60 does not need it.

## 3. Android Auto in the head-up display (from v1.2 on)

Only needed if you also have Android Auto on the CIC. You need:

- section 2 done with **v1.3**. The CarPlay part does the drawing, you do not need an iPhone for this
- [AAPlugin](https://github.com/josemalm32/bmw-cic-androidauto/releases) in exactly version **1.1.3**, installed and working

How to do it:

1. Back up the contents of your Android Auto stick to your PC.
2. Download [`androidauto-hud-v1.3.zip`](https://github.com/Pedro98XX/bmw-cic-hud-carplay/raw/main/download/androidauto-hud-v1.3.zip) and unpack it.
3. Copy the contents to the **Android Auto stick** and let them overwrite. Only `AAP/libcicaa.so` is replaced.
4. Park the car, disconnect the phone, let the head unit start up completely, plug the stick in and wait until the head unit has
   restarted.
5. Connect the Android phone and start a route in Google Maps or Waze.

To switch off Android Auto's arrows: put a file `aaarrows.off` containing `1` into `CPLSET` on the CarPlay stick and update CarPlay. To
go back completely: copy the old `AAP/libcicaa.so` from your backup to the Android Auto stick and plug it in.

## 4. Does it work?

- Connect CarPlay and start a route in Apple Maps. Arrow, street and distance show up in the head-up display.
- BMW's own navigation must not have an active route, because it has priority.
- On success, `plugin.log` says `cluster arrows ready=1`. After `cluster arrows: off` it gives the reason.

To test without a route, see `arrowtest.on` in the [README](../README.md#switch-it-on).

### CarPlay works, but the head-up display stays dark

1. Start a route in **BMW's navigation**. If its arrows do not show up in the head-up display either, or the navigation is
   greyed out, ours cannot appear: BMW's navigation creates the areas in the display. A retrofitted CIC often lacks the
   activation codes (FSC) for it.
2. `plugin.log` then says `BMW's areas kind=1 connected=0` with nothing but zeros, and `areas were not found`. In a car that
   fits it says `connected=1`, followed by the numbers of the areas.
3. If BMW's arrows show up but ours do not: with v1.1 and v1.2, wait 3 minutes after the start before you plug in the phone. v1.3 goes on
   looking by itself.

### CarPlay says "Unsupported Install"

The CarPlay version on your CIC and `CPL/libcicplay.so` from this project do not match. Take the file that belongs to
your CarPlay version, see the table at the top. Or go back to the tested version:

1. Copy the complete CarPlay **2026.12.16** from the [bmw-cic-mmi releases](https://github.com/wdijahah/bmw-cic-mmi/releases) to the
   stick, together with your own `MFI` folder.
2. Install it and check that CarPlay connects normally.
3. Then copy the contents of `carplay-hud-v1.1.zip` to the same stick and install again.

If you want to keep your CarPlay version, go back to its own `CPL/libcicplay.so` as described under
[Way back](#5-way-back). CarPlay then works as before, without the head-up display.

## 5. Way back

**Switch off the HUD only:** delete `CPLSET/arrows.on` from the stick and keep `switches.list`. Plug the stick in, choose
**Update CarPlay**, then restart the head unit by hand. CarPlay goes on working as usual.

**Back to the original CarPlay:** delete `CPLSET/arrows.on` and copy the old `CPL/libcicplay.so` from your backup to the stick,
with v1.3 also the old `CPL/CPPlugin.so` and `CPL/CPPlugin.xml`.
Then choose **Update CarPlay** as for the installation.

**Remove CarPlay completely:** choose **Uninstall CarPlay** in the install menu, or use the `cic_cpl-recovery` stick from the
[bmw-cic-mmi releases](https://github.com/wdijahah/bmw-cic-mmi/releases). This also deletes settings and pairing.

**Restart the head unit by hand:** hold the volume knob for about 25 seconds.
