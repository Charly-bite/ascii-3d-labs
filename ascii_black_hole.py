#!/usr/bin/env python3
"""3D Relativistic Gravitational-Lensed Black Hole in ASCII — pure Python stdlib."""
import math, os, sys, time

W, H = 78, 34
RAMP = " .:-=+*#%@"


def color_for(val: float) -> str:
    if val > 1.05:
        return "1;97"
    if val > 0.72:
        return "1;93"
    if val > 0.42:
        return "38;5;208"
    return "38;5;160"


def render(t: float) -> str:
    rows = []
    tilt = 0.14
    ct, st = math.cos(tilt), math.sin(tilt)
    for row in range(H):
        y = (row - H / 2.0) / (H / 2.0) * 1.15
        line = []
        for col in range(W):
            x = (col - W / 2.0) / (W / 2.0)
            r = math.hypot(x, y) + 1e-6
            th = math.atan2(y, x)
            ring = math.exp(-((r - 0.27) / 0.028) ** 2) * 1.25
            xd = x * ct - y * st
            yd = (x * st + y * ct) * 4.2
            rd = math.hypot(xd, yd) + 1e-6
            ad = math.atan2(yd, xd)
            swirl = 0.62 + 0.38 * math.sin(ad * 4.0 - t * (2.4 / (rd ** 0.7 + 0.25)) + rd * 13.0)
            disk = math.exp(-((rd - 0.52) / 0.33) ** 2) * (1.0 if rd > 0.23 else 0.0) * swirl
            halo = math.exp(-((r - 0.36) / 0.09) ** 2) * (0.45 + 0.55 * abs(math.sin(th))) * 0.9
            doppler = 0.72 + 0.42 * (-x / (r + 0.25))
            front = yd > 0.04 and abs(yd) < 0.42 and rd > 0.22
            val = 0.0 if (r < 0.25 and not front) else (ring + max(disk * 1.15, halo)) * doppler
            if val < 0.16:
                line.append(" ")
            else:
                ch = RAMP[min(len(RAMP) - 1, max(1, int(val / 1.45 * (len(RAMP) - 1))))]
                line.append(f"\033[{color_for(val)}m{ch}\033[0m")
        rows.append("".join(line))
    return "\n".join(rows)


if __name__ == "__main__":
    os.system("")
    if "--test" in sys.argv:
        out = render(1.0)
        assert "@" in out or "#" in out
        print("BH_TEST_OK")
        sys.exit(0)
    try:
        t0 = time.time()
        while True:
            sys.stdout.write("\033[H\033[2J" + render(time.time() - t0) + "\n  @carlos_veces | Ctrl+C para salir\n")
            sys.stdout.flush()
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
