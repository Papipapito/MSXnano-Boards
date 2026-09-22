# carrier — MSXnano carrier v2

**Minimal Raspberry Pi 3-size carrier for the [MSXnano](https://github.com/Papipapito/MSXnano) v2.0: Tang Nano 20K + RP2040-Zero in sockets, two USB-A ports (no hub chip), one 5 V input, one cable to the ESP32-C6 screen.**
**Portadora mínima tamaño Raspberry Pi 3 para el [MSXnano](https://github.com/Papipapito/MSXnano) v2.0: Tang Nano 20K + RP2040-Zero en zócalos, dos USB-A (sin chip hub), una entrada de 5 V y un cable a la pantalla ESP32-C6.**

*Creada por MSX Barcelona · made by MSX Barcelona*

| | |
|:---:|:---:|
| ![Assembled](render_assembled_web.jpg) | ![Top](render_top_web.jpg) |
| *Montada (maquetas del Tang y del Zero) · Assembled (mock-ups)* | *Rutado · Routing* |

## EN

- **85 × 56 mm, RPi3 mounting holes (M2.5), 2 layers**, GND pours both sides. ERC 0 / DRC 0 errors, 0 unconnected.
- **Tang Nano 20K** on a 2×20 socket, mounted across the board: HDMI flush with the rear edge, USB-C / microSD at the front. Powered through its 5 V pin via an **LM66100** ideal diode (so you can plug the PC into the Tang for Gowin Programmer while the carrier is on).
- **RP2040-Zero** (or RP2350-Zero, same footprint) on a 2×(1×9) socket, USB-C reachable at the right edge for BOOTSEL. Only 5 V (via a **CH213K** ideal diode + current limit), GND, **GP15 → Tang pin 31** (the MSXnano 1-wire keyboard link) and the two USB pairs are wired.
- **2 × USB-A** driven by two **Pico-PIO-USB root ports**: keyboard on GP26/GP27, gamepad on GP28/GP29 (22 Ω series, 15 k pull-downs, USBLC6 ESD). No hub chip. *Needs the PIO-USB build of the MSXnano RP2040 firmware (two root ports, `CFG_TUH_HUB ≥ 1`) — pending.*
- **J4 (1×6, front)** to the off-board Waveshare ESP32-C6-LCD-1.3: `5V · GND · NC · TX · RX · TURBO` = 5 V via CH213K, GND, —, Tang 27, Tang 28, Tang 29. Straight 6-wire cable to the module's P5 strip if the firmware maps UART0 to GPIO1/GPIO2; otherwise 5 loose wires to GPIO17/16/3 as today.
- **USB-C power only** (CC pull-downs 5.1 k, no PD): 5 V / 3 A adapter. Tang pins 25 (HDMI CEC) and 26 (HPD) are left unconnected on purpose.
- Assembly plan: JLCPCB assembles the SMD side and the two USB-A (`fab/` has gerbers, BOM and rotation-corrected CPL); you solder the four female headers (2 × 1×20 8.5 mm, 2 × 1×9) and the 1×6 pin header.

## ES

- **85 × 56 mm, taladros RPi3 (M2.5), 2 capas**, planos de GND en las dos caras. ERC 0 / DRC 0 errores, 0 sin conectar.
- **Tang Nano 20K** en zócalo 2×20, atravesado: HDMI a ras del borde trasero, USB-C / microSD al frente. Se alimenta por su pin de 5 V a través de un diodo ideal **LM66100** (puedes enchufar el PC al Tang para el Gowin Programmer con la placa encendida).
- **RP2040-Zero** (o RP2350-Zero, misma huella) en zócalo 2×(1×9), con su USB-C accesible en el borde derecho para el BOOTSEL. Solo van 5 V (por un diodo ideal con límite de corriente **CH213K**), GND, **GP15 → pin 31 del Tang** (el hilo del teclado del MSXnano) y los dos pares USB.
- **2 × USB-A** con dos **root ports de Pico-PIO-USB**: teclado en GP26/GP27, mando en GP28/GP29 (22 Ω en serie, 15 k a masa, ESD USBLC6). Sin chip hub. *Necesita el firmware RP2040 del MSXnano compilado con PIO-USB y dos root ports (`CFG_TUH_HUB ≥ 1`) — pendiente.*
- **J4 (1×6, frontal)** a la Waveshare ESP32-C6-LCD-1.3 fuera de la placa: `5V · GND · NC · TX · RX · TURBO` = 5 V por CH213K, GND, —, Tang 27, Tang 28, Tang 29. Cable recto de 6 hilos a la tira P5 del módulo si el firmware mapea la UART0 a GPIO1/GPIO2; si no, 5 hilos sueltos a GPIO17/16/3 como hasta ahora.
- **USB-C solo alimentación** (5,1 k en CC, sin PD): fuente de 5 V / 3 A. Los pines 25 (CEC del HDMI) y 26 (HPD) del Tang se dejan sin conectar a propósito.
- Montaje: JLCPCB pone la parte SMD y los dos USB-A (`fab/` lleva gerbers, BOM y CPL con rotaciones corregidas); tú sueldas los cuatro zócalos hembra (2 × 1×20 de 8,5 mm, 2 × 1×9) y el header 1×6.

## Files / Ficheros

`msxnano_carrier.kicad_pro/.kicad_sch/.kicad_pcb` (KiCad 10) · `libs/` (symbols, footprints and 3D mock-ups of the sockets) · `msxnano_carrier_schematic.pdf` · `msxnano_carrier_pcb_top.pdf` / `_bottom.pdf` · `msxnano_carrier.step` · `render_*.png` / `_web.jpg` · **`fab/`**: `msxnano_carrier_gerbers.zip`, `msxnano_carrier_BOM_jlcpcb.csv`, `msxnano_carrier_CPL_jlcpcb.csv`

## Parts / Piezas

| Ref | Part | LCSC | Who solders |
|---|---|---|---|
| R1–R4 | 22 Ω 0603 | C23345 | JLCPCB |
| R5–R8 | 15 kΩ 0603 (use ≤ 8.2 k for an RP2350 A2 stepping) | C22809 | JLCPCB |
| R9, R10 | 5.1 kΩ 0603 | C23186 | JLCPCB |
| C1, C2, C3, C5 | 22 µF 0805 | C45783 | JLCPCB |
| C4 | 10 µF 0805 | C15850 | JLCPCB |
| C6, C7 | 1 µF 0603 | C15849 | JLCPCB |
| U1 | LM66100DCKR (SC-70-6) | C2869734 | JLCPCB |
| U2, U4 | CH213K (SOT-23) | C5456874 | JLCPCB |
| U5, U6 | USBLC6-2SC6 | C2687116 | JLCPCB |
| J3 | USB-C 16P TYPE-C-31-M-12 | C165948 | JLCPCB |
| J1, J2 | USB-A horizontal 902-131A1011D10100 (THT) | C2345 | JLCPCB (hand-solder service) |
| J12 | 2 × female header 1×20, 8.5 mm | C2897383 | you / tú |
| U3 | 2 × female header 1×9, 8.5 mm | C2897372 | you / tú |
| J4 | pin header 1×6 2.54 mm | — | you / tú |
| — | Tang Nano 20K, RP2040-Zero, ESP32-C6-LCD-1.3 | — | modules, not soldered |

> ⚠️ Not fabricated yet. Before ordering: check J1/J2/J3 orientation in the JLCPCB preview (they have no entry in the rotation table) and measure a real Tang against the socket (rows 20.32 mm, pin 1 at the USB-C end).
> ⚠️ Sin fabricar aún. Antes de pedir: revisa la orientación de J1/J2/J3 en la vista previa de JLCPCB y mide un Tang real contra el zócalo (filas a 20,32 mm, pin 1 en el extremo USB-C).
