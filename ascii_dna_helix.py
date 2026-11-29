#!/usr/bin/env python3
"""3D Rotating Double-Helix DNA in pure ASCII Python (zero dependencies)."""
import math
import os
import sys
import time

BASE_PAIRS = [("A", "T", "\x1b[96m", "\x1b[93m"), ("C", "G", "\x1b[95m", "\x1b[92m")]


def render_frame(t: float, cols: int = 72, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx = cols // 2

    def plot(sx, sy, z, ch, col):
        if 0 <= sx < cols and 0 <= sy < rows and z > zbuf[sy][sx]:
            zbuf[sy][sx] = z
            grid[sy][sx] = ch
            colors[sy][sx] = col

    for r in range(rows):
        ang = r * 0.34 + t * 2.1
        rad = 15.0
        x1, z1 = math.cos(ang) * rad, math.sin(ang)
        x2, z2 = math.cos(ang + math.pi) * rad, math.sin(ang + math.pi)
        b1, b2, c1, c2 = BASE_PAIRS[r % len(BASE_PAIRS)]

        # Base-pair rung every 2 rows
        if r % 2 == 0:
            steps = 16
            for s in range(1, steps):
                f = s / steps
                rx = x1 * (1 - f) + x2 * f
                rz = z1 * (1 - f) + z2 * f
                ch = "=" if abs(f - 0.5) < 0.14 else "-"
                col = c1 if f < 0.5 else c2
                plot(int(cx + rx), r, rz - 0.05, ch, col)

        # Phosphate backbones with depth shading
        ch1 = "@" if z1 > 0.2 else ("O" if z1 > -0.3 else "o")
        ch2 = "@" if z2 > 0.2 else ("O" if z2 > -0.3 else "o")
        plot(int(cx + x1), r, z1 + 0.1, b1 if r % 2 == 0 else ch1, "\x1b[96m")
        plot(int(cx + x2), r, z2 + 0.1, b2 if r % 2 == 0 else ch2, "\x1b[95m")

    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("DNA_TEST_OK")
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
