#!/usr/bin/env python3
"""3D Lorenz Strange Attractor (Chaos Theory / Butterfly Effect) in pure ASCII Python."""
import math
import os
import sys
import time


def integrate(x0, y0, z0, steps=1800, dt=0.008):
    sigma, rho, beta = 10.0, 28.0, 8.0 / 3.0
    pts = []
    x, y, z = x0, y0, z0
    for _ in range(steps):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        pts.append((x, y, z - 25.0))
    return pts


def render_frame(trails, t: float, cols: int = 76, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    cx, cy = cols // 2, rows // 2
    ang = t * 0.55
    ca, sa = math.cos(ang), math.sin(ang)
    head = int((t * 140) % len(trails[0]))
    for tidx, (pts, col) in enumerate(zip(trails, ("\x1b[96m", "\x1b[93m"))):
        for i in range(max(0, head - 520), head):
            x, y, z = pts[i]
            xr = x * ca - z * sa
            zr = x * sa + z * ca
            sx = int(cx + xr * 1.35)
            sy = int(cy - y * 0.65)
            if 0 <= sx < cols and 0 <= sy < rows and zr > zbuf[sy][sx]:
                zbuf[sy][sx] = zr
                age = (i - (head - 520)) / 520.0
                grid[sy][sx] = "@" if age > 0.96 else ("*" if age > 0.7 else (":" if age > 0.35 else "."))
                colors[sy][sx] = col
    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    # Two initial states separated by 0.0001 — Butterfly Effect!
    trails = [integrate(1.0, 1.0, 1.0), integrate(1.0001, 1.0, 1.0)]
    if "--test" in sys.argv:
        assert len(render_frame(trails, 4.0)) > 400
        print("LORENZ_TEST_OK")
        return
    if os.name == "nt":
        os.system("")
    sys.stdout.write("\x1b[?25l")
    t0 = time.time()
    try:
        while True:
            sys.stdout.write("\x1b[H" + render_frame(trails, time.time() - t0))
            sys.stdout.flush()
            time.sleep(1 / 24)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
