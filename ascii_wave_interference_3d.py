#!/usr/bin/env python3
"""3D Quantum Dual-Source Wave Interference Surface in pure ASCII Python."""
import math
import os
import sys
import time

SHADE = " .:-=+*#%@"


def render_frame(t: float, cols: int = 76, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2 + 2

    for gx in range(-22, 23):
        for gz in range(-18, 19):
            d1 = math.hypot(gx - 7.5, gz - 4.0)
            d2 = math.hypot(gx + 7.5, gz + 4.0)
            h = math.sin(d1 * 0.65 - t * 3.8) + math.sin(d2 * 0.65 - t * 3.8)
            sx = int(cx + (gx - gz * 0.55) * 1.35)
            sy = int(cy + (gz * 0.65 + gx * 0.18) - h * 2.2)
            if 0 <= sx < cols and 0 <= sy < rows and gz > zbuf[sy][sx]:
                zbuf[sy][sx] = gz
                norm = max(0.05, min(0.99, (h + 2.0) / 4.0))
                grid[sy][sx] = SHADE[int(norm * (len(SHADE) - 1))]
                colors[sy][sx] = "\x1b[93m" if norm > 0.78 else ("\x1b[96m" if norm > 0.45 else "\x1b[34m")
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("WAVES_TEST_OK")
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
