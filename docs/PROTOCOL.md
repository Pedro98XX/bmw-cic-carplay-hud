# How the head-up display of the E60 is addressed

*[Deutsch](PROTOKOLL.md)*

All values come from **one** E60 LCI with CIC HIGH, HmiMain `B1107-501-1121A`. The address and the area numbers may differ
in other cars, so the plugin reads them at run time instead of using fixed values.

## Device

| | Value |
|---|---|
| FBlock | `0x82` (HUDTerminal), instance 0 |
| Device address on the MOST ring | `0x0102` |
| Renderer in BMW's navigation | kind 1 (F11 instrument cluster: kind 2) |
| Drawing area for the arrow | 126 × 126 points |

## Areas

| Number | Content |
|---|---|
| 1 | Frame |
| 2 | Street |
| 3 | Distance and its unit in one text |
| 4, 5 | Arrow, two areas used in turn |
| 6 | Bar (used from v1.3 on) |

Unlike the F11, there is no separate area for the unit and no second frame. The areas are visible even without an active
BMW route.

## Message

A 12-byte head, then the data. Numbers are big-endian.

```
length(2) | 02 | subtype | device(2) | 82 | instance | function(2) | 06 | flags | area(2) | data
```

Subtype and flags are 1. With another subtype, the gateway of BMW's navigation replaces the area number with one of its own.

| Function | Data | Effect |
|---|---|---|
| `204` | `00` or `01` | area off / on |
| `20E` | new area (2) | show it in place of the old one |
| `210` | `00`, text in UTF-16BE, `0000` | set the text |
| `21B` | colour | colour of the next polygons |
| `227` | value (4), `02` | bar, value 0 to 255 |
| `21D` | number (2), `03`, n, n × (x, y) | filled convex polygon |
| `220` | – | clear the area |

## The street area

- Lines are wrapped at spaces only.
- A word wider than the line is cut off at the edge. There is room for about 13 capital letters.
- The plugin therefore lays the name out on two lines itself. The letter widths are estimates.

## Why from inside HmiMain?

Experiments with a separate program that wrote directly to the channel of BMW's navigation restarted the head unit:

1. When a program disconnects from the channel, the navigation closes the whole channel.
2. Even without disconnecting, the CIC restarted right after the first text was shown. The likely but unproven cause:
   HmiMain receives the HUD's answer and does not know the function.

Like the F11 project, the plugin therefore sends through HmiMain's own channel and catches the answers. Please do not
repeat this with your own sender programs in a car.

## Data from the iPhone

Apple Maps sends the iAP2 messages `0x5201` (state, distance, next maneuver) and `0x5202` (maneuvers with kind, street and
angle). In the recordings, `0x5201` came about once a second, even at standstill. The longest gap during guidance was
4 seconds.

## Data from the Android phone (from v1.2 on)

On the navigation channel, Google Maps and Waze send the status (`0x8003`), the next turn (`0x8004`) and then the distance to
it (`0x8005`). From logs of an E61, found by [seriyodessit](https://github.com/seriyodessit/bmw-cic-androidauto):

- The distance comes up to 2 seconds after the new turn. Until then we show none instead of the old one.
- At a roundabout, the side is the direction around it, not the side of the exit.
- "Straight on" with a different angle contradicts itself and gets no arrow.
- Waze can be silent for up to a minute.

`libcicaa.so` puts the data into the shared memory `/cicaa_nav`, `libcicplay.so` reads it there and draws.
