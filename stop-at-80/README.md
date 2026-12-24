# Stop at 80

Add one voltage relay to a stock scooter charger, and it stops near 80% every night. The full guide with photos is at [builds.rathan.me/stop-at-80](https://builds.rathan.me/stop-at-80/). This page is the short version for next time.

![Finished charger](../site/stop-at-80/img/01-finished.webp)

> Modifying a lithium battery charger is at your own risk and can void warranties. Work with the wall and scooter unplugged, cut only the low-voltage output cord, and never open the charger brick.

**Fits:** a 13-cell (46.8 V) pack with a 54.6 V, 1.5 A charger, such as the NAVEE GT3. Other voltages need different numbers.

## Wiring

![Wiring](../site/stop-at-80/img/sheet-1-wiring.svg)

| Module terminal | Goes to |
|---|---|
| Power+ | charger + |
| Volt+ | charger + (keep it on the charger side) |
| COM | charger + |
| GND | charger −, which also runs straight to scooter − |
| NC | scooter + |
| NO | nothing |

## Settings

![Terminals and settings](../site/stop-at-80/img/sheet-2-terminals-and-settings.svg)

| Screen | Value |
|---|---|
| Upper limit | 52.4 (starting point, tune by 0.2 V) |
| Lower limit | 45.0 |
| Correction | meter − display |
| Display off | d-0 |
| Mode | ON H |

For a full charge before a long ride, set the upper limit to 56.0, then put it back.

## Test

1. No scooter, wall plugged in: the relay clicks on and stays on.
2. Everything unplugged: continuity from charger + to scooter +.
3. Scooter, then wall: red charger light, display drops to battery voltage.
4. While charging, set the upper limit 1 V below the reading. It should click once, jump to about 54.7 V and hold for five minutes.
5. Set the upper limit back to 52.4.

## Use

- **Start:** scooter, then wall.
- **Stop:** wall, then scooter.
- **Wall went in first?** It trips and won't charge. Unplug both, wait for the display to go dark, start again.

## How it stays off

![How it holds](../site/stop-at-80/img/sheet-3-how-it-holds.svg)

## Adapting the voltage

Starting point: cells in series × 3.98 V, plus about 0.65 V for the rise while charging. For 13 cells that is 52.4 V. This assumes NMC-type cells charged to 4.2 V, at a gentle current. It doesn't apply to LFP. Keep the charger's voltage inside the module's supply range.

## Files

- [`parts.csv`](parts.csv): parts list
- [`src/drawings.py`](src/drawings.py): draws the three sheets (Python, no dependencies)
- [All drawings as a PDF](../site/stop-at-80/stop-at-80-drawings.pdf)
