# ASCII 3D Labs & Wireless Android Agent — `@carlos_veces`

Experimentos en código puro sin motores 3D y automatización real en Android compartidos en **[@carlos_veces](https://www.instagram.com/carlos_veces/)** (Instagram & Threads).

## 1. Árbol de Navidad 3D en ASCII (`ascii_christmas_tree.py`)
Sin librerías externas, sin Unity/Three.js — proyección 3D con z-buffer y colores ANSI en terminal:
```bash
python ascii_christmas_tree.py
```

## 2. Agujero Negro 3D con lente gravitacional en ASCII (`ascii_black_hole.py`)
Disco de acreción rotatorio, anillo de fotones, efecto Doppler relativista y arcos de Einstein en Python puro:
```bash
python ascii_black_hole.py
```

## 3. Agente IA controlando Android por Wi-Fi (`android_wifi_agent_starter.py`)
Base mínima para controlar un teléfono Android físico de forma inalámbrica con ADB TCP/IP (`5555`), Tailscale VPN y lectura del árbol XML vía `uiautomator2`:
```bash
pip install uiautomator2
adb tcpip 5555
python android_wifi_agent_starter.py 192.168.1.50
```

---
Portal gratuito de becas e intercambios UdeG / México: **[edu.dory.mx/becas](https://edu.dory.mx/becas)** · Licencia MIT.
