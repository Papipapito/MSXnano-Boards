# MSXnano · Boards

**Proof-of-concept carrier boards for the [MSXnano](https://github.com/Papipapito/MSXnano) project (Sipeed Tang Nano 20K).**
**Placas portadoras de prueba de concepto para el proyecto [MSXnano](https://github.com/Papipapito/MSXnano) (Sipeed Tang Nano 20K).**

*(English below · Español debajo)*

📄 Rich readme / readme enriquecido: [`README.html`](README.html)

### Gallery / Galería

| | |
|:---:|:---:|
| ![carrier assembled](carrier/render_assembled_web.jpg) | ![carrier top](carrier/render_top_web.jpg) |
| *carrier (2026-09): assembled · montada* | *carrier: routing · rutado* |
| ![Top-down 3D](dock20k/render_top_web.jpg) | ![Assembled](dock20k/render_iso_ports_web.jpg) |
| *dock20k: top-down 3D · cenital 3D* | *dock20k: Tang on the socket · Tang en el zócalo* |
| ![Assembled iso](dock20k/render_assembled_web.jpg) | ![KiCad top copper](dock20k/layout_top_web.jpg) |
| *Assembled · Montado* | *Top copper in KiCad (routing) · Cobre superior en KiCad (rutado)* |

More views in [`dock20k/`](dock20k/): full-res renders, front elevation, bottom copper, schematic & PCB PDFs.
*Más vistas en [`dock20k/`](dock20k/): renders a resolución completa, alzado frontal, cobre inferior, PDFs de esquemático y PCB.*

---

## 🇬🇧 English

These are **proof-of-concept boards built around the Sipeed M0S (BL616)** module. They exist for one exact reason:

> Since **~February 2024**, Sipeed ships Tang Nano 20K boards (silk-marked **`3921`**) whose **on-board BL616** has its **secure-boot eFuse in a state that often prevents it from running the FPGA-Companion firmware**. When that happens, the **USB keyboard and mouse stop working** (HDMI and the on-screen menu still work — that part is the FPGA, not the BL616). Sipeed's official workaround is to use an **external M0S Dock**.

Instead of hanging an external dock off the board with loose wires, these boards **integrate a dedicated M0S (BL616)** as the USB companion — plus a USB hub and WiFi — onto a single carrier, so **everything runs through the Tang's 2×20 headers with no external cables**.

### Boards

> **2026-09:** the MSXnano v2.0 no longer uses FPGA-Companion over SPI; its keyboard link is a 1-wire UART from an RP2040-Zero (see the MSXnano repo). The [`carrier`](carrier/) board follows that design; `dock20k` and `rpi3-compatible` are kept as they were.

| Board | What it is | Status |
|-------|------------|--------|
| [**dock20k**](dock20k/) | Tang Nano 20K carrier: **M0S (BL616)** companion + **FE1.1s** 4-port USB hub (2×USB-A + 2×USB-C) + **ESP32-C6** WiFi (UNAPI). Single USB-C power in. | Schematic ERC 0 · PCB routed (DRC 0) · **not yet fabricated** |
| [**rpi3-compatible**](rpi3-compatible/) | **Raspberry Pi 3 form factor (85×56 mm, 4-layer).** Fully modular: plug-in **Raspberry Pi Pico (RP2040)** USB companion + **ESP-01S** WiFi + **FE1.1s** hub. No soldered BL616/ESP32 — nothing exotic to source. | PCB routed (DRC 0 electrical) · **JLCPCB fab package ready** · not fabricated |
| [**carrier**](carrier/) | **MSXnano v2.0 carrier, RPi3 size, minimal.** Tang Nano 20K + RP2040-Zero (or RP2350-Zero) in sockets, **2×USB-A at the rear + 1 internal USB-A (for a keyboard inside a case) on three Pico-PIO-USB root ports (no hub chip)**, USB-C 5 V in, 1×6 link to the ESP32-C6 screen or a socket for an ESP-01S (WiFi only). 2 layers, ~45 SMD parts. Made by MSX Barcelona. | ERC 0 · DRC 0 · JLCPCB fab package · **not yet fabricated**; needs the PIO-USB firmware |

### rpi3-compatible highlights

- **Plug-in Raspberry Pi Pico (RP2040)** as the USB-HID companion, running the FPGA-Companion **`PICO`** build over the same `m0s[]` SPI path — **no RTL changes**, and it sidesteps the Tang `3921` BL616 secure-boot issue entirely (there is no on-board BL616).
- **ESP-01S** for WiFi on the core's **859372 bps** UART. Both the Pico and the ESP are **modules on sockets** — trivial to source, replace, or reflash.
- **Raspberry Pi 3 outline** (85 × 56 mm, RPi3 mounting pattern), **4 copper layers**, routed 100 % with GND planes. Ships with a **complete JLCPCB fab package** (gerbers + BOM + CPL, rotation-corrected).
- Details & key parts: [`rpi3-compatible/README.md`](rpi3-compatible/README.md).

### dock20k highlights

- **M0S (BL616)** runs the stock [FPGA-Companion](https://github.com/MiSTle-Dev/FPGA-Companion) `M0S_DOCK` build over the external `m0s[]` SPI path — **no RTL changes** to the MSXnano core.
- **ESP32-C6-WROOM-1-N8** for internet, running ducasp's [ESP32-UNAPI firmware](https://github.com/ducasp/ESP32-UNAPI-Firmware). It's the C6 (not the classic WROOM) because the core fixes the WiFi UART at **859372 bps**, a rate that is unreliable on the WROOM but fine on the C6.
- Everything routed through the **Tang's own 2×20 headers** — no external cables. Free Tang pins are broken out on an expansion header for future add-ons (e.g. MSX-MIDI).
- Connector & jumper reference: [`dock20k/CONNECTORS.md`](dock20k/CONNECTORS.md).

> ⚠️ **Proof of concept.** Designed and routed in KiCad but **not manufactured or tested in hardware yet.** Before ordering, verify the Tang socket against a physical board (rows at 20.32 mm, pin-1 position).

---

## 🇪🇸 Español

Estas son **placas de prueba de concepto construidas alrededor del módulo Sipeed M0S (BL616)**. Existen por una razón exacta:

> Desde **~febrero de 2024**, Sipeed fabrica placas Tang Nano 20K (marcadas **`3921`** en la serigrafía) cuyo **BL616 de a bordo** tiene el eFuse de **secure-boot en un estado que a menudo le impide ejecutar el firmware FPGA-Companion**. Cuando eso pasa, **el teclado y el ratón USB dejan de funcionar** (el HDMI y el menú en pantalla sí van — eso lo hace la FPGA, no el BL616). La solución oficial de Sipeed es usar un **M0S Dock externo**.

En lugar de colgar un dock externo con cables sueltos, estas placas **integran un M0S (BL616) dedicado** como companion USB —además de un hub USB y WiFi— en una sola portadora, de modo que **todo funciona por los conectores 2×20 del Tang, sin cables externos**.

### Placas

> **2026-09:** el MSXnano v2.0 ya no usa FPGA-Companion por SPI; el teclado va por una UART de un hilo desde un RP2040-Zero (ver el repo del MSXnano). La placa [`carrier`](carrier/) sigue ese diseño; `dock20k` y `rpi3-compatible` se conservan tal cual.

| Placa | Qué es | Estado |
|-------|--------|--------|
| [**dock20k**](dock20k/) | Portadora del Tang Nano 20K: companion **M0S (BL616)** + hub USB **FE1.1s** de 4 puertos (2×USB-A + 2×USB-C) + WiFi **ESP32-C6** (UNAPI). Entrada única de 5 V por USB-C. | Esquemático ERC 0 · PCB rutada (DRC 0) · **sin fabricar aún** |
| [**rpi3-compatible**](rpi3-compatible/) | **Formato Raspberry Pi 3 (85×56 mm, 4 capas).** Totalmente modular: **Raspberry Pi Pico (RP2040)** enchufable como companion USB + **ESP-01S** WiFi + hub **FE1.1s**. Sin BL616/ESP32 soldados — nada raro que abastecer. | PCB rutada (DRC 0 eléctricos) · **paquete de fabricación JLCPCB listo** · sin fabricar |
| [**carrier**](carrier/) | **Portadora del MSXnano v2.0, tamaño RPi3, mínima.** Tang Nano 20K + RP2040-Zero (o RP2350-Zero) en zócalos, **2×USB-A traseros + 1 USB-A interno (para el teclado de una caja) con tres root ports de Pico-PIO-USB (sin chip hub)**, 5 V por USB-C, enlace 1×6 a la pantalla ESP32-C6 o zócalo para un ESP-01S (solo WiFi). 2 capas, ~45 SMD. Creada por MSX Barcelona. | ERC 0 · DRC 0 · paquete JLCPCB · **sin fabricar**; necesita el firmware PIO-USB |

### Claves de rpi3-compatible

- **Raspberry Pi Pico (RP2040) enchufable** como companion USB-HID, con el build **`PICO`** de FPGA-Companion por la misma ruta SPI `m0s[]` — **sin tocar el RTL**, y esquiva por completo el problema del secure-boot del BL616 de los Tang `3921` (aquí no hay BL616).
- **ESP-01S** para WiFi en la UART del core a **859372 bps**. Tanto el Pico como el ESP son **módulos en zócalos** — fáciles de abastecer, sustituir o reflashear.
- **Contorno Raspberry Pi 3** (85 × 56 mm, patrón de anclajes RPi3), **4 capas de cobre**, rutada al 100 % con planos de GND. Incluye un **paquete de fabricación JLCPCB completo** (gerbers + BOM + CPL, con rotaciones corregidas).
- Detalles y piezas clave: [`rpi3-compatible/README.md`](rpi3-compatible/README.md).

### Claves de dock20k

- El **M0S (BL616)** ejecuta el build `M0S_DOCK` de [FPGA-Companion](https://github.com/MiSTle-Dev/FPGA-Companion) tal cual, por la ruta SPI externa `m0s[]` — **sin tocar el RTL** del core MSXnano.
- **ESP32-C6-WROOM-1-N8** para internet, con el [firmware ESP32-UNAPI](https://github.com/ducasp/ESP32-UNAPI-Firmware) de ducasp. Es el C6 (no el WROOM clásico) porque el core fija la UART del WiFi a **859372 bps**, una velocidad poco fiable en el WROOM pero correcta en el C6.
- Todo enrutado por los **conectores 2×20 del propio Tang** — sin cables externos. Los pines libres del Tang salen a un cabezal de expansión para futuras ampliaciones (p. ej. MSX-MIDI).
- Referencia de conectores y jumpers: [`dock20k/CONNECTORS.md`](dock20k/CONNECTORS.md).

> ⚠️ **Prueba de concepto.** Diseñada y rutada en KiCad pero **aún no fabricada ni probada en hardware.** Antes de encargarla, verifica el zócalo del Tang contra una placa física (filas a 20.32 mm, posición del pin 1).

---

### Credits / Créditos

Board design: **Papipapito**. Third-party footprints/3D models (Sipeed M0S, Espressif ESP32-C6) keep their own licenses. BL616 firmware: [FPGA-Companion](https://github.com/MiSTle-Dev/FPGA-Companion) (MiSTle-Dev). WiFi firmware: [ESP32-UNAPI](https://github.com/ducasp/ESP32-UNAPI-Firmware) (ducasp).

*Diseño de la placa: **Papipapito**. Las huellas/modelos 3D de terceros conservan su licencia. Firmware BL616: FPGA-Companion. Firmware WiFi: ESP32-UNAPI de ducasp.*
