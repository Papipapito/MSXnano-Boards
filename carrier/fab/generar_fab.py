"""Genera los ficheros de fabricacion de la portadora MSXnano (rev B) para JLCPCB.

    gerbers + taladros (ZIP), BOM y CPL, con las correcciones del CPL comprobadas en la vista previa de JLCPCB.

Uso (hace falta el Python de KiCad, que trae pcbnew):
    "C:\\Program Files\\KiCad\\10.0\\bin\\python.exe" generar_fab.py

Lee ../msxnano_carrier.kicad_pcb y escribe en esta carpeta:
    gerbers/                         (capas, taladros y mapa de taladros, sin atributos X2 como en la rev A)
    msxnano_carrier_gerbers.zip      (los mismos 12 ficheros)
    msxnano_carrier_BOM_jlcpcb.csv
    msxnano_carrier_CPL_jlcpcb.csv

Variable de entorno opcional: KICAD_CLI = ruta de kicad-cli.exe.
Entran en BOM/CPL las huellas con campo LCSC que no son DNP ni estan excluidas de BOM/posiciones
(J4, J6, J12, U3 son zocalos/tiras que monta el usuario y Q2 es la huella en paralelo sin montar).
"""
import csv, os, re, shutil, subprocess, sys, zipfile, math
import pcbnew

AQUI = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.normpath(os.path.join(AQUI, "..", "msxnano_carrier.kicad_pcb"))
GERB = os.path.join(AQUI, "gerbers")
ZIP = os.path.join(AQUI, "msxnano_carrier_gerbers.zip")
BOM = os.path.join(AQUI, "msxnano_carrier_BOM_jlcpcb.csv")
CPL = os.path.join(AQUI, "msxnano_carrier_CPL_jlcpcb.csv")
KICAD_CLI = os.environ.get("KICAD_CLI", r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe")
CAPAS = "F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts"

# ------------------------------------------------------------------ correcciones del CPL por huella
# rot_add : se suma a la orientacion de KiCad (convencion de rotacion de JLCPCB para ese encapsulado)
# off     : desplazamiento del centro del modelo de JLCPCB respecto al origen de la huella de KiCad,
#           en el sistema del CPL (Y hacia arriba) con la huella a 0 grados; se gira con la huella.
# Todo comprobado en la vista previa del pedido del 28/09/2026 (J1/J2/J3/J5/U1/U2/U4/U5-U7/U8);
# Q1 (AO3401A, C15127), U9 (USBLC6, C2687116) y J13 (tira 1x2, C32713268) deducidos de la huella EasyEDA
# de JLCPCB: SOT-23 "BR" (igual que el CH213K) -> +180; SOT-23-6 "BL" (igual que U5-U7) -> +270;
# tira 1x2: origen en el centro de las dos patillas y patilla 1 a la izquierda a 0 grados -> +270.
FIX = {
    "SOT-23": dict(rot_add=180),                                  # U2, U4 (CH213K) y Q1/Q2 (AO3401A)
    "SOT-23-6": dict(rot_add=270),                                # U5, U6, U7, U9
    "SOT-363_SC-70-6": dict(rot_add=270),                         # U1
    "SOT-223-3_TabPin2": dict(rot_add=180),                       # U8
    "USB_C_Receptacle_HRO_TYPE-C-31-M-12": dict(rot_add=0, off=(0.0, 1.44)),          # J3: 180 y Mid Y -1,44
    "USB_A_Stewart_SS-52100-001_Horizontal": dict(rot_add=0, off=(3.5, -1.355)),      # J1/J2 (180): X -3,5 Y +1,355; J5 (0): X +3,5 Y -1,355
    "PinHeader_1x02_P2.54mm_Vertical": dict(rot_add=270, off=(0.0, -1.27)),           # J13
}

# orden de las lineas de la BOM (el que ya tenia la rev A, con las piezas nuevas al final de su familia)
ORDEN = ["22u", "10u", "1u", "470n", "33n", "USB-A", "USB-C 5V in", "PWR switch / jumper",
         "5.1k", "22R", "15k", "1k", "100k", "10k", "LM66100DCKR", "CH213K", "USBLC6-2SC6", "AMS1117-3.3", "AO3401A"]


def natural(ref):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", ref)]


def gerbers():
    if os.path.isdir(GERB):
        shutil.rmtree(GERB)
    os.makedirs(GERB)
    subprocess.run([KICAD_CLI, "pcb", "export", "gerbers", "--no-x2", "--check-zones", "--output", GERB,
                    "--layers", CAPAS, PCB], check=True)
    subprocess.run([KICAD_CLI, "pcb", "export", "drill", "--output", GERB + os.sep, "--format", "excellon",
                    "--drill-origin", "absolute", "--excellon-units", "mm",
                    "--generate-map", "--map-format", "gerberx2", PCB], check=True)
    ficheros = sorted(os.listdir(GERB))
    if os.path.exists(ZIP):
        os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in ficheros:
            z.write(os.path.join(GERB, f), f)
    return ficheros


def rot_norm(a):
    a = round(a) % 360
    return a


def bom_cpl():
    b = pcbnew.LoadBoard(PCB)
    grupos, filas_cpl = {}, []
    for f in b.GetFootprints():
        ref = f.GetReference()
        lcsc = next((fl.GetText() for fl in f.GetFields() if fl.GetName() == "LCSC"), "").strip()
        if not lcsc or f.IsDNP() or f.IsExcludedFromBOM() or f.IsExcludedFromPosFiles():
            continue
        fp = str(f.GetFPID().GetLibItemName())
        val = f.GetValue()
        grupos.setdefault((val, fp, lcsc), []).append(ref)
        # ---- CPL
        x, y = pcbnew.ToMM(f.GetPosition().x), pcbnew.ToMM(f.GetPosition().y)
        th = f.GetOrientationDegrees()
        fix = FIX.get(fp, {})
        rot = rot_norm(th + fix.get("rot_add", 0))
        mx, my = x, -y
        if "off" in fix:
            ox, oy = fix["off"]
            c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
            mx += ox * c - oy * s
            my += ox * s + oy * c
        capa = "Top" if f.GetLayer() == pcbnew.F_Cu else "Bottom"
        filas_cpl.append((ref, mx, my, capa, rot))
    # ---- BOM
    def clave(g):
        val = g[0][0]
        return (ORDEN.index(val) if val in ORDEN else len(ORDEN), val)
    with open(BOM, "w", newline="", encoding="ascii") as fh:
        w = csv.writer(fh)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC"])
        for (val, fp, lcsc), refs in sorted(grupos.items(), key=clave):
            w.writerow([val, ",".join(sorted(refs, key=natural)), fp, lcsc])
    # ---- CPL
    with open(CPL, "w", newline="", encoding="ascii") as fh:
        w = csv.writer(fh)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for ref, mx, my, capa, rot in sorted(filas_cpl, key=lambda r: natural(r[0])):
            w.writerow([ref, "%.4fmm" % mx, "%.4fmm" % my, capa, rot])
    return len(grupos), len(filas_cpl)


if __name__ == "__main__":
    fich = gerbers()
    print("gerbers + taladros:", len(fich), "ficheros ->", os.path.basename(ZIP))
    ng, nc = bom_cpl()
    print("BOM: %d lineas, CPL: %d piezas" % (ng, nc))
