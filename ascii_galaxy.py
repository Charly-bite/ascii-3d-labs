#!/usr/bin/env python3
"""3D Logarithmic Spiral Galaxy in pure ASCII Python (no 3D engine, zero deps)."""
import math
import os
import random
import sys
import time


def build_stars(n: int = 900, seed: int = 42):
    rng = random.Random(seed)
    stars = []
    for i in range(n):
        arm = i % 3
        u = rng.random() ** 0.75
        r = 0.8 + u * 16.0
        angle = arm * (math.tau / 3.0) + r * 0.42 + rng.gauss(0, 0.28 + 0.12 * u)
        y = rng.gauss(0, 0.55 * math.exp(-r / 7.5))
        if r < 3.4:
            col, ch = "\x1b[93m", "@" if r < 1.8 else "*"
        elif i % 5 == 0:
            col, ch = "\x1b[95m", "+"
        elif i % 3 == 0:
            col, ch = "\x1b[96m", "*"
        else:
            col, ch = "\x1b[97m", "."
        stars.append((r * math.cos(angle), y, r * math.sin(angle), ch, col))
    return stars


def render_frame(stars, t: float, cols: int = 78, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2
    rot_y = t * 0.55
    tilt = 0.72 + 0.16 * math.sin(t * 0.4)
    cy_r, sy_r = math.cos(rot_y), math.sin(rot_y)
    ct, st = math.cos(tilt), math.sin(tilt)

    for x0, y0, z0, ch, col in stars:
        x1 = x0 * cy_r - z0 * sy_r
        z1 = x0 * sy_r + z0 * cy_r
        y2 = y0 * ct - z1 * st
        z2 = y0 * st + z1 * ct
        persp = 28.0 / (z2 + 28.0)
        sx = int(cx + x1 * persp * 2.1)
        sy = int(cy + y2 * persp * 1.05)
        if 0 <= sx < cols and 0 <= sy < rows and z2 > zbuf[sy][sx]:
            zbuf[sy][sx] = z2
            grid[sy][sx] = ch
            colors[sy][sx] = col

    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    stars = build_stars()
    if "--test" in sys.argv:
        assert len(render_frame(stars, 1.0)) > 500
        print("GALAXY_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    t0 = time.time()
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(stars, time.time() - t0))
            sys.stdout.flush()
            time.sleep(1 / 24)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
