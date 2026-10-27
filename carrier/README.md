# Placa MSXnano — MSXnano board (rev B)

**The MSXnano board: minimal Raspberry Pi 3-size board for the [MSXnano](https://github.com/Papipapito/MSXnano): Tang Nano 20K + RP2040-Zero in sockets, two rear USB-A ports plus one internal USB-A for a keyboard inside a case (no hub chip), one 5 V input with a power switch (jumper or rocker), a header for the ESP32-C6 screen or a socket for an ESP-01S.**
**La Placa MSXnano: placa mínima tamaño Raspberry Pi 3 para el [MSXnano](https://github.com/Papipapito/MSXnano): Tang Nano 20K + RP2040-Zero en zócalos, dos USB-A traseros más un USB-A interno para el teclado de una caja (sin chip hub), una entrada de 5 V con interruptor de encendido (puente o basculante), una tira para la pantalla ESP32-C6 o un zócalo para un ESP-01S.**

*Creada por MSX Barcelona · made by MSX Barcelona*

**Rev B** adds the power switch; the rest is the board that was fabricated (JLCPCB) and tested on hardware with the MSXnano 2.1.1 core and the RP2040 firmware `rp2040_keyboard_placa.uf2` (MSXnano repository, `fpga/rp2040/`): two keyboards, two gamepads and a mouse at once, hot-plug and cold boots. Rev B itself is not fabricated yet.
**La rev B** añade el interruptor de encendido; el resto es la placa fabricada (JLCPCB) y probada en placa con el core 2.1.1 del MSXnano y el firmware del RP2040 `rp2040_keyboard_placa.uf2` (repositorio del MSXnano, `fpga/rp2040/`): dos teclados, dos mandos y un ratón a la vez, enchufar en caliente y arranques en frío. La rev B todavía no está fabricada.

| | |
|:---:|:---:|
| ![Assembled](render_assembled_web.jpg) | ![Top](render_top_web.jpg) |
| *Montada (maquetas del Tang y del Zero) · Assembled (mock-ups)* | *Rutado · Routing* |

## EN

- **85 × 56 mm, RPi3 mounting holes (M2.5), 2 layers**, GND pours both sides. ERC 0 errors, DRC 0 errors / 0 unconnected.
- **Power switch: no jumper = no power.** The USB-C 5 V (`VIN_J3`) reaches the board (`VBUS_IN`) through a **P-MOSFET Q1 (AO3401A)** driven from the 2-pin header **J13** (`SW`, `GND`, bottom-left corner, left edge). **Jumper on J13 = ON** (the board powers up as soon as it is plugged in), or two Dupont wires to a rocker switch (switch closed = ON). Gate network R20 100 k / C12 470 nF (gate–source), C11 33 nF (gate–drain), R21 10 k (gate–`SW`); **U9 (USBLC6)** protects the `SW` line. No capacitor on `SW` and no bulk capacitor on `VIN_J3`. **Q2** is a second AO3401A footprint in parallel, not mounted (for loads near 3 A). Both USB-C VBUS contact pairs reach Q1 (the right pair through two vias and a bottom-layer link under the CC resistors). Q1's drain sits on a via-stitched copper island on both layers (its heat sink). **Rocker switch:** mini rocker **KCD11-101** (2 pins, ON-OFF, solder lugs, snap-in, bezel ≈ 10.5 × 15 mm); solder half of a female-female Dupont lead to each lug (heat-shrink) and plug the two female ends onto J13 instead of the jumper. It goes in the left side wall of the case (`case/lower_left_interruptor.stl`).
- **Tang Nano 20K** on a 2×20 socket, mounted across the board: HDMI flush with the rear edge, USB-C / microSD at the front. Powered through its 5 V pin via an **LM66100** ideal diode (so you can plug the PC into the Tang for Gowin Programmer while the board is on).
- **RP2040-Zero** on a 2×(1×9) socket (an RP2350-Zero fits the same socket, but there is no firmware for it), USB-C reachable at the right edge for BOOTSEL. Only 5 V (via a **CH213K** ideal diode + current limit), GND, **GP15 → Tang pin 31** (the MSXnano 1-wire keyboard link, **R22 1 kΩ** in series, next to the Zero) and the three USB pairs are wired.
- **2 × USB-A at the rear** driven by two **Pico-PIO-USB root ports**: J1 on GP26/GP27, J2 on GP28/GP29 (22 Ω series, 15 k pull-downs, USBLC6 ESD). No hub chip. Keyboard, gamepad or mouse in any port; no hubs.
- **J5, internal USB-A** on the front-right edge, mouth towards the front: a third PIO-USB root port on **GP0/GP1**, for the keyboard of a case with the keyboard inside (the [MSXnano case](https://github.com/Papipapito/MSXnano/tree/main/case)). Once the PIO-USB firmware runs, the RP2040-Zero's own USB-C is no longer a USB host (TinyUSB cannot run the native and the PIO host controllers together), so an internal port is needed. Its 22 Ω / 15 k / USBLC6 sit between the Zero's socket rows, under the module. Firmware: `rp2040_keyboard_placa.uf2` (three PIO-USB root ports; TinyUSB needs `CFG_TUH_HUB ≥ 2` for three ports).
- **J4 (1×6, front)** to the off-board Waveshare **ESP32-C6-LCD-1.3-M** (the version with pre-soldered headers): `5V · GND · NC · TX · RX · TURBO` = 5 V via CH213K, GND, —, Tang 27, Tang 28, Tang 29. Five female-female Dupont wires: 5V → 5V, GND → GND, TX (Tang 27) → GPIO17, RX (Tang 28) → GPIO16, TURBO (Tang 29) → GPIO3 (the same C6 firmware and wiring as the MSXimus).
- **J6, ESP-01S socket (left strip)**: the WiFi-only alternative to the screen. Its own 3.3 V from an **AMS1117-3.3** (U8) on the 5 V input (the Tang's 3.3 V is never loaded), 15 k pull-ups on EN/RST/IO0/IO2, 1 k in series on TXD. The module lies flat towards the front, 11 mm above U1/C6/C7. It shares the Tang UART (pins 27/28) with J4: **fit the ESP-01S or the C6 screen, never both**. TURBO is not wired to it. Firmware: ducasp's ESP8266-UNAPI at 859372 bps, flashed beforehand with a USB adapter.
- **USB-C power only** (CC pull-downs 5.1 k, no PD): 5 V / 3 A adapter. Tang pins 25 (HDMI CEC) and 26 (HPD) are left unconnected on purpose.
- Assembly plan: JLCPCB assembles the SMD side, the three USB-A and the J13 pin header (`fab/` has gerbers, BOM and rotation-corrected CPL); you solder the four female headers (2 × 1×20 8.5 mm, 2 × 1×9), the 1×6 pin header and, only if you want the ESP-01S option, the 2×4 female header; you put the **jumper on J13** (or wire the rocker switch) and, only if you need 3 A, solder an AO3401A on Q2.

## ES

- **85 × 56 mm, taladros RPi3 (M2.5), 2 capas**, planos de GND en las dos caras. ERC 0 errores, DRC 0 errores / 0 sin conectar.
- **Interruptor de encendido: sin puente no enciende.** Los 5 V del USB-C (`VIN_J3`) llegan a la placa (`VBUS_IN`) por un **P-MOSFET Q1 (AO3401A)** que gobierna la tira de 2 pines **J13** (`SW`, `GND`, esquina inferior izquierda, borde izquierdo). **Puente en J13 = ON** (la placa enciende al enchufarla), o dos cables Dupont a un interruptor basculante (interruptor cerrado = ON). Red de puerta: R20 100 k / C12 470 nF (puerta–fuente), C11 33 nF (puerta–drenador), R21 10 k (puerta–`SW`); **U9 (USBLC6)** protege la línea `SW`. Ningún condensador en `SW` ni condensador grande en `VIN_J3`. **Q2** es una segunda huella de AO3401A en paralelo, sin montar (para cargas cerca de 3 A). Los dos pares de contactos VBUS del USB-C llegan a Q1 (el derecho por dos vías y un puente por la cara inferior bajo las resistencias CC). El drenador de Q1 va a una isla de cobre unida con vías en las dos caras (su disipador). **Interruptor basculante:** balancín mini **KCD11-101** (2 pines, ON-OFF, lengüetas para soldar, a presión, bisel ≈ 10,5 × 15 mm); suelda medio cable Dupont hembra-hembra a cada lengüeta (con termorretráctil) y enchufa las dos hembras en J13 en lugar del puente. Va en el lateral izquierdo de la caja (`case/lower_left_interruptor.stl`).
- **Tang Nano 20K** en zócalo 2×20, atravesado: HDMI a ras del borde trasero, USB-C / microSD al frente. Se alimenta por su pin de 5 V a través de un diodo ideal **LM66100** (puedes enchufar el PC al Tang para el Gowin Programmer con la placa encendida).
- **RP2040-Zero** en zócalo 2×(1×9) (una RP2350-Zero entra en el mismo zócalo, pero no hay firmware para ella), con su USB-C accesible en el borde derecho para el BOOTSEL. Solo van 5 V (por un diodo ideal con límite de corriente **CH213K**), GND, **GP15 → pin 31 del Tang** (el hilo del teclado del MSXnano, con **R22 1 kΩ** en serie junto a la Zero) y los tres pares USB.
- **2 × USB-A traseros** con dos **root ports de Pico-PIO-USB**: J1 en GP26/GP27, J2 en GP28/GP29 (22 Ω en serie, 15 k a masa, ESD USBLC6). Sin chip hub. Teclado, mando o ratón en cualquier toma; sin hubs.
- **J5, USB-A interno** en el borde frontal derecho, con la boca hacia delante: un tercer root port PIO-USB en **GP0/GP1**, para el teclado de una caja con el teclado dentro (la [carcasa del MSXnano](https://github.com/Papipapito/MSXnano/tree/main/case)). Con el firmware PIO-USB el USB-C de la propia RP2040-Zero deja de ser host (TinyUSB no puede llevar a la vez el controlador nativo y el PIO), así que hace falta un puerto interno. Sus 22 Ω / 15 k / USBLC6 van entre las dos filas del zócalo de la Zero, debajo del módulo. Firmware: `rp2040_keyboard_placa.uf2` (tres root ports PIO-USB; con tres puertos TinyUSB necesita `CFG_TUH_HUB ≥ 2`).
- **J4 (1×6, frontal)** a la Waveshare **ESP32-C6-LCD-1.3-M** (la versión con los pines soldados) fuera de la placa: `5V · GND · NC · TX · RX · TURBO` = 5 V por CH213K, GND, —, Tang 27, Tang 28, Tang 29. Cinco cables Dupont hembra-hembra: 5V → 5V, GND → GND, TX (Tang 27) → GPIO17, RX (Tang 28) → GPIO16, TURBO (Tang 29) → GPIO3 (el mismo firmware y cableado de la C6 que en el MSXimus).
- **J6, zócalo ESP-01S (franja izquierda)**: la alternativa "solo WiFi" a la pantalla. Lleva su propio 3,3 V de un **AMS1117-3.3** (U8) desde la entrada de 5 V (el 3,3 V del Tang no se carga nunca), pull-ups de 15 k en EN/RST/IO0/IO2 y 1 k en serie en TXD. El módulo queda tumbado hacia el frontal, 11 mm por encima de U1/C6/C7. Comparte la UART del Tang (pines 27/28) con J4: **se monta el ESP-01S o la pantalla C6, nunca los dos**. TURBO no le llega. Firmware: ESP8266-UNAPI de ducasp a 859372 baudios, grabado antes con un adaptador USB.
- **USB-C solo alimentación** (5,1 k en CC, sin PD): fuente de 5 V / 3 A. Los pines 25 (CEC del HDMI) y 26 (HPD) del Tang se dejan sin conectar a propósito.
- Montaje: JLCPCB pone la parte SMD, los tres USB-A y la tira J13 (`fab/` lleva gerbers, BOM y CPL con rotaciones corregidas); tú sueldas los cuatro zócalos hembra (2 × 1×20 de 8,5 mm, 2 × 1×9), el header 1×6 y, solo si quieres la opción ESP-01S, el zócalo hembra 2×4; pones el **puente en J13** (o cableas el basculante) y, solo si necesitas 3 A, sueldas un AO3401A en Q2.

## Files / Ficheros

`msxnano_carrier.kicad_pro/.kicad_sch/.kicad_pcb` (KiCad 10) · `libs/` (symbols, footprints and 3D mock-ups of the sockets) · `msxnano_carrier_schematic.pdf` · `msxnano_carrier_pcb_top.pdf` / `_bottom.pdf` · `msxnano_carrier.step` · `render_*.png` / `_web.jpg` · **`fab/`**: `msxnano_carrier_gerbers.zip`, `msxnano_carrier_BOM_jlcpcb.csv`, `msxnano_carrier_CPL_jlcpcb.csv`, `generar_fab.py` (regenerates all of them with the CPL corrections)

## Parts / Piezas

| Ref | Part | LCSC | Who solders |
|---|---|---|---|
| R1–R4, R11, R12 | 22 Ω 0603 | C23345 | JLCPCB |
| R5–R8, R13, R14 | 15 kΩ 0603 (use ≤ 8.2 k for an RP2350 A2 stepping) | C22809 | JLCPCB |
| R15–R18 | 15 kΩ 0603, ESP-01 pull-ups | C22809 | JLCPCB |
| R19, R22 | 1 kΩ 0603, ESP-01 TXD series / keyboard line series (GP15 → Tang) | C21190 | JLCPCB |
| R20 | 100 kΩ 0603, power switch gate–source | C25803 | JLCPCB |
| R21 | 10 kΩ 0603, power switch gate–`SW` | C25804 | JLCPCB |
| R9, R10 | 5.1 kΩ 0603 | C23186 | JLCPCB |
| C1, C2, C3, C5, C9 | 22 µF 0805 | C45783 | JLCPCB |
| C4, C8 | 10 µF 0805 | C15850 | JLCPCB |
| C6, C7, C10 | 1 µF 0603 | C15849 | JLCPCB |
| C11 | 33 nF 50 V X7R 0603, power switch gate–drain | C21117 | JLCPCB |
| C12 | 470 nF 25 V X7R 0603, power switch gate–source | C1623 | JLCPCB |
| Q1 | AO3401A P-MOSFET (SOT-23), power switch | C15127 | JLCPCB |
| Q2 | AO3401A, parallel footprint of Q1, **not mounted** (3 A option) | C15127 | you / tú (optional) |
| U1 | LM66100DCKR (SC-70-6) | C2869734 | JLCPCB |
| U8 | AMS1117-3.3 (SOT-223), ESP-01 3.3 V | C6186 | JLCPCB |
| U2, U4 | CH213K (SOT-23) | C5456874 | JLCPCB |
| U5, U6, U7, U9 | USBLC6-2SC6 (U9 protects the `SW` line) | C2687116 | JLCPCB |
| J3 | USB-C 16P TYPE-C-31-M-12 | C165948 | JLCPCB |
| J1, J2, J5 | USB-A horizontal 902-131A1011D10100 (THT) | C2345 | JLCPCB (hand-solder service) |
| J13 | pin header 1×2 2.54 mm (power jumper / rocker switch) | C32713268 | JLCPCB (THT) |
| — | jumper for J13, or a KCD11-101 rocker switch + two Dupont wires | — | you / tú |
| J12 | 2 × female header 1×20, 8.5 mm | C2897383 | you / tú |
| U3 | 2 × female header 1×9, 8.5 mm | C2897372 | you / tú |
| J4 | pin header 1×6 2.54 mm | — | you / tú |
| J6 | female header 2×4, 8.5 mm (ESP-01S option) | C2977588 | you / tú |
| — | Tang Nano 20K, RP2040-Zero, ESP32-C6-LCD-1.3-M or ESP-01S | — | modules, not soldered |

> **CPL corrections (checked against the JLCPCB placement preview, 2026-09-23).** The CPL in `fab/` is NOT the raw KiCad position file: JLCPCB's models for these parts need different offsets than the usual rotation tables. If you regenerate it, re-apply: J3 (USB-C) rotation 180 and Mid Y −1.44 mm (−24.10); U1 (LM66100) 270; U2/U4 (CH213K) 180; J1/J2 (USB-A) Mid X −3.5 mm (69.0 / 93.2) and Mid Y +1.355 mm (−30.145), because JLC centres the model on the pin pattern while the KiCad footprint origin is pin 1; J5 is the same part turned round, so Mid X +3.5, Mid Y −1.355, rotation 0. U5/U6/U7, U8 and all passives are fine as exported. `fab/generar_fab.py` applies all of this. The parts new in rev B follow the JLCPCB footprint orientation (EasyEDA): Q1 rotation 0 (the same SOT-23 model as U2/U4), U9 rotation 90 (the same rule as U5–U7: KiCad rotation + 270), J13 rotation 270 with Mid X/Y at the middle of its two pins (21.8 / −66.27); Q1, U9 and J13 checked in the JLCPCB placement preview (2026-10-27).
> **Correcciones del CPL (comprobadas en la vista previa de JLCPCB, 23/09/2026).** El CPL de `fab/` NO es el fichero de posiciones de KiCad tal cual: J3 180° y −1,44 mm en Y; U1 270; U2/U4 180; J1/J2 −3,5 mm en X y +1,355 mm en Y; J5 (el mismo conector dado la vuelta) +3,5 en X, −1,355 en Y, rotación 0. `fab/generar_fab.py` las aplica todas. Las piezas nuevas de la rev B siguen la orientación de la huella de JLCPCB (EasyEDA): Q1 rotación 0 (el mismo modelo SOT-23 que U2/U4), U9 rotación 90 (la misma regla que U5–U7: rotación de KiCad + 270), J13 rotación 270 con Mid X/Y en el centro de sus dos pines (21,8 / −66,27); Q1, U9 y J13 comprobados en la vista previa de JLCPCB (27/10/2026).
