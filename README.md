# Medium reservoir controller

MicroPython firmware for the on-deck reservoir stations of the high-throughput PACE setup on a
Hamilton STAR. Each station holds five reservoirs (medium, arabinose, bleach, water, waste), each
with two non-contact liquid-level sensors (DFRobot SEN0485), a low and a high one. A Raspberry
Pi Pico reads the sensors and switches peristaltic pumps (Kamoer NKP) that fill reservoirs from
carboys or empty them to waste. The stations run on their own; the robot protocol only uses the
liquid they keep topped up.

3D-printed parts and circuit boards: <https://github.com/GibsonAssembly/Media-and-Wash-Station>.
Robot protocol: <https://github.com/Schwank-Lab/pam-specific-evolution-controller>.

## What each reservoir does

`pico/medium_controller.py` checks every reservoir twice a second, according to its mode:

| Mode | Pump runs while |
|---|---|
| `MODE_MED` | the high sensor sees no liquid: keeps the reservoir full |
| `MODE_WASTE` | either sensor sees liquid: keeps the reservoir empty |
| `MODE_DRAIN` | the first 20 s of every hour: periodic emptying, e.g. of bleach and water so they are refilled fresh |
| `MODE_ON` / `MODE_OFF` | always / never |

## Programs

Copy `pico/medium_controller.py` and one of the programs below onto the Pico as `main.py`
(e.g. with Thonny or `mpremote`); it starts on power-up.

| Program | Setup |
|---|---|
| `pico/motors_top.py` | Top controller: LB, bleach, water and arabinose kept full, waste kept empty |
| `pico/motors_bottom.py` | Bottom controller: waste kept empty, bleach and water drained hourly, LB and arabinose pumps always on |
| `pico/main.py` | A single controller for all five reservoirs |

Pin numbers (sensor low, sensor high, pump) are set at the top of each program. The sensors
read 0 when they detect liquid.

`blink/main.py` and `samples/MediaReservoir_v1.py` are bench checks: the first blinks the
on-board LED and two outputs, the second prints the sensor readings.

## License

MIT
