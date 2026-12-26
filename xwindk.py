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
