#!/usr/bin/env python3
"""3D Hyperspace Wormhole Warp Tunnel in pure ASCII Python (zero deps)."""
import math
import os
import sys
import time

SHADE = " .:-=+*#%@"


def render_frame(t: float, cols: int = 76, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols / 2.0, rows / 2.0
    for r in range(rows):
        for c in range(cols):
            dx = (c - cx) / 2.0
            dy = (r - cy)
            dist = math.hypot(dx, dy) + 0.15
            ang = math.atan2(dy, dx)
            u = 18.0 / dist + t * 5.2
            v = ang / math.tau * 12.0 + math.sin(u * 0.35) * 1.4
            ring = math.sin(u * 2.2) * math.cos(v * 2.0)
            lum = max(0.0, min(0.99, (0.5 + 0.5 * ring) * min(1.0, dist / 6.5)))
            if lum > 0.14:
                grid[r][c] = SHADE[int(lum * (len(SHADE) - 1))]
                colors[r][c] = "\x1b[97m" if dist < 4.5 else ("\x1b[96m" if int(u) % 2 == 0 else "\x1b[95m")
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.0)) > 400
        print("WORMHOLE_TEST_OK")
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
