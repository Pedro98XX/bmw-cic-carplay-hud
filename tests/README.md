# Test der Straßennamen

Läuft am PC, ohne Auto. Der Test braucht `hud_arrow.h` aus dem gepatchten Quellcode.

```sh
g++ -fsigned-char -I bmw-cic-mmi/cpl/src/plugin -o road_layout_test road_layout_test.cpp
./road_layout_test x < names.txt
```

Erwartet: `Fehler 0`. Ohne das `x` wird jeder Name mit seiner Aufteilung ausgegeben. `@30` davor steht für die
Manöverart 30, also die dritte Ausfahrt im Kreisverkehr.

---

# Street name test (English)

Runs on a PC, no car needed. It needs `hud_arrow.h` from the patched source; the commands are the same as above.

Expected output: `Fehler 0` (0 errors). Without the `x`, every name is printed with its two lines. `@30` in front of a name
means maneuver kind 30, the third exit of a roundabout.
