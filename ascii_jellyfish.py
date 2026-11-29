#!/usr/bin/env python3
"""Bioluminescent 3D ASCII Jellyfish in pure Python (zero dependencies)."""
import math
import os
import sys
import time

CHARS = " .:-=+*#%@"


def render_frame(t: float, cols: int = 76, rows: int = 34) -> str:
    grid = [[" "] * cols for _ in range(rows)]
    zbuf = [[-1e9] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]

    cx, cy = cols // 2, rows // 2 - 3
    pulse = math.sin(t * 2.2)
    bell_expand = 1.0 + 0.14 * pulse
    bob_y = -2.2 * math.sin(t * 2.2 - 0.6)

    def plot(x, y, z, ch, ansi):
        sx = int(cx + x * 2.0)
        sy = int(cy + y + bob_y)
        if 0 <= sx < cols and 0 <= sy < rows and z > zbuf[sy][sx]:
            zbuf[sy][sx] = z
            grid[sy][sx] = ch
            colors[sy][sx] = ansi

    # Translucent glowing bell dome
    for ui in range(28):
        u = ui / 27.0 * (math.pi * 0.58)
        r = 10.5 * math.sin(u) * (bell_expand if u > 0.7 else 1.0 - 0.06 * pulse)
        y = -8.5 * math.cos(u) + 1.5
        for vi in range(44):
            v = vi / 44.0 * math.tau + t * 0.45
            x = r * math.cos(v)
            z = r * math.sin(v)
            lum = max(0.15, 0.55 + 0.45 * math.cos(v - 0.7) * math.sin(u))
            ch = CHARS[min(len(CHARS) - 1, int(lum * len(CHARS)))]
            ansi = "\x1b[96m" if u < 1.15 else "\x1b[95m"
            plot(x, y, z, ch, ansi)

    # Trailing bioluminescent tentacles
    for ti in range(10):
        ang = ti / 10.0 * math.tau + t * 0.35
        r0 = 6.2 * bell_expand if ti % 2 == 0 else 3.2
        length = 17 if ti % 2 == 0 else 13
        for s in range(1, length + 1):
            phase = t * 2.6 - s * 0.38 + ti * 0.7
            x = r0 * math.cos(ang) + math.sin(phase) * (0.4 + s * 0.12)
            z = r0 * math.sin(ang) + math.cos(phase * 0.9) * (0.4 + s * 0.10)
            y = 1.6 + s * 0.85
            ch = "~" if (s + int(t * 6)) % 3 == 0 else ("*" if s % 4 == 0 else ":")
            ansi = "\x1b[95m" if s % 3 else "\x1b[96m"
            plot(x, y, z, ch, ansi)

    return "\n".join("".join(f"{colors[r][c]}{grid[r][c]}" for c in range(cols)) + "\x1b[0m" for r in range(rows))


def main():
    if "--test" in sys.argv:
        out = render_frame(1.2)
        assert len(out) > 500
        print("JELLYFISH_TEST_OK")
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
