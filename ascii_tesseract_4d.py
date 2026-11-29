#!/usr/bin/env python3
"""4D Hypercube / Tesseract projecting from 4D -> 3D -> 2D in pure ASCII Python."""
import math
import os
import sys
import time

VERTS = [(x, y, z, w) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1) for w in (-1, 1)]
EDGES = [(i, j) for i in range(16) for j in range(i + 1, 16) if sum(VERTS[i][k] != VERTS[j][k] for k in range(4)) == 1]


def render_frame(t: float, cols: int = 74, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2
    a, b = t * 0.9, t * 0.62
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)

    proj = []
    for x, y, z, w in VERTS:
        # Rotate in XW and YZ 4D planes
        x1, w1 = x * ca - w * sa, x * sa + w * ca
        y1, z1 = y * cb - z * sb, y * sb + z * cb
        # 4D -> 3D stereographic projection
        d4 = 2.6 / (3.2 - w1)
        x3, y3, z3 = x1 * d4, y1 * d4, z1 * d4
        # 3D -> 2D perspective
        d3 = 18.0 / (4.5 - z3)
        proj.append((cx + x3 * d3 * 2.1, cy + y3 * d3, w1))

    for i, j in EDGES:
        x0, y0, w0 = proj[i]
        x1, y1, w1 = proj[j]
        steps = 22
        for s in range(steps + 1):
            u = s / steps
            sx, sy = int(x0 + (x1 - x0) * u), int(y0 + (y1 - y0) * u)
            if 0 <= sx < cols and 0 <= sy < rows:
                grid[sy][sx] = "@" if s in (0, steps) else ("#" if (w0 + w1) > 0 else ":")
                colors[sy][sx] = "\x1b[96m" if (w0 + w1) > 0 else "\x1b[95m"
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("TESSERACT_TEST_OK")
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
