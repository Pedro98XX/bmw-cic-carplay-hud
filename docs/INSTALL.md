# Installation and way back

*[Deutsch](EINBAU.md)*

**CarPlay must already be installed and working.** You need the stick you installed CarPlay with, the one from
[bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi/releases), version **2026.12.16**. Your `MFI` folder with your own identity is already on it.

v1.1 is made for exactly this CarPlay version. With a **2026.12.19 pre-release** it does not work, CarPlay then says
[Unsupported Install](#carplay-says-unsupported-install).

## 1. Does your car fit?

| HmiMain version | HUD display |
|---|---|
| `B1107-501-1121A` | tested in an E60 with the factory HUD |
| `B1107-501-1123B` | the check should pass, **not** tested with a head-up display |
| any other | stays off. The version would have to be added first |

The check in the plugin decides, not this table. The head-up display has to be a factory one.

**How to find your version:** With CarPlay's logging on, it is in `plugin.log`, in the line `meta: on for B1107-501-....`.
The installer copies that file to the `CPLOGS` folder on the stick when you plug it in. Without logging, use **Extract FS0** in
the install menu; the version is then in `CICVER/L6Version.txt`. Never pass on `fs0.img`, it contains private vehicle data.

## 2. Installation

1. **Backup:** copy everything on your CarPlay stick to a folder on your PC. You need it for the way back.
2. Download [`carplay-hud-v1.1.zip`](https://github.com/Pedro98XX/bmw-cic-carplay-hud/releases/download/V1.1/carplay-hud-v1.1.zip) and unpack it.
3. Copy the contents to the stick and let them **overwrite** existing files. This replaces `CPL/libcicplay.so` and
   `CPLSET/switches.list` and adds `CPLSET/arrows.on`. Everything else stays, including your `MFI` folder.
4. Park the car, disconnect the phone and let the head unit start up completely. Then plug the stick into the USB port.
5. If the install menu comes up, choose **Update CarPlay**. Without the menu it runs by itself.
6. Wait until the head unit has restarted. Leave the ignition and the stick alone until then.

## 3. Does it work?

- Connect CarPlay and start a route in Apple Maps. Arrow, street and distance show up in the head-up display.
- BMW's own navigation must not have an active route, because it has priority.
- On success, `plugin.log` says `cluster arrows ready=1`. After `cluster arrows: off` it gives the reason.

To test without a route, see `arrowtest.on` in the [README](../README.md#switch-it-on).

### CarPlay says "Unsupported Install"

The CarPlay version on your CIC and `CPL/libcicplay.so` from this project do not match, for example because a 2026.12.19
pre-release is installed. To fix it:

1. Copy the complete CarPlay **2026.12.16** from the [bmw-cic-mmi releases](https://github.com/wdijahah/bmw-cic-mmi/releases) to the
   stick, together with your own `MFI` folder.
2. Install it and check that CarPlay connects normally.
3. Then copy the contents of `carplay-hud-v1.1.zip` to the same stick and install again.

If you want to keep your CarPlay version, go back to its own `CPL/libcicplay.so` as described under
[Way back](#4-way-back). CarPlay then works as before, without the head-up display.

## 4. Way back

**Switch off the HUD only:** delete `CPLSET/arrows.on` from the stick and keep `switches.list`. Plug the stick in, choose
**Update CarPlay**, then restart the head unit by hand. CarPlay goes on working as usual.

**Back to the original CarPlay:** delete `CPLSET/arrows.on` and copy the old `CPL/libcicplay.so` from your backup to the stick.
Then choose **Update CarPlay** as for the installation.

**Remove CarPlay completely:** choose **Uninstall CarPlay** in the install menu, or use the `cic_cpl-recovery` stick from the
[bmw-cic-mmi releases](https://github.com/wdijahah/bmw-cic-mmi/releases). This also deletes settings and pairing.

**Restart the head unit by hand:** hold the volume knob for about 25 seconds.
