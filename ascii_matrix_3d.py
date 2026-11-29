#!/usr/bin/env python3
"""3-Layer Parallax Matrix Digital Rain in pure Python terminal (zero deps)."""
import os
import random
import sys
import time

CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ#$%&*+=-"


def render_frame(drops, t: float, cols: int = 76, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    for x, (y0, spd, length, layer) in enumerate(drops):
        head = int((y0 + t * spd) % (rows + length))
        for s in range(length):
            y = head - s
            if 0 <= y < rows:
                ch = CHARS[(x * 31 + y * 17 + int(t * 9)) % len(CHARS)]
                grid[y][x] = ch
                if s == 0:
                    colors[y][x] = "\x1b[97m"
                elif s < 4 and layer == 2:
                    colors[y][x] = "\x1b[92m"
                else:
                    colors[y][x] = "\x1b[32m"
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    rng = random.Random(1337)
    drops = [(rng.uniform(0, 40), rng.uniform(7, 22), rng.randint(8, 18), rng.randint(0, 2)) for _ in range(76)]
    if "--test" in sys.argv:
        assert len(render_frame(drops, 2.0)) > 400
        print("MATRIX_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    t0 = time.time()
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(drops, time.time() - t0))
            sys.stdout.flush()
            time.sleep(1 / 24)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
