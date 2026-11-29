#!/usr/bin/env python3
"""3D Parametric Beating Heart (double systolic pulse) in pure ASCII Python."""
import math
import os
import sys
import time

SHADE = " .:-=+*#%@"


def render_frame(t: float, cols: int = 74, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2
    # Realistic lub-dub heartbeat envelope
    ph = (t * 1.15) % 1.0
    beat = 1.0 + 0.14 * math.exp(-((ph - 0.14) / 0.055) ** 2) + 0.09 * math.exp(-((ph - 0.30) / 0.065) ** 2)
    ry = t * 0.75
    cry, sry = math.cos(ry), math.sin(ry)

    for ui in range(44):
        u = ui / 44.0 * math.tau
        hx = 16.0 * (math.sin(u) ** 3)
        hy = -(13.0 * math.cos(u) - 5.0 * math.cos(2 * u) - 2.0 * math.cos(3 * u) - math.cos(4 * u))
        for vi in range(-10, 11):
            v = vi / 10.0
            scale = math.sqrt(max(0.0, 1.0 - v * v)) * beat * 0.72
            x0, y0, z0 = hx * scale, hy * scale, v * 6.5 * beat
            x1 = x0 * cry - z0 * sry
            z1 = x0 * sry + z0 * cry
            sx, sy = int(cx + x1 * 2.0), int(cy + y0 * 0.95)
            if 0 <= sx < cols and 0 <= sy < rows and z1 > zbuf[sy][sx]:
                zbuf[sy][sx] = z1
                lum = max(0.15, min(0.99, (z1 + 10.0) / 20.0))
                grid[sy][sx] = SHADE[int(lum * (len(SHADE) - 1))]
                colors[sy][sx] = "\x1b[95m" if lum > 0.7 else "\x1b[91m"
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("HEART_TEST_OK")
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
