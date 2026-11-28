#!/usr/bin/env python3
"""Minimal wireless Android AI-Agent starter (ADB TCP/IP 5555 + Tailscale + uiautomator2)."""
import subprocess, sys

def connect_wireless(lan_ip: str, tailscale_ip: str = "", port: int = 5555) -> str:
    """Connects to an Android device over LAN Wi-Fi or Tailscale VPN after `adb tcpip 5555`."""
    for ip in [x for x in (lan_ip, tailscale_ip) if x]:
        ep = f"{ip}:{port}"
        res = subprocess.run(["adb", "connect", ep], capture_output=True, text=True, timeout=6)
        if "connected to" in (res.stdout or "").lower():
            return ep
    raise RuntimeError("No wireless ADB endpoint reachable. Run `adb tcpip 5555` over USB once first.")

def inspect_ui_nodes(serial: str, limit: int = 20):
    import xml.etree.ElementTree as ET
    import uiautomator2 as u2

    d = u2.connect(serial)
    root = ET.fromstring(d.dump_hierarchy())
    nodes = []
    for n in root.iter("node"):
        txt = (n.attrib.get("text") or n.attrib.get("content-desc") or "").strip()
        if txt:
            nodes.append({"text": txt[:80], "id": n.attrib.get("resource-id", ""), "bounds": n.attrib.get("bounds", "")})
        if len(nodes) >= limit:
            break
    return nodes

if __name__ == "__main__":
    print("Uso: 1) adb tcpip 5555 (una sola vez por USB)")
    print("     2) python android_wifi_agent_starter.py <IP_WIFI>")
    if len(sys.argv) >= 2:
        ep = connect_wireless(sys.argv[1])
        print("Conectado:", ep)
        for row in inspect_ui_nodes(ep):
            print(" ", row)
