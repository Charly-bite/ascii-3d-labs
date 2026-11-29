#!/usr/bin/env python3
"""Blade-Runner Cyberpunk Skyline v2: 3-layer depth, flying traffic, neon bay reflections & fractal lightning."""
import math
import os
import random
import sys
import time


def render_frame(t: float, cols: int = 84, rows: int = 34) -> str:
    water_y = 25
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]

    # Lightning flash state every 1.8s
    ph = t % 1.8
    flash = ph < 0.34
    rng = random.Random(int(t // 1.8) + 2049)
    bolt_x = rng.randint(16, cols - 16)

    # Far skyline + midground towers + neon crowns
    for x0, x1, top in [(0, 14, 11), (18, 34, 8), (38, 56, 10), (60, 84, 9)]:
        for r in range(top, water_y):
            for c in range(x0, x1):
                grid[r][c], colors[r][c] = "#", "\x1b[38;5;236m"

    if flash:
        lx = bolt_x
        for ry in range(1, water_y - 3):
            lx = max(2, min(cols - 3, lx + rng.choice([-1, 0, 1])))
            grid[ry][lx], colors[ry][lx] = "@", "\x1b[97m" if ph < 0.14 else "\x1b[96m"

    for x0, x1, top, col_bar in [(4, 16, 15, "\x1b[96m"), (18, 32, 11, "\x1b[95m"), (34, 50, 9, "\x1b[96m"), (52, 66, 13, "\x1b[93m"), (68, 80, 12, "\x1b[95m")]:
        for r in range(top, water_y):
            for c in range(x0, x1):
                grid[r][c], colors[r][c] = "#", "\x1b[38;5;234m"
                if r == top + 1:
                    grid[r][c], colors[r][c] = "=", col_bar
                elif r > top + 2 and r % 2 == 0 and (c - x0) % 2 == 1 and (c * 7 + r * 3) % 4 != 0:
                    grid[r][c], colors[r][c] = "*", "\x1b[96m" if (c + r) % 3 else "\x1b[95m"

    # Flying cyberpunk traffic streaks
    for cy, spd, d_c, col_c in [(14, 24, 1, "\x1b[93m"), (18, 19, -1, "\x1b[96m"), (21, 28, 1, "\x1b[95m")]:
        cx = int((t * spd * d_c) % cols)
        for tr in range(4):
            tx = (cx - d_c * tr) % cols
            grid[cy][tx], colors[cy][tx] = "@" if tr == 0 else "-", col_c

    # Slanting rain
    tick = int(t * 20)
    for r in range(water_y):
        for c in range(cols):
            if grid[r][c] == " " and (c * 17 + r * 5 - tick) % 21 == 0:
                grid[r][c], colors[r][c] = "/", "\x1b[96m" if flash else "\x1b[36m"

    # Wet bay reflection below water_y
    for c in range(cols):
        grid[water_y][c], colors[water_y][c] = "=", "\x1b[96m"
    for r in range(water_y + 1, rows):
        src_r = max(2, water_y - 1 - (r - water_y) * 2)
        for c in range(cols):
            sc = max(0, min(cols - 1, c + int(math.sin(c * 0.4 + t * 4.0 + r) * 1.4)))
            if colors[src_r][sc] in ("\x1b[96m", "\x1b[95m", "\x1b[93m", "\x1b[97m"):
                grid[r][c], colors[r][c] = "~", colors[src_r][sc]

    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(0.1)) > 500
        print("STORM_V2_TEST_OK")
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
