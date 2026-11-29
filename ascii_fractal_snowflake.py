#!/usr/bin/env python3
"""3D Rotating Koch Crystal Fractal Snowflake in pure ASCII Python (zero deps)."""
import math
import os
import sys
import time


def koch_segment(p1, p2, depth):
    if depth == 0:
        return [p1, p2]
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = (x2 - x1) / 3.0, (y2 - y1) / 3.0
    a = (x1 + dx, y1 + dy)
    b = (x1 + 2 * dx, y1 + 2 * dy)
    angle = math.atan2(dy, dx) - math.pi / 3.0
    dist = math.hypot(dx, dy)
    peak = (a[0] + math.cos(angle) * dist, a[1] + math.sin(angle) * dist)
    out = []
    for s1, s2 in ((p1, a), (a, peak), (peak, b), (b, p2)):
        out.extend(koch_segment(s1, s2, depth - 1)[:-1])
    out.append(p2)
    return out


def build_crystal():
    pts = []
    for k in range(3):
        a1 = k * math.tau / 3.0 - math.pi / 2
        a2 = (k + 1) * math.tau / 3.0 - math.pi / 2
        p1, p2 = (13.0 * math.cos(a1), 13.0 * math.sin(a1)), (13.0 * math.cos(a2), 13.0 * math.sin(a2))
        pts.extend(koch_segment(p1, p2, 3))
    # Add 6 internal crystalline spokes
    for k in range(6):
        ang = k * math.tau / 6.0
        for r in range(1, 13):
            pts.append((r * math.cos(ang), r * math.sin(ang)))
    return pts


def render_frame(pts, t: float, cols: int = 74, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2
    ry, rz = t * 0.9, t * 0.45
    cry, sry, crz, srz = math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    for x0, y0 in pts:
        x1 = x0 * crz - y0 * srz
        y1 = x0 * srz + y0 * crz
        x2 = x1 * cry
        z2 = x1 * sry
        persp = 32.0 / (z2 + 32.0)
        sx, sy = int(cx + x2 * persp * 2.0), int(cy + y1 * persp)
        if 0 <= sx < cols and 0 <= sy < rows:
            grid[sy][sx] = "*" if abs(z2) < 4 else "+"
            colors[sy][sx] = "\x1b[97m" if abs(x0) + abs(y0) < 6 else "\x1b[96m"
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    pts = build_crystal()
    if "--test" in sys.argv:
        assert len(render_frame(pts, 1.0)) > 400
        print("SNOWFLAKE_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    t0 = time.time()
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(pts, time.time() - t0))
            sys.stdout.flush()
            time.sleep(1 / 24)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
