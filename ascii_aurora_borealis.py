#!/usr/bin/env python3
"""Aurora Borealis v2: 3D sweeping ribbon curtains, asymmetric Alpine peaks, cozy cabin & vivid mirror lake."""
import math
import os
import sys
import time


def render_frame(t: float, cols: int = 84, rows: int = 34) -> str:
    lake_y = 24
    grid = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]

    # Asymmetric Iceland Alpine peak profile
    mtn = []
    for x in range(cols):
        p1 = 10.5 * math.exp(-((x - 16.0) / 11.0) ** 2)
        p2 = 4.5 * math.exp(-((x - 42.0) / 9.0) ** 2)
        p3 = 9.5 * math.exp(-((x - 68.0) / 12.0) ** 2)
        mtn.append(max(11, lake_y - int(2 + p1 + p2 + p3 + 0.9 * math.sin(x * 0.5))))

    # Stars
    for y in range(lake_y):
        for x in range(cols):
            if y < mtn[x] and (x * 41 + y * 83) % 109 == 0:
                grid[y][x], colors[y][x] = "*", "\x1b[97m"

    # Twin sweeping 3D aurora ribbon curtains (emerald base -> cyan mid -> violet tips)
    for base_y, freq, spd, h_max in [(14.5, 0.09, 1.1, 9.0), (11.0, 0.12, -0.8, 7.0)]:
        for x in range(cols):
            cy = base_y + 3.0 * math.sin(x * freq + t * spd) + 1.5 * math.cos(x * 0.05 - t * 0.6)
            ray = 0.55 + 0.45 * math.sin(x * 0.45 + t * spd * 3.0)
            for dh in range(int(h_max)):
                y = int(cy - dh)
                if 0 <= y < mtn[x]:
                    alt = dh / h_max
                    inten = (1.0 - alt ** 1.6) * ray
                    if inten > 0.16:
                        grid[y][x] = "#" if inten > 0.65 else ("|" if inten > 0.40 else ":")
                        colors[y][x] = "\x1b[92m" if alt < 0.4 else ("\x1b[96m" if alt < 0.72 else "\x1b[95m")

    # Snow-lit Alpine peaks + cozy golden cabin
    for x in range(cols):
        for y in range(mtn[x], lake_y):
            if y <= mtn[x] + 1:
                grid[y][x], colors[y][x] = "^", "\x1b[96m"
            else:
                grid[y][x], colors[y][x] = "#", "\x1b[38;5;235m"
    grid[lake_y - 1][29], colors[lake_y - 1][29] = "@", "\x1b[93m"

    # Vivid rippling mirror lake reflection
    for x in range(cols):
        grid[lake_y][x], colors[lake_y][x] = "-", "\x1b[36m"
    for y in range(lake_y + 1, rows):
        src_y = max(2, lake_y - 1 - int((y - lake_y) * 1.6))
        for x in range(cols):
            sx = max(0, min(cols - 1, x + int(math.sin(x * 0.35 + t * 3.0 + y) * 1.4)))
            if abs(x - 29) <= 1 and y < lake_y + 5:
                grid[y][x], colors[y][x] = "~", "\x1b[93m"
            elif colors[src_y][sx] in ("\x1b[92m", "\x1b[96m", "\x1b[95m"):
                grid[y][x], colors[y][x] = "=" if (x + y) % 2 == 0 else "~", colors[src_y][sx]

    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        assert len(render_frame(1.2)) > 500
        print("AURORA_V2_TEST_OK")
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
