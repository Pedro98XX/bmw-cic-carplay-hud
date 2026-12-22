# Test der Straßennamen

Läuft am PC, ohne Auto. Der Test braucht `hud_arrow.h` aus dem gepatchten Quellcode.

```sh
g++ -fsigned-char -I bmw-cic-mmi/cpl/src/plugin -o road_layout_test road_layout_test.cpp
./road_layout_test x < names.txt
```

Erwartet: `Fehler 0`. Ohne das `x` wird jeder Name mit seiner Aufteilung ausgegeben. `@30` davor steht für die
Manöverart 30, also die dritte Ausfahrt im Kreisverkehr.
