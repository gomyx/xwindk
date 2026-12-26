# xwindk

Clock page CLK2612262030A, published 2026-12-26 20:30 UTC.

At thirty degrees off the nose, half of the wind is trying to push you sideways.

`xwindk` answers one question from the command line: the crosswind component on a runway or a sailing line. Python 3 is the only requirement.

## As a module

`calc` in `xwindk.py` returns the bare number, so other code can use it:

```python
>>> from xwindk import calc
>>> calc(15.0, 45.0)
10.6
```

## About the numbers

The angle is between the wind direction and the heading. Gusts should be worked separately, and this is not a flight planning tool.

## Errors

Expect a single line of output from `xwindk`. It touches no files and stays offline. Missing or extra inputs end with a usage message, and non numeric text fails with ValueError.

## Usage

Try `xwindk` with a typical set of inputs:

```sh
python3 xwindk.py 15 45
```

`xwindk` prints:

```
10.6 knots across
```

Inputs for `xwindk` are positional: wind_kt, angle_deg.

## Terminal session

The `xwindk` grid again, as commands you can paste.

```console
$ python3 xwindk.py 5 10
0.9 knots across
$ python3 xwindk.py 5 30
2.5 knots across
$ python3 xwindk.py 5 45
3.5 knots across
$ python3 xwindk.py 5 60
4.3 knots across
$ python3 xwindk.py 5 90
5.0 knots across
$ python3 xwindk.py 10 10
1.7 knots across
$ python3 xwindk.py 10 30
5.0 knots across
$ python3 xwindk.py 10 45
7.1 knots across
$ python3 xwindk.py 10 60
8.7 knots across
$ python3 xwindk.py 10 90
10.0 knots across
$ python3 xwindk.py 15 10
2.6 knots across
$ python3 xwindk.py 15 30
7.5 knots across
$ python3 xwindk.py 15 45
10.6 knots across
$ python3 xwindk.py 15 60
13.0 knots across
$ python3 xwindk.py 15 90
15.0 knots across
$ python3 xwindk.py 22 10
3.8 knots across
$ python3 xwindk.py 22 30
11.0 knots across
$ python3 xwindk.py 22 45
15.6 knots across
$ python3 xwindk.py 22 60
19.1 knots across
$ python3 xwindk.py 22 90
22.0 knots across
$ python3 xwindk.py 30 10
5.2 knots across
$ python3 xwindk.py 30 30
15.0 knots across
$ python3 xwindk.py 30 45
21.2 knots across
$ python3 xwindk.py 30 60
26.0 knots across
$ python3 xwindk.py 30 90
30.0 knots across
```

## Source

All of `xwindk.py`, ready to copy:

```python
#!/usr/bin/env python3
"""xwindk: crosswind component on a runway or a sailing line."""
import sys
from math import radians, sin


def calc(wind_kt, angle_deg):
    """xwindk takes wind_kt, angle_deg."""
    return round(abs(wind_kt*sin(radians(angle_deg))), 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: xwindk.py wind_kt angle_deg")
    xwindk_in = [float(x) for x in sys.argv[1:]]
    print(calc(*xwindk_in), "knots across")
```
## Examples

A grid of answers produced by running `xwindk`.

| wind_kt | angle_deg | xwindk says |
|---|---|---|
| 5 | 10 | 0.9 knots across |
| 5 | 30 | 2.5 knots across |
| 5 | 45 | 3.5 knots across |
| 5 | 60 | 4.3 knots across |
| 5 | 90 | 5.0 knots across |
| 10 | 10 | 1.7 knots across |
| 10 | 30 | 5.0 knots across |
| 10 | 45 | 7.1 knots across |
| 10 | 60 | 8.7 knots across |
| 10 | 90 | 10.0 knots across |
| 15 | 10 | 2.6 knots across |
| 15 | 30 | 7.5 knots across |
| 15 | 45 | 10.6 knots across |
| 15 | 60 | 13.0 knots across |
| 15 | 90 | 15.0 knots across |
| 22 | 10 | 3.8 knots across |
| 22 | 30 | 11.0 knots across |
| 22 | 45 | 15.6 knots across |
| 22 | 60 | 19.1 knots across |
| 22 | 90 | 22.0 knots across |
| 30 | 10 | 5.2 knots across |
| 30 | 30 | 15.0 knots across |
| 30 | 45 | 21.2 knots across |
| 30 | 60 | 26.0 knots across |
| 30 | 90 | 30.0 knots across |

