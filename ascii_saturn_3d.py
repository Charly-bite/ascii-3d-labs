#!/usr/bin/env python3
"""3D Ringed Saturn with Cassini Division & Z-Buffer Occlusion in pure ASCII Python."""
import math
import os
import sys
import time

SHADE = " .:-=+*#%@"


def render_frame(t: float, cols: int = 78, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2
    tilt = 0.42 + 0.10 * math.sin(t * 0.5)
    roll = -0.26
    ct, st, cr, sr = math.cos(tilt), math.sin(tilt), math.cos(roll), math.sin(roll)

    def plot(x, y, z, ch, col):
        y1, z1 = y * ct - z * st, y * st + z * ct
        x2, y2 = x * cr - y1 * sr, x * sr + y1 * cr
        sx, sy = int(cx + x2 * 2.0), int(cy + y2)
        if 0 <= sx < cols and 0 <= sy < rows and z1 > zbuf[sy][sx]:
            zbuf[sy][sx] = z1
            grid[sy][sx] = ch
            colors[sy][sx] = col

    # Planet sphere
    R = 8.2
    for ui in range(28):
        lat = -math.pi / 2 + ui / 27.0 * math.pi
        for vi in range(56):
            lon = vi / 56.0 * math.tau + t * 0.6
            x, y, z = R * math.cos(lat) * math.cos(lon), R * math.sin(lat), R * math.cos(lat) * math.sin(lon)
            lum = max(0.08, (x * 0.55 - y * 0.35 + z * 0.75) / R)
            ch = SHADE[min(len(SHADE) - 1, int(lum * len(SHADE)))]
            col = "\x1b[93m" if abs(math.sin(lat * 4.5)) > 0.35 else "\x1b[33m"
            plot(x, y, z, ch, col)

    # Rings with Cassini division gap
    for ri in range(18):
        rr = 11.2 + ri * 0.48
        if 15.0 <= rr <= 16.0:
            continue
        for vi in range(88):
            ang = vi / 88.0 * math.tau - t * 0.35
            x, z = rr * math.cos(ang), rr * math.sin(ang)
            ch = "=" if rr < 15.0 else ":"
            col = "\x1b[97m" if rr < 14.2 else "\x1b[96m"
            plot(x, 0.0, z, ch, col)

    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("SATURN_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    t0 = time.time()
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(time.time() - t0))
            sys.stdout.flush()
            time.sleep(1 / 24)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
