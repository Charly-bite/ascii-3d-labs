#!/usr/bin/env python3
"""3D Volumetric ASCII Christmas Tree — pure Python stdlib, zero 3D engine."""
import math, os, random, sys, time

random.seed(2026)
W, H = 76, 36
pts = []
for _ in range(520):
    u = random.uniform(0.04, 1.0)
    r = u * 16.5 * (0.75 + 0.3 * ((u * 6.0) % 1.0)) * math.sqrt(random.uniform(0.3, 1.0))
    pts.append((r, random.uniform(0, 6.283), -13.0 + u * 25.0, random.choice("^#*+:"), "p"))
for k in range(110):
    u = k / 110.0
    pts.append((u * 17.0 + 0.6, u * 31.4, -12.5 + u * 24.5, "@" if k % 3 == 0 else "*", "g"))
for k in range(42):
    u = random.uniform(0.12, 0.95)
    pts.append((u * 16.8 + 0.4, random.uniform(0, 6.283), -12.5 + u * 24.5, "O", random.choice("rcy")))
for _ in range(48):
    pts.append((random.uniform(1.0, 2.8), random.uniform(0, 6.283), random.uniform(12.0, 15.5), "|", "t"))

COLORS = {"p": "32", "g": "93", "r": "91", "c": "96", "y": "33", "t": "38;5;130"}


def render(frame: int) -> str:
    rot = frame * 0.09
    zbuf = [[-1e9] * W for _ in range(H)]
    cbuf = [[" "] * W for _ in range(H)]
    for r, ang, y, ch, kind in pts:
        x3, z3 = r * math.cos(ang + rot), r * math.sin(ang + rot)
        s = 38.0 / (38.0 + z3 + 18.0)
        px, py = int(W / 2 + x3 * s * 1.9), int(H / 2 + y * s * 0.95)
        if 0 <= px < W and 0 <= py < H and z3 > zbuf[py][px]:
            zbuf[py][px] = z3
            bri = "1;" if z3 > 2.0 else ""
            cbuf[py][px] = f"\033[{bri}{COLORS[kind]}m{ch}\033[0m"
    cx, sy = W // 2, 2
    for dx, ch in [(-1, "*"), (0, "@"), (1, "*")]:
        cbuf[sy][cx + dx] = f"\033[1;93m{ch}\033[0m"
    return "\n".join("".join(row) for row in cbuf)


if __name__ == "__main__":
    os.system("")  # enable ANSI on Windows
    if "--test" in sys.argv:
        out = render(0)
        assert "@" in out and "^" in out
        print("TREE_TEST_OK")
        sys.exit(0)
    try:
        for f in range(10**9):
            sys.stdout.write("\033[H\033[2J" + render(f) + "\n  @carlos_veces | Ctrl+C para salir\n")
            sys.stdout.flush()
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
