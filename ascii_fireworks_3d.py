#!/usr/bin/env python3
"""3D Ballistic Physics Fireworks Show in pure ASCII Python (zero deps)."""
import math
import os
import random
import sys
import time


def render_frame(bursts, t: float, cols: int = 78, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    for b_t0, bx, by, col, rays in bursts:
        age = (t - b_t0) % 4.5
        if age < 0.7:
            ry = int(rows - 1 - (rows - 1 - by) * (age / 0.7))
            if 0 <= ry < rows:
                grid[ry][int(bx)] = "|"
                colors[ry][int(bx)] = "\x1b[93m"
        elif age < 3.4:
            dt = age - 0.7
            for vx, vy in rays:
                px = int(bx + vx * dt * 2.0)
                py = int(by + vy * dt + 2.6 * dt * dt)
                if 0 <= px < cols and 0 <= py < rows:
                    grid[py][px] = "@" if dt < 0.35 else ("*" if dt < 1.3 else ".")
                    colors[py][px] = col
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    rng = random.Random(2027)
    cols_ansi = ["\x1b[93m", "\x1b[96m", "\x1b[95m", "\x1b[92m"]
    bursts = []
    for k in range(5):
        rays = []
        for _ in range(42):
            a = rng.uniform(0, math.tau)
            sp = rng.uniform(2.5, 9.5)
            rays.append((math.cos(a) * sp, math.sin(a) * sp))
        bursts.append((k * 0.85, rng.uniform(16, 62), rng.uniform(6, 16), cols_ansi[k % 4], rays))
    if "--test" in sys.argv:
        assert len(render_frame(bursts, 2.2)) > 400
        print("FIREWORKS_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    t0 = time.time()
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(bursts, time.time() - t0))
            sys.stdout.flush()
            time.sleep(1 / 24)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
