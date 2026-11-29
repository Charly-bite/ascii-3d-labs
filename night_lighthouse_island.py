#!/usr/bin/env python3
"""Two-color night island with sweeping lighthouse beam & water reflections in pure Python."""
import math
import os
import sys
import time


def render_frame(t: float, cols: int = 78, rows: int = 30) -> str:
    water_y = 21
    lamp_x, lamp_y = 52.0, 9.0
    beam_ang = math.sin(t * 1.1) * 0.55 + math.pi  # sweeps left across sky & sea
    lines = []
    for y in range(rows):
        row = []
        for x in range(cols):
            ch, col = " ", ""
            if y < water_y:
                # Sweeping volumetric lighthouse beam
                dx, dy = x - lamp_x, (y - lamp_y) * 1.8
                dist = math.hypot(dx, dy)
                ang = math.atan2(dy, dx)
                diff = abs((ang - beam_ang + math.pi) % math.tau - math.pi)
                if 2 < dist < 52 and diff < 0.16:
                    ch = ":" if dist > 28 else ("=" if dist > 12 else "#")
                    col = "\x1b[93m"
                # Stars
                elif ((x * 37 + y * 91) % 137 == 0) and y < 14:
                    ch = "*" if ((x + int(t * 3)) % 5 == 0) else "."
                    col = "\x1b[93m"
                # Lighthouse tower + rocky island silhouette
                if 50 <= x <= 54 and 9 <= y < water_y:
                    ch = "@" if (y == 9 and x == 52) else ("#" if y % 2 == 0 else "|")
                    col = "\x1b[93m" if y == 9 else "\x1b[38;5;238m"
                elif y >= 16 and 20 <= x <= 62 and (y - 15) * 6 > abs(x - 42):
                    ch = "#"
                    col = "\x1b[38;5;236m"
                    # Warm glowing town windows
                    if y in (17, 19) and x in (28, 31, 35, 39, 44, 47):
                        flicker = (x + int(t * 2)) % 7 != 0
                        if flicker:
                            ch, col = "*", "\x1b[93m"
            else:
                # Shimmering 2-color water reflection
                wave = math.sin(x * 0.25 + t * 3.0 + y * 0.7)
                if abs(x - lamp_x) < 3 + (y - water_y) * 0.8 and wave > -0.1:
                    ch, col = "~" if wave > 0.35 else "-", "\x1b[93m"
                elif wave > 0.72:
                    ch, col = ".", "\x1b[38;5;238m"
            row.append(f"{col}{ch}" if col else ch)
        lines.append("".join(row) + "\x1b[0m")
    return "\n".join(lines)


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("LIGHTHOUSE_TEST_OK")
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
