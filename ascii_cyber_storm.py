#!/usr/bin/env python3
"""Cyberpunk Neon Rain Skyline with Fractal Lightning Bolts in pure ASCII Python."""
import math
import os
import random
import sys
import time


def render_frame(t: float, cols: int = 78, rows: int = 32) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    # Rain streaks
    tick = int(t * 18)
    for r in range(rows):
        for c in range(cols):
            if (c * 13 + r * 7 - tick) % 29 == 0:
                grid[r][c] = "/"
                colors[r][c] = "\x1b[36m"

    # Fractal lightning flash every 2.2s
    ph = t % 2.2
    if ph < 0.35:
        rng = random.Random(int(t // 2.2) + 99)
        lx = rng.randint(18, cols - 18)
        for ry in range(1, 22):
            lx = max(2, min(cols - 3, lx + rng.choice([-1, 0, 1])))
            grid[ry][lx] = "#"
            colors[ry][lx] = "\x1b[97m" if ph < 0.14 else "\x1b[96m"

    # Neon skyline towers
    towers = [(4, 14, 16), (16, 28, 12), (30, 42, 18), (44, 58, 10), (60, 74, 15)]
    for x0, x1, top in towers:
        for r in range(top, rows):
            for c in range(x0, x1):
                grid[r][c] = "#"
                colors[r][c] = "\x1b[38;5;235m"
                if r > top + 1 and r % 2 == 0 and (c - x0) % 3 == 1:
                    if (c * 7 + r * 3) % 5 != 0:
                        grid[r][c] = "*"
                        colors[r][c] = "\x1b[95m" if (c + r) % 4 == 0 else "\x1b[96m"
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(0.1)) > 400
        print("STORM_TEST_OK")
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
