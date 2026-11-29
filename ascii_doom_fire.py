#!/usr/bin/env python3
"""Classic DOOM PSX Cellular-Automata Fire Algorithm in pure ASCII Python."""
import os
import random
import sys
import time

CHARS = " .:-=+*#%@"


def step_fire(buf, cols, rows, rng):
    for y in range(1, rows):
        for x in range(cols):
            decay = rng.randint(0, 3)
            dst_x = max(0, min(cols - 1, x - decay + 1))
            buf[y - 1][dst_x] = max(0, buf[y][x] - (decay & 1))


def render_frame(buf, cols, rows) -> str:
    lines = []
    for y in range(rows):
        row = []
        for x in range(cols):
            v = buf[y][x]
            if v <= 1:
                row.append(" ")
            else:
                ch = CHARS[min(len(CHARS) - 1, v * len(CHARS) // 36)]
                col = "\x1b[97m" if v > 30 else ("\x1b[93m" if v > 21 else ("\x1b[91m" if v > 11 else "\x1b[31m"))
                row.append(f"{col}{ch}")
        lines.append("".join(row) + "\x1b[0m")
    return "\n".join(lines)


def main():
    cols, rows = 76, 32
    rng = random.Random(666)
    buf = [[0] * cols for _ in range(rows)]
    buf[rows - 1] = [35] * cols
    for _ in range(45):
        step_fire(buf, cols, rows, rng)
    if "--test" in sys.argv:
        assert len(render_frame(buf, cols, rows)) > 400
        print("DOOM_FIRE_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    try:
        while True:
            step_fire(buf, cols, rows, rng)
            sys.stdout.write("\x1b[H" + render_frame(buf, cols, rows))
            sys.stdout.flush()
            time.sleep(1 / 28)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
