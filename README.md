# MSXnano · Boards

**MSXnano board for the [MSXnano](https://github.com/Papipapito/MSXnano) (Sipeed Tang Nano 20K).**
**Placa MSXnano para el [MSXnano](https://github.com/Papipapito/MSXnano) (Sipeed Tang Nano 20K).**

*Made by MSX Barcelona · Creada por MSX Barcelona*

| | |
|:---:|:---:|
| ![MSXnano board assembled](carrier/render_assembled_web.jpg) | ![MSXnano board top](carrier/render_top_web.jpg) |
| *Assembled · Montada* | *Routing · Rutado* |

## 🇬🇧 English

[**`carrier/`**](carrier/): Raspberry Pi 3 size (85 × 56 mm), 2 layers. The Tang Nano 20K and an RP2040-Zero plug into sockets; no loose wires inside the case.

- **3 × USB-A**: two at the rear and one internal (for a case with the keyboard inside), driven by the RP2040-Zero (Pico-PIO-USB, no hub chip). Keyboard, gamepad or mouse in any port; two keyboards and two gamepads at once.
- **WiFi**: 1×6 header for the ESP32-C6-LCD-1.3 screen, or a socket for an ESP-01S (one or the other).
- **Power**: USB-C 5 V / 3 A.
- **Status**: rev B (power switch + jumper). Rev A was fabricated (JLCPCB) and tested on hardware with the MSXnano 2.1.1 core; rev B only adds the power switch and is not fabricated yet.
- **Firmware**: Tang = the standard MSXnano core, no changes. RP2040-Zero = `rp2040_keyboard_placa.uf2` from the MSXnano repository (`fpga/rp2040/`).
- **Power**: jumper on J13 = always on, or a KCD11-101 rocker switch on the side of the case.
- **Case**: the MSXnano printed case has two bases for this board in the MSXnano repository: `case/lower_left.stl` (no switch, jumper) and `case/lower_left_interruptor.stl` (hole for the KCD11-101 in the left side).

Details, parts and the JLCPCB fab package: [`carrier/README.md`](carrier/README.md).

## 🇪🇸 Español

[**`carrier/`**](carrier/): tamaño Raspberry Pi 3 (85 × 56 mm), 2 capas. El Tang Nano 20K y una RP2040-Zero van en zócalos; sin cables sueltos dentro de la caja.

- **3 × USB-A**: dos detrás y uno interno (para una caja con el teclado dentro), gobernados por la RP2040-Zero (Pico-PIO-USB, sin chip hub). Teclado, mando o ratón en cualquier toma; dos teclados y dos mandos a la vez.
- **WiFi**: tira 1×6 para la pantalla ESP32-C6-LCD-1.3, o zócalo para un ESP-01S (uno u otro).
- **Alimentación**: USB-C 5 V / 3 A.
- **Estado**: rev B (interruptor + puente). La rev A se fabricó (JLCPCB) y se probó en placa con el core 2.1.1 del MSXnano; la rev B solo añade el interruptor y aún no está fabricada.
- **Firmware**: Tang = el core normal del MSXnano, sin cambios. RP2040-Zero = `rp2040_keyboard_placa.uf2` del repositorio del MSXnano (`fpga/rp2040/`).
- **Encendido**: puente en J13 = siempre encendida, o un balancín KCD11-101 en el lateral de la caja.
- **Caja**: la caja impresa del MSXnano tiene dos bases para esta placa en el repositorio del MSXnano: `case/lower_left.stl` (sin interruptor, con el puente) y `case/lower_left_interruptor.stl` (agujero para el KCD11-101 en el lateral izquierdo).

Detalles, piezas y el paquete de fabricación de JLCPCB: [`carrier/README.md`](carrier/README.md).

---

Board design: **Papipapito** (MSX Barcelona). Third-party footprints and 3D models keep their own licenses.
*Diseño de la placa: **Papipapito** (MSX Barcelona). Las huellas y modelos 3D de terceros conservan su licencia.*
