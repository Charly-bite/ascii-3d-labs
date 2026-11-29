#!/usr/bin/env python3
"""3D Aurora Borealis Rippling Over Snow Mountains & Lake Reflection in pure ASCII Python."""
import math
import os
import sys
import time


def render_frame(t: float, cols: int = 78, rows: int = 34) -> str:
    lake_y = 24
    lines = []
    for y in range(rows):
        row = []
        for x in range(cols):
            ch, col = " ", ""
            mtn = lake_y - int(4 + 5 * abs(math.sin(x * 0.09)) + 3 * math.cos(x * 0.21))
            if y < mtn:
                # Shimmering harmonic aurora curtains
                curtain = math.sin(x * 0.11 + t * 1.4) * 3.5 + math.cos(x * 0.06 - t * 0.9) * 2.5
                dist = abs(y - (10.0 + curtain))
                if dist < 6.5:
                    inten = (1.0 - dist / 6.5) * (0.65 + 0.35 * math.sin(x * 0.25 + t * 2.8))
                    ch = "#" if inten > 0.65 else ("=" if inten > 0.4 else (":" if inten > 0.2 else "."))
                    col = "\x1b[95m" if y < 8 else ("\x1b[96m" if y < 12 else "\x1b[92m")
                elif (x * 41 + y * 83) % 131 == 0:
                    ch, col = "*", "\x1b[97m"
            elif y < lake_y:
                ch = "^" if y == mtn else "#"
                col = "\x1b[97m" if y <= mtn + 1 else "\x1b[38;5;236m"
            else:
                # Mirrored lake shimmer
                wave = math.sin(x * 0.22 + t * 2.6 + y * 0.7)
                if wave > 0.15:
                    ch = "~" if wave > 0.55 else "-"
                    col = "\x1b[92m" if (x + y) % 3 else "\x1b[96m"
            row.append(f"{col}{ch}" if col else ch)
        lines.append("".join(row) + "\x1b[0m")
    return "\n".join(lines)


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("AURORA_TEST_OK")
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
