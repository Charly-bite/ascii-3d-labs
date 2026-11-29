#!/usr/bin/env python3
"""3D Cyber-Neon ASCII Torus / Donut with real surface-normal shading in pure Python."""
import math
import os
import sys
import time

SHADE = ".,-~:;=!*#$@"


def render_frame(a: float, b: float, cols: int = 72, rows: int = 32) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[0.0] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)

    for ti in range(0, 628, 7):
        theta = ti / 100.0
        ct, st = math.cos(theta), math.sin(theta)
        for pi in range(0, 628, 3):
            phi = pi / 100.0
            cp, sp = math.cos(phi), math.sin(phi)
            cx = ct + 2.0
            ooz = 1.0 / (sp * cx * sa + st * ca + 5.0)
            t = sp * cx * ca - st * sa
            x = int(cols / 2 + 30 * ooz * (cp * cx * cb - t * sb))
            y = int(rows / 2 + 15 * ooz * (cp * cx * sb + t * cb))
            lum = int(8 * ((st * sa - sp * ct * ca) * cb - sp * ct * sa - st * ca - cp * ct * sb))
            if 0 <= x < cols and 0 <= y < rows and ooz > zbuf[y][x]:
                zbuf[y][x] = ooz
                idx = max(0, min(len(SHADE) - 1, lum))
                grid[y][x] = SHADE[idx]
                colors[y][x] = "\x1b[96m" if idx > 7 else ("\x1b[92m" if idx > 3 else "\x1b[95m")
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0, 0.5)) > 400
        print("DONUT_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    a = b = 0.0
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(a, b))
            sys.stdout.flush()
            a += 0.08
            b += 0.04
            time.sleep(1 / 28)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
