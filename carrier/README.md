# carrier — MSXnano carrier v2

**Minimal Raspberry Pi 3-size carrier for the [MSXnano](https://github.com/Papipapito/MSXnano) v2.0: Tang Nano 20K + RP2040-Zero in sockets, two rear USB-A ports plus one internal USB-A for a keyboard inside a case (no hub chip), one 5 V input, one cable to the ESP32-C6 screen.**
**Portadora mínima tamaño Raspberry Pi 3 para el [MSXnano](https://github.com/Papipapito/MSXnano) v2.0: Tang Nano 20K + RP2040-Zero en zócalos, dos USB-A traseros más un USB-A interno para el teclado de una caja (sin chip hub), una entrada de 5 V y un cable a la pantalla ESP32-C6.**

*Creada por MSX Barcelona · made by MSX Barcelona*

| | |
|:---:|:---:|
| ![Assembled](render_assembled_web.jpg) | ![Top](render_top_web.jpg) |
| *Montada (maquetas del Tang y del Zero) · Assembled (mock-ups)* | *Rutado · Routing* |

## EN

- **85 × 56 mm, RPi3 mounting holes (M2.5), 2 layers**, GND pours both sides. ERC 0 / DRC 0 errors, 0 unconnected.
- **Tang Nano 20K** on a 2×20 socket, mounted across the board: HDMI flush with the rear edge, USB-C / microSD at the front. Powered through its 5 V pin via an **LM66100** ideal diode (so you can plug the PC into the Tang for Gowin Programmer while the carrier is on).
- **RP2040-Zero** (or RP2350-Zero, same footprint) on a 2×(1×9) socket, USB-C reachable at the right edge for BOOTSEL. Only 5 V (via a **CH213K** ideal diode + current limit), GND, **GP15 → Tang pin 31** (the MSXnano 1-wire keyboard link) and the two USB pairs are wired.
- **2 × USB-A at the rear** driven by two **Pico-PIO-USB root ports**: keyboard on GP26/GP27, gamepad on GP28/GP29 (22 Ω series, 15 k pull-downs, USBLC6 ESD). No hub chip.
- **J5, internal USB-A** on the front-right edge, mouth towards the front: a third PIO-USB root port on **GP0/GP1**, for the keyboard of a case with the keyboard inside (the [MSXnano case](https://github.com/Papipapito/MSXnano/tree/main/case)). Once the PIO-USB firmware runs, the RP2040-Zero's own USB-C is no longer a USB host (TinyUSB cannot run the native and the PIO host controllers together), so an internal port is needed. Its 22 Ω / 15 k / USBLC6 sit between the Zero's socket rows, under the module. *Needs the PIO-USB build of the MSXnano RP2040 firmware (three root ports, `CFG_TUH_HUB ≥ 1`) — pending; bench-test it on a Zero before ordering, a third root port has no public precedent.*
- **J4 (1×6, front)** to the off-board Waveshare **ESP32-C6-LCD-1.3-M** (the version with pre-soldered headers): `5V · GND · NC · TX · RX · TURBO` = 5 V via CH213K, GND, —, Tang 27, Tang 28, Tang 29. Its P5 strip (`5V GND 3V3 GP1 GP2 GP3`) is the same order, so a standard 1×6 female-female Dupont ribbon (20 cm) connects it 1:1 once the firmware maps the link to GP1/GP2 (pending, one line); until then, 5 loose wires to GPIO17/16/3 as today.
- **J6, ESP-01S socket (left strip)**: the WiFi-only alternative to the screen. Its own 3.3 V from an **AMS1117-3.3** (U8) on the 5 V input (the Tang's 3.3 V is never loaded), 15 k pull-ups on EN/RST/IO0/IO2, 1 k in series on TXD. The module lies flat towards the front, 11 mm above U1/C6/C7. It shares the Tang UART (pins 27/28) with J4: **fit the ESP-01S or the C6 screen, never both**. TURBO is not wired to it. Firmware: ducasp's ESP8266-UNAPI at 859372 bps, flashed beforehand with a USB adapter.
- **USB-C power only** (CC pull-downs 5.1 k, no PD): 5 V / 3 A adapter. Tang pins 25 (HDMI CEC) and 26 (HPD) are left unconnected on purpose.
- Assembly plan: JLCPCB assembles the SMD side and the three USB-A (`fab/` has gerbers, BOM and rotation-corrected CPL); you solder the four female headers (2 × 1×20 8.5 mm, 2 × 1×9), the 1×6 pin header and, only if you want the ESP-01S option, the 2×4 female header.

## ES

- **85 × 56 mm, taladros RPi3 (M2.5), 2 capas**, planos de GND en las dos caras. ERC 0 / DRC 0 errores, 0 sin conectar.
- **Tang Nano 20K** en zócalo 2×20, atravesado: HDMI a ras del borde trasero, USB-C / microSD al frente. Se alimenta por su pin de 5 V a través de un diodo ideal **LM66100** (puedes enchufar el PC al Tang para el Gowin Programmer con la placa encendida).
- **RP2040-Zero** (o RP2350-Zero, misma huella) en zócalo 2×(1×9), con su USB-C accesible en el borde derecho para el BOOTSEL. Solo van 5 V (por un diodo ideal con límite de corriente **CH213K**), GND, **GP15 → pin 31 del Tang** (el hilo del teclado del MSXnano) y los dos pares USB.
- **2 × USB-A traseros** con dos **root ports de Pico-PIO-USB**: teclado en GP26/GP27, mando en GP28/GP29 (22 Ω en serie, 15 k a masa, ESD USBLC6). Sin chip hub.
- **J5, USB-A interno** en el borde frontal derecho, con la boca hacia delante: un tercer root port PIO-USB en **GP0/GP1**, para el teclado de una caja con el teclado dentro (la [carcasa del MSXnano](https://github.com/Papipapito/MSXnano/tree/main/case)). Con el firmware PIO-USB el USB-C de la propia RP2040-Zero deja de ser host (TinyUSB no puede llevar a la vez el controlador nativo y el PIO), así que hace falta un puerto interno. Sus 22 Ω / 15 k / USBLC6 van entre las dos filas del zócalo de la Zero, debajo del módulo. *Necesita el firmware RP2040 del MSXnano compilado con PIO-USB y tres root ports (`CFG_TUH_HUB ≥ 1`) — pendiente; probarlo en una Zero antes de pedir, un tercer root port no tiene precedente público.*
- **J4 (1×6, frontal)** a la Waveshare **ESP32-C6-LCD-1.3-M** (la versión con los pines soldados) fuera de la placa: `5V · GND · NC · TX · RX · TURBO` = 5 V por CH213K, GND, —, Tang 27, Tang 28, Tang 29. Su tira P5 (`5V GND 3V3 GP1 GP2 GP3`) va en el mismo orden, así que un latiguillo Dupont hembra-hembra 1×6 normal (20 cm) la conecta 1:1 en cuanto el firmware mapee el enlace a GP1/GP2 (pendiente, una línea); hasta entonces, 5 hilos sueltos a GPIO17/16/3 como hasta ahora.
- **J6, zócalo ESP-01S (franja izquierda)**: la alternativa "solo WiFi" a la pantalla. Lleva su propio 3,3 V de un **AMS1117-3.3** (U8) desde la entrada de 5 V (el 3,3 V del Tang no se carga nunca), pull-ups de 15 k en EN/RST/IO0/IO2 y 1 k en serie en TXD. El módulo queda tumbado hacia el frontal, 11 mm por encima de U1/C6/C7. Comparte la UART del Tang (pines 27/28) con J4: **se monta el ESP-01S o la pantalla C6, nunca los dos**. TURBO no le llega. Firmware: ESP8266-UNAPI de ducasp a 859372 baudios, grabado antes con un adaptador USB.
- **USB-C solo alimentación** (5,1 k en CC, sin PD): fuente de 5 V / 3 A. Los pines 25 (CEC del HDMI) y 26 (HPD) del Tang se dejan sin conectar a propósito.
- Montaje: JLCPCB pone la parte SMD y los tres USB-A (`fab/` lleva gerbers, BOM y CPL con rotaciones corregidas); tú sueldas los cuatro zócalos hembra (2 × 1×20 de 8,5 mm, 2 × 1×9), el header 1×6 y, solo si quieres la opción ESP-01S, el zócalo hembra 2×4.

## Files / Ficheros

`msxnano_carrier.kicad_pro/.kicad_sch/.kicad_pcb` (KiCad 10) · `libs/` (symbols, footprints and 3D mock-ups of the sockets) · `msxnano_carrier_schematic.pdf` · `msxnano_carrier_pcb_top.pdf` / `_bottom.pdf` · `msxnano_carrier.step` · `render_*.png` / `_web.jpg` · **`fab/`**: `msxnano_carrier_gerbers.zip`, `msxnano_carrier_BOM_jlcpcb.csv`, `msxnano_carrier_CPL_jlcpcb.csv`

## Parts / Piezas

| Ref | Part | LCSC | Who solders |
|---|---|---|---|
| R1–R4, R11, R12 | 22 Ω 0603 | C23345 | JLCPCB |
| R5–R8, R13, R14 | 15 kΩ 0603 (use ≤ 8.2 k for an RP2350 A2 stepping) | C22809 | JLCPCB |
| R15–R18 | 15 kΩ 0603, ESP-01 pull-ups | C22809 | JLCPCB |
| R19 | 1 kΩ 0603, ESP-01 TXD series | C21190 | JLCPCB |
| R9, R10 | 5.1 kΩ 0603 | C23186 | JLCPCB |
| C1, C2, C3, C5, C9 | 22 µF 0805 | C45783 | JLCPCB |
| C4, C8 | 10 µF 0805 | C15850 | JLCPCB |
| C6, C7, C10 | 1 µF 0603 | C15849 | JLCPCB |
| U1 | LM66100DCKR (SC-70-6) | C2869734 | JLCPCB |
| U8 | AMS1117-3.3 (SOT-223), ESP-01 3.3 V | C6186 | JLCPCB |
| U2, U4 | CH213K (SOT-23) | C5456874 | JLCPCB |
| U5, U6, U7 | USBLC6-2SC6 | C2687116 | JLCPCB |
| J3 | USB-C 16P TYPE-C-31-M-12 | C165948 | JLCPCB |
| J1, J2, J5 | USB-A horizontal 902-131A1011D10100 (THT) | C2345 | JLCPCB (hand-solder service) |
| J12 | 2 × female header 1×20, 8.5 mm | C2897383 | you / tú |
| U3 | 2 × female header 1×9, 8.5 mm | C2897372 | you / tú |
| J4 | pin header 1×6 2.54 mm | — | you / tú |
| J6 | female header 2×4, 8.5 mm (ESP-01S option) | C2977588 | you / tú |
| — | Tang Nano 20K, RP2040-Zero, ESP32-C6-LCD-1.3-M or ESP-01S | — | modules, not soldered |

> **CPL corrections (checked against the JLCPCB placement preview, 2026-09-23).** The CPL in `fab/` is NOT the raw KiCad position file: JLCPCB's models for these parts need different offsets than the usual rotation tables. If you regenerate it, re-apply: J3 (USB-C) rotation 180 and Mid Y −1.44 mm (−24.10); U1 (LM66100) 270; U2/U4 (CH213K) 180; J1/J2 (USB-A) Mid X −3.5 mm (69.0 / 93.2) and Mid Y +1.355 mm (−30.145), because JLC centres the model on the pin pattern while the KiCad footprint origin is pin 1; J5 is the same part turned round, so Mid X +3.5, Mid Y −1.355, rotation 0 (not yet seen in a preview). U5/U6/U7 and all passives are fine as exported; U8 (SOT-223) comes from the generic rotation table and has not been checked in a preview yet. `fab/` is generated by a script that applies these offsets.
> **Correcciones del CPL (comprobadas en la vista previa de JLCPCB, 23/09/2026).** El CPL de `fab/` NO es el fichero de posiciones de KiCad tal cual: J3 180° y −1,44 mm en Y; U1 270; U2/U4 180; J1/J2 −3,5 mm en X y +1,355 mm en Y; J5 (el mismo conector dado la vuelta) +3,5 en X, −1,355 en Y, rotación 0 — este aún sin comprobar en la vista previa.

> ⚠️ Not fabricated yet. Before ordering: check J1/J2/J3 orientation in the JLCPCB preview (they have no entry in the rotation table) and measure a real Tang against the socket (rows 20.32 mm, pin 1 at the USB-C end).
> ⚠️ Sin fabricar aún. Antes de pedir: revisa la orientación de J1/J2/J3 en la vista previa de JLCPCB y mide un Tang real contra el zócalo (filas a 20,32 mm, pin 1 en el extremo USB-C).
