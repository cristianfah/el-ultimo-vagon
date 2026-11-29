#!/usr/bin/env python3
"""Prueba barata del cap. 1 en Blockout: set fijo, cilindros con nariz y una cámara por plano.

Escribe un archivo de ops de Blockout (JSON) y un JSON con la tabla de planos.
Uso: python3 -I build_cap01.py <salida_ops.json> <salida_planos.json>
Después: canvas ops <salida_ops.json>

Convenciones de Blockout: metros, Y arriba, pivote abajo al centro, rotación en grados (Euler XYZ).
Convenciones nuestras: el tren avanza hacia +z. yaw 0 = mirando hacia +z; yaw 90 = mirando hacia +x.
"""
import json, math, sys

FPS = 24
OPS = []
def op(**k): OPS.append(k); return k

# ----------------------------------------------------------------------------------------------
# Colores (#rrggbb). Personajes: el color de su vestuario. Set: grises.
COL = {
    "martina": "#d4b98c",   # suéter avena
    "tomas":   "#23366b",   # chaqueta azul marino
    "diego":   "#9b9877",   # chaqueta de lona piedra (más verdosa que el avena de Martina)
    "carmen":  "#86b6d9",   # uniforme celeste
    "ivan":    "#5c3f2a",   # chaqueta de obrero café oscuro
    "hugo":    "#b0823c",   # bronce del revisor (azul marino se confundiría con Tomás)
    "hombre":  "#1f5fd1",   # camisa azul cobalto
    "esposa":  "#efe6cf",   # chaleco crema
    "lectora": "#8a3a46",   # abrigo burdeo
    "joven":   "#6f7d6a",   # parka verde gris
    "pasajero":"#7c7c7c",
    "captor":  "#9aa3aa",   # máscara gris lisa
    "infectado":"#262626",
    # set
    "piso": "#4e4c49", "muro": "#8d8a84", "techo": "#77746f", "asiento": "#a29e97",
    "puerta": "#6c6a66", "vidrio": "#c9d6dc", "maletin": "#3a2f25", "niebla": "#eeeeee",
    "tubo": "#f4fbff", "freno": "#b03a32", "cabina": "#7a7671", "pantalla": "#dcdcdc",
    "concreto": "#7d7b78", "silla": "#5c5c5c",
}

def add(type_, name, pos, color, **params):
    d = dict(op="add", type=type_, name=name, id=name, position=[round(v, 3) for v in pos], color=color)
    d.update(params); return op(**d)

# ----------------------------------------------------------------------------------------------
# SET FIJO
CAR_W, CAR_H = 2.8, 2.3
DOOR_W, DOOR_H = 0.8, 2.0
WIN = (0.36, 0.42, 1.42)   # ancho, alto, y inferior de la ventanita de las puertas

def car(prefix, x0, z0, z1, rows, facing_back_rows=(), windows=True):
    """Vagón de pasajeros entre z0 (cola) y z1 (frente). Asientos 2+2, pasillo central."""
    L = z1 - z0; zc = (z0 + z1) / 2
    add("box", f"{prefix}-piso", (x0, -0.02, zc), COL["piso"], w=CAR_W, h=0.02, d=L)
    add("box", f"{prefix}-techo", (x0, CAR_H, zc), COL["techo"], w=CAR_W, h=0.05, d=L)
    for side, sx in (("izq", -1), ("der", 1)):
        x = x0 + sx * (CAR_W / 2 + 0.03)
        add("box", f"{prefix}-muro-{side}-bajo", (x, 0, zc), COL["muro"], w=0.06, h=0.85, d=L)
        add("box", f"{prefix}-muro-{side}-alto", (x, 1.75, zc), COL["muro"], w=0.06, h=CAR_H - 1.75, d=L)
        if windows:   # pilares entre ventanas: las ventanas quedan como huecos oscuros (noche)
            z = z0 + 0.4
            while z < z1 - 0.3:
                add("box", f"{prefix}-pilar-{side}-{int((z - z0) * 10)}", (x, 0.85, z), COL["muro"], w=0.06, h=0.9, d=0.35)
                z += 1.9
        else:
            add("box", f"{prefix}-muro-{side}-medio", (x, 0.85, zc), COL["muro"], w=0.06, h=0.9, d=L)
    for i, z in enumerate(rows):
        back = z in facing_back_rows
        for side, sx in (("izq", -1), ("der", 1)):
            xs = x0 + sx * 0.775
            add("box", f"{prefix}-asiento-{side}-{i}", (xs, 0.25, z), COL["asiento"], w=0.9, h=0.2, d=0.5)
            zb = z + (0.25 if back else -0.25)
            add("box", f"{prefix}-respaldo-{side}-{i}", (xs, 0.45, zb), COL["asiento"], w=0.9, h=0.7, d=0.1)

def end_wall(name, x0, z, half_w=CAR_W / 2, h=CAR_H):
    """Muro de un extremo con el vano de la puerta (la puerta va aparte)."""
    side_w = half_w - DOOR_W / 2
    add("box", f"{name}-izq", (x0 - DOOR_W / 2 - side_w / 2, 0, z), COL["muro"], w=side_w, h=h, d=0.08)
    add("box", f"{name}-der", (x0 + DOOR_W / 2 + side_w / 2, 0, z), COL["muro"], w=side_w, h=h, d=0.08)
    add("box", f"{name}-dintel", (x0, DOOR_H, z), COL["muro"], w=DOOR_W, h=h - DOOR_H, d=0.08)

DOORS = {}
def door(name, x0, z, hinge_side, glass=False):
    """Puerta con ventanita (hueco). hinge_side -1: bisagra en -x; +1: en +x. Piezas animables juntas."""
    ww, wh, wy = WIN
    hx = x0 + hinge_side * DOOR_W / 2
    pieces = []  # (nombre, dx desde la bisagra hacia el centro, y, w, h)
    s = -hinge_side
    side_w = (DOOR_W - ww) / 2
    pieces.append(("a", s * side_w / 2, 0, side_w, DOOR_H))
    pieces.append(("b", s * (DOOR_W - side_w / 2), 0, side_w, DOOR_H))
    pieces.append(("c", s * DOOR_W / 2, 0, ww, wy))
    pieces.append(("d", s * DOOR_W / 2, wy + wh, ww, DOOR_H - wy - wh))
    names = []
    for p, dx, y, w, h in pieces:
        n = f"{name}-{p}"
        add("box", n, (hx + dx, y, z), COL["puerta"], w=w, h=h, d=0.05); names.append((n, dx, y))
    if glass:
        n = f"{name}-vidrio"
        add("box", n, (hx + s * DOOR_W / 2, wy, z), COL["vidrio"], w=ww, h=wh, d=0.01); names.append((n, s * DOOR_W / 2, wy))
    DOORS[name] = dict(hinge=(hx, z), pieces=names)

def door_keys(name, t, angle, ease="easeInOut"):
    """Gira la puerta 'angle' grados sobre su bisagra (y), en el tiempo de acción t."""
    d = DOORS[name]; hx, hz = d["hinge"]; a = math.radians(angle)
    for n, dx, y in d["pieces"]:
        x = hx + dx * math.cos(a); zz = d["hinge"][1] - dx * math.sin(a)
        op(op="anim.key", id=n, t=round(t, 3), position=[round(x, 3), y, round(zz, 3)], rotation=[0, angle, 0], ease=ease)

# --- Vagón 5 (x=0): z de -9 (cola, puerta trasera hacia el fuelle) a +9 (frente, puerta delantera)
V5_ROWS = [round(-8 + 0.95 * k, 2) for k in range(18)]
MT_Z = -3.25                         # fila de Martina y Tomás (asientos mirando a +z)
car("v5", 0, -9, 9, V5_ROWS, facing_back_rows=(-2.3,))
end_wall("v5-frente", 0, 9); door("v5-puerta-delantera", 0, 9, -1)
end_wall("v5-cola", 0, -9); door("v5-puerta-trasera", 0, -9, +1)
add("box", "v5-vestibulo-piso", (0, -0.02, 11), COL["piso"], w=1.4, h=0.02, d=4)
# --- Fuelle: z de -9 a -11.5, angosto
add("box", "fuelle-piso", (0, -0.02, -10.25), COL["piso"], w=1.4, h=0.02, d=2.5)
add("box", "fuelle-techo", (0, 2.1, -10.25), COL["techo"], w=1.4, h=0.05, d=2.5)
add("box", "fuelle-muro-izq", (-0.73, 0, -10.25), COL["muro"], w=0.06, h=2.1, d=2.5)
add("box", "fuelle-muro-der", (0.73, 0, -10.25), COL["muro"], w=0.06, h=2.1, d=2.5)
# --- Último vagón: z de -11.5 (su única puerta) a -21.5 (pared trasera). Asientos 2+2 mirando a la puerta (+z)
UV_ROWS = [round(-14.0 - 0.95 * k, 2) for k in range(6)]
car("uv", 0, -21.5, -11.5, UV_ROWS)
end_wall("uv-frente", 0, -11.5); door("uv-puerta", 0, -11.5, -1)   # bisagra en -x; cerradura y manija en +x
add("box", "uv-placa-cerradura", (0.33, 0.95, -11.47), "#a07c3c", w=0.07, h=0.22, d=0.02)
add("box", "uv-tubo-frio", (0, 2.12, -11.62), COL["tubo"], w=0.6, h=0.05, d=0.08)
add("box", "uv-freno-emergencia", (-0.75, 1.25, -11.56), COL["freno"], w=0.12, h=0.25, d=0.06)
add("box", "uv-pared-trasera-izq", (-0.95, 0, -21.5), COL["muro"], w=0.9, h=CAR_H, d=0.08)
add("box", "uv-pared-trasera-der", (0.95, 0, -21.5), COL["muro"], w=0.9, h=CAR_H, d=0.08)
add("box", "uv-pared-trasera-bajo", (0, 0, -21.5), COL["muro"], w=1.0, h=1.0, d=0.08)
add("box", "uv-pared-trasera-alto", (0, 1.8, -21.5), COL["muro"], w=1.0, h=0.5, d=0.08)
add("box", "uv-cabina-revisor", (-0.85, 0, -20.55), COL["cabina"], w=1.1, h=2.2, d=1.7)
# --- Vagón 2 (x=12): mismo módulo. Pareja en la fila z=0.55, lado -x (ventana en -x).
X2 = 12.0
V2_ROWS = V5_ROWS
car("v2", X2, -9, 9, V2_ROWS)
end_wall("v2-cola", X2, -9); door("v2-puerta-fondo", X2, -9, +1)
end_wall("v2-frente", X2, 9); door("v2-puerta-frente", X2, 9, -1)
CP_Z = 0.55
add("box", "maletin", (X2 - 0.45, 0, CP_Z), COL["maletin"], w=0.42, h=0.11, d=0.33)
add("cylinder", "niebla", (X2 - 0.88, 0, CP_Z), COL["niebla"], r=0.5, h=0.04, scale=[0.02, 0.02, 0.02])
# --- Cuarto del rapto (x=-14): concreto, silla sin brazos, pantalla en el muro +x
XR, ZR = -14.0, 0.0
add("box", "rapto-piso", (XR, -0.02, ZR), COL["concreto"], w=4, h=0.02, d=4)
for n, p, s in (("n", (XR, 0, ZR + 2), (4, 2.6, 0.1)), ("s", (XR, 0, ZR - 2), (4, 2.6, 0.1)),
                ("o", (XR - 2, 0, ZR), (0.1, 2.6, 4)), ("e", (XR + 2, 0, ZR), (0.1, 2.6, 4))):
    add("box", f"rapto-muro-{n}", p, COL["concreto"], w=s[0], h=s[1], d=s[2])
add("box", "rapto-silla", (XR, 0, ZR - 0.15), COL["silla"], w=0.45, h=0.45, d=0.45)
add("box", "rapto-silla-respaldo", (XR, 0.45, ZR - 0.36), COL["silla"], w=0.45, h=0.5, d=0.04)
add("box", "rapto-pantalla", (XR + 1.93, 1.0, ZR + 0.6), COL["pantalla"], w=0.04, h=0.75, d=1.25)
add("box", "rapto-cenital", (XR, 2.5, ZR - 0.1), COL["tubo"], w=0.25, h=0.04, d=0.25)
add("box", "maletin-rapto", (XR + 0.3, 1.0, ZR + 0.75), COL["maletin"], w=0.42, h=0.11, d=0.33)

op(op="env", background="#18181b", ground=False, grid=False, fog=0, sun=[3, 10, 6])
op(op="meta", name="cap01-prueba-barata", width=720, height=1280)

# ----------------------------------------------------------------------------------------------
# PLANOS (en orden; duración = acción + 0,5 s). La hora de inicio de cada plano en el tiempo de acción
# es la suma de los anteriores: el capítulo entero es una sola acción continua y cada plano la mira.
SHOTS = []   # dict(id, dur, cam keys...)
def shot(sid, dur, keys, **info):
    SHOTS.append(dict(id=sid, dur=dur, keys=keys, **info))

def K(t, pos, tgt, lens=35, ease="easeInOut", shudder=None):
    return dict(t=t, pos=pos, tgt=tgt, lens=lens, ease=ease, shudder=shudder)

def F(subj, az, W, lens, cam_y, tgt_y=None, aim_dx=0.0):
    """Cámara a la distancia que da un ancho de cuadro W (m) con ese lente en 9:16 (sensor 20,25 mm de ancho).
    subj = (x, z) del sujeto; az = de dónde mira la cámara (grados; 0 = desde +z, 90 = desde +x).
    aim_dx corre la mira a lo ancho del cuadro (m, + hacia la derecha del cuadro) para componer en tercios."""
    D = W * lens / 20.25; a = math.radians(az)
    cx, cz = subj[0] + math.sin(a) * D, subj[1] + math.cos(a) * D
    fx, fz = -math.sin(a), -math.cos(a); rx, rz = -fz, fx
    tx, tz = subj[0] + rx * aim_dx, subj[1] + rz * aim_dx
    return (round(cx, 3), cam_y, round(cz, 3)), (round(tx, 3), tgt_y if tgt_y is not None else cam_y, round(tz, 3))

def still(sid, dur, cam, tgt, lens, **kw):
    shot(sid, dur, [K(0, cam, tgt, lens, "linear", kw.get("shudder")), K(dur, cam, tgt, lens)])

# Bloque 0 · vagón 2
c, t = F((X2, CP_Z + 0.75), 0, 0.45, 85, 1.5)
shot("b0_p1", 1.2, [K(0, c, t, 85, "linear"), K(1.2, (c[0] + 0.02, c[1] - 0.01, c[2]), t, 85)])
still("b0_p2", 1.8, (X2 + 0.12, 0.16, CP_Z - 1.35), (X2 - 0.7, 0.1, CP_Z), 30)
shot("b0_p3", 1.5, [K(0, (X2 - 0.72, 1.35, CP_Z + 2.15), (X2 - 0.8, 1.05, CP_Z), 35, "hold"),
                    K(0.55, (X2 - 0.72, 1.35, CP_Z + 2.15), (X2 - 0.8, 1.05, CP_Z), 35, "easeOut"),
                    K(0.85, (X2 - 0.72, 1.35, CP_Z + 2.15), (X2 - 0.1, 1.3, CP_Z + 0.75), 35, "linear"),
                    K(1.5, (X2 - 0.71, 1.35, CP_Z + 2.15), (X2 - 0.1, 1.3, CP_Z + 0.75), 35)])
still("b0_p4", 1.5, (X2 - 0.12, 0.42, CP_Z + 0.55), (X2 - 0.05, 0.95, -6.0), 28)
# Bloque 1
c, t = F((X2, -8.62), 0, 0.75, 50, 1.25, 1.05)
still("b1_p1", 0.8, c, t, 50)
c2, t2 = F((XR, ZR - 0.05), 0, 0.65, 50, 0.95, 0.6)
still("b1_f1", 0.7, c2, t2, 50)
shot("b1_f2", 0.7, [K(0, (XR - 0.75, 1.95, ZR + 1.55), (XR + 0.05, 0.75, ZR), 32, "linear"), K(0.7, (XR - 0.73, 1.93, ZR + 1.5), (XR + 0.05, 0.75, ZR), 32)])
shot("b1_f3", 0.8, [K(0, (XR - 0.1, 1.38, ZR + 0.6), (XR + 1.95, 1.38, ZR + 0.6), 40, "linear"), K(0.8, (XR + 0.05, 1.38, ZR + 0.6), (XR + 1.95, 1.38, ZR + 0.6), 40)])
still("b1_p2", 1.0, c, t, 50)
# Bloque 2 · vagón 5
still("b2_p1", 3.5, (-0.78, 1.32, MT_Z + 1.75), (-0.78, 0.98, MT_Z), 28)
still("b2_p2", 1.0, (-0.85, 1.15, MT_Z + 1.0), (-0.98, 0.55, MT_Z + 0.15), 50)
ca, ta = F((-0.55, MT_Z), -25, 0.75, 50, 1.32, 1.12)
cb, tb = F((-0.55, MT_Z), -25, 0.66, 50, 1.32, 1.12)
shot("b2_p3", 3.0, [K(0, ca, ta, 50, "hold"), K(0.25, ca, ta, 50, "easeInOut"), K(2.4, cb, tb, 50, "linear"), K(3.0, cb, tb, 50)])
c, t = F((-1.0, MT_Z), 25, 0.7, 50, 1.32, 1.12, aim_dx=0.12)
still("b2_p4", 4.0, c, t, 50)
# Bloque 3 · vagón 2
still("b3_p1", 1.3, (X2 + 0.12, 0.16, CP_Z - 1.35), (X2 - 0.7, 0.1, CP_Z), 30)
shot("b3_p2", 1.5, [K(0, (X2 + 0.08, 0.35, CP_Z + 0.75), (X2 - 0.95, 0.08, CP_Z), 28, "easeInOut"),
                    K(1.5, (X2 + 0.08, 0.45, CP_Z + 0.75), (X2 - 0.95, 0.6, CP_Z), 28)])
still("b3_p3", 2.2, (X2 - 0.76, 1.35, CP_Z + 2.05), (X2 - 0.78, 1.0, CP_Z), 32)
c, t = F((X2 - 1.0, CP_Z), 0, 0.6, 65, 1.25, 1.15, aim_dx=-0.1)
still("b3_p4", 1.5, c, t, 65)
still("b3_p5", 1.0, (X2 - 0.7, 1.3, CP_Z + 1.85), (X2 - 0.7, 1.0, CP_Z), 30,
      shudder={"jerks": 5, "amount": 12, "shape": "jerk", "over": "fade", "from": 0.4, "to": 1})
shot("b3_p6", 1.5, [K(0, (X2 + 0.15, 1.55, CP_Z + 3.3), (X2 - 0.75, 1.0, CP_Z), 28, "hold"),
                    K(0.3, (X2 + 0.15, 1.55, CP_Z + 3.3), (X2 - 0.75, 1.0, CP_Z), 28, "easeOut"),
                    K(0.75, (X2 + 0.15, 1.55, CP_Z + 3.3), (X2 + 0.9, 1.3, -2.3), 28, "linear"),
                    K(1.5, (X2 + 0.14, 1.55, CP_Z + 3.28), (X2 + 0.9, 1.3, -2.3), 28)])
# Bloque 4 · vagón 5
still("b4_p1", 1.8, (0.25, 1.2, MT_Z - 0.3), (0.05, 1.25, 9), 28)
c, t = F((-1.0, MT_Z), 15, 0.6, 65, 1.18, 1.12, aim_dx=0.1)
still("b4_p2", 1.5, c, t, 65)
still("b4_p3", 1.2, (0.4, 1.75, 7.2), (-0.2, 0.9, -6), 24)
shot("b4_p4", 1.5, [K(0, (0.0, 1.62, 6.6), (0.0, 1.62, 9), 40, "hold"),
                    K(0.55, (0.0, 1.62, 6.6), (0.0, 1.62, 9), 40, "easeOut"),
                    K(0.8, (0.0, 1.62, 7.5), (0.0, 1.62, 9), 40, "linear"),
                    K(1.5, (0.0, 1.62, 7.5), (0.0, 1.62, 9), 40)])
shot("b4_p5", 3.0, [K(0, (0.15, 1.45, MT_Z + 1.4), (0.0, 1.6, 9), 28, "easeInOut"),
                    K(0.35, (0.15, 1.45, MT_Z + 1.4), (0.0, 1.55, -9), 28, "easeOut"),
                    K(3.0, (0.12, 1.45, MT_Z + 1.3), (0.0, 1.55, -9), 30)])
shot("b4_p6", 2.0, [K(0, (0.05, 1.6, -6.0), (0.0, 1.15, 2), 28, "linear", {"jerks": 8, "amount": 6, "shape": "wobble", "over": "even"}),
                    K(2.0, (0.05, 1.6, -8.4), (0.0, 1.15, 0), 28)])
# Bloque 5 · fuelle
LOCK = (0.33, 1.05, -11.47)
LOCK_CAM = (0.55, 1.28, -10.5)
still("b5_p1", 1.3, LOCK_CAM, LOCK, 40)
still("b5_p2", 1.5, (0.25, 1.75, -11.35), (0.0, 1.2, -8.0), 20, shudder={"jerks": 4, "amount": 4, "shape": "wobble", "over": "even"})
still("b5_p3", 1.0, (-0.35, 1.78, -10.6), (0.0, 1.62, -9.0), 26, shudder={"jerks": 4, "amount": 10, "shape": "jerk", "over": "fade", "from": 0.15, "to": 0.7})
still("b5_p4", 1.5, (-0.5, 1.5, -10.75), (-0.15, 1.25, -9.25), 28)
still("b5_p5", 1.0, (-0.15, 1.55, -9.75), (-0.2, 1.55, -9.0), 50)
still("b5_p6", 1.5, LOCK_CAM, LOCK, 40)
shot("b5_p7", 1.2, [K(0, (0.1, 1.5, -13.3), (0.0, 1.3, -11.0), 24, "linear"), K(1.2, (0.1, 1.5, -14.5), (0.0, 1.3, -11.0), 24)])
still("b5_p8", 1.3, (0.95, 1.3, -12.65), (0.25, 1.1, -11.5), 32)
still("b5_p9", 1.0, (0.0, 1.65, -12.6), (0.0, 1.65, -11.5), 45, shudder={"jerks": 3, "amount": 8, "shape": "jerk", "over": "fade", "from": 0.3, "to": 0.7})
# Bloque 6 · último vagón
still("b6_p1", 2.0, (0.05, 1.15, -19.6), (0.0, 1.35, -11.5), 26)
c, t = F((-0.6, -12.9), 8, 0.6, 40, 1.4, 1.3)
still("b6_p2", 1.5, c, t, 40)
still("b6_p3", 2.0, (0.05, 1.45, -11.65), (0.05, 1.32, -13.3), 28)
# Bloque 7 · Diego
shot("b7_p1", 0.8, [K(0, (0.15, 1.6, -16.0), (0.0, 1.55, -11.5), 35, "linear"), K(0.8, (0.14, 1.61, -15.95), (0.0, 1.55, -11.5), 35)])
shot("b7_p2", 3.6, [K(0, (0.05, 1.65, -13.2), (0.0, 1.66, -11.5), 40, "easeInOut"), K(3.6, (0.03, 1.65, -12.35), (0.0, 1.66, -11.5), 40)])
c, t = F((0.35, -13.2), -8, 0.7, 40, 1.45, 1.4, aim_dx=-0.12)
still("b7_p3", 2.9, c, t, 40)
c, t = F((-0.25, -13.3), 8, 0.7, 40, 1.5, 1.45, aim_dx=0.12)
still("b7_p4", 2.7, c, t, 40)
still("b7_p5", 1.2, (0.05, 1.65, -12.7), (0.0, 1.66, -11.5), 45, shudder={"jerks": 3, "amount": 3, "shape": "wobble", "over": "even"})
c, t = F((0.35, -13.2), -12, 0.62, 40, 1.42, 1.38, aim_dx=-0.1)
still("b7_p6", 2.0, c, t, 40)

START = {}
t = 0.0
for s in SHOTS:
    START[s["id"]] = round(t, 4); t += s["dur"]
TOTAL = round(t, 3)
def T(sid, rel): return round(START[sid] + rel, 4)

# ----------------------------------------------------------------------------------------------
# PERSONAJES: cilindro (altura real) + cono de nariz. Claves en tiempo de acción.
R_BODY = 0.2
CAST = {}
def person(name, color, h):
    CAST[name] = dict(color=color, h=h, keys=[])
def at(name, t, x, z, yaw=0, h=None, ease="easeInOut", hold=False):
    c = CAST[name]
    c["keys"].append(dict(t=round(t, 4), x=x, z=z, yaw=yaw, h=h if h is not None else c["h"], ease="hold" if hold else ease))

SEAT = 1.28   # altura de la cabeza de alguien sentado
person("martina", COL["martina"], 1.65); person("tomas", COL["tomas"], 1.78); person("carmen", COL["carmen"], 1.58)
person("ivan", COL["ivan"], 1.85); person("hugo", COL["hugo"], 1.72); person("diego", COL["diego"], 1.78)
person("hombre", COL["hombre"], 1.75); person("esposa", COL["esposa"], 1.62); person("lectora", COL["lectora"], 1.64)
person("joven", COL["joven"], 1.76); person("martina_rapto", COL["martina"], 1.65); person("captor", COL["captor"], 1.82)
for i in range(4): person(f"pas{i}", COL["pasajero"], 1.72)
for i in range(5): person(f"inf{i}", COL["infectado"], 1.75)

# --- vagón 2 (bloques 0 y 3)
at("hombre", 0, X2 - 1.0, CP_Z, 0, SEAT); at("esposa", 0, X2 - 0.55, CP_Z, -20, SEAT)
at("lectora", 0, X2 + 1.0, -2.3, -10, SEAT); at("joven", 0, X2 + 0.55, -0.4, 0, SEAT)
at("pas0", 0, X2 - 0.55, -5.15, 0, SEAT)
# Martina: de pie en el pasillo junto al asiento, mirando hacia el asiento (-x); sus ojos recorren el pasillo
at("martina", 0, X2 + 0.0, CP_Z + 0.75, -90)
at("martina", T("b0_p1", 0.35), X2 + 0.0, CP_Z + 0.75, -60); at("martina", T("b0_p1", 0.8), X2 + 0.0, CP_Z + 0.75, -120)
at("martina", T("b0_p2", 0.0), X2 + 0.0, CP_Z + 0.75, -90)
at("martina", T("b0_p3", 0.0), X2 + 0.05, CP_Z + 0.75, -90)
at("martina", T("b0_p3", 1.5), X2 + 0.05, CP_Z + 0.75, -110)
at("martina", T("b0_p4", 0.0), X2 + 0.0, CP_Z - 0.45, 180)
at("martina", T("b0_p4", 1.5), X2 + 0.0, -1.7, 180, hold=True)
# el hombre se remueve en b0_p3 (la cabeza resbala por el vidrio)
at("hombre", T("b0_p3", 0.25), X2 - 1.0, CP_Z, 0, SEAT); at("hombre", T("b0_p3", 0.55), X2 - 1.05, CP_Z, -15, SEAT)
# lectora da vuelta una página (gira apenas la cabeza) en b0_p4
at("lectora", T("b0_p4", 0.6), X2 + 1.0, -2.3, -10, SEAT); at("lectora", T("b0_p4", 0.9), X2 + 1.0, -2.3, 5, SEAT)
# maletín: lo empuja bajo el asiento (se traba y entra con la bota)
op(op="anim.key", id="maletin", t=T("b0_p2", 0.15), position=[X2 - 0.45, 0, CP_Z], ease="easeIn")
op(op="anim.key", id="maletin", t=T("b0_p2", 0.7), position=[X2 - 0.7, 0, CP_Z], ease="linear")
op(op="anim.key", id="maletin", t=T("b0_p2", 1.0), position=[X2 - 0.72, 0, CP_Z], ease="easeOut")
op(op="anim.key", id="maletin", t=T("b0_p2", 1.3), position=[X2 - 0.88, 0, CP_Z], ease="linear")
# --- bloque 1: Martina contra la puerta del fondo del vagón 2
at("martina", T("b1_p1", 0.0), X2, -8.62, 0)
at("martina", T("b1_p2", 0.45), X2, -8.62, 0)
at("martina", T("b1_p2", 0.7), X2, -8.62, 180)
at("martina", T("b1_p2", 1.0), X2, -8.75, 180, hold=True)
door_keys("v2-puerta-fondo", T("b1_p2", 0.75), 0, "easeIn"); door_keys("v2-puerta-fondo", T("b1_p2", 1.0), -35)
# cuarto del rapto
at("martina_rapto", 0, XR, ZR - 0.05, 0, SEAT)
at("captor", 0, XR + 0.95, ZR + 1.1, 225)
at("captor", T("b1_f2", 0.0), XR + 0.95, ZR + 1.1, 225)
at("captor", T("b1_f2", 0.5), XR + 0.2, ZR + 0.75, 185)
op(op="anim.key", id="maletin-rapto", t=T("b1_f2", 0.0), position=[XR + 0.25, 1.05, ZR + 1.1], ease="easeInOut")
op(op="anim.key", id="maletin-rapto", t=T("b1_f2", 0.6), position=[XR, 0.62, ZR + 0.12], ease="easeInOut")

# --- bloque 2: vagón 5
at("tomas", 0, -0.55, MT_Z, 0, SEAT)
at("carmen", 0, -0.55, 0.55, 0, SEAT); at("ivan", 0, 1.0, 1.5, 0, SEAT)
at("pas1", 0, 0.55, 7.05, 0, SEAT); at("pas2", 0, -1.0, 4.2, 0, SEAT); at("pas3", 0, 1.0, -6.1, 0, SEAT)
at("martina", T("b2_p1", 0.0), -1.0, MT_Z + 0.25, 10, 1.6)
at("martina", T("b2_p1", 0.45), -1.0, MT_Z, 0, SEAT)
at("tomas", T("b2_p1", 0.0), -0.55, MT_Z, -35, SEAT)
at("martina", T("b2_p1", 2.0), -1.0, MT_Z, 0, SEAT); at("martina", T("b2_p1", 2.3), -1.0, MT_Z, -10, SEAT)
at("tomas", T("b2_p3", 0.0), -0.55, MT_Z, -55, SEAT)
at("martina", T("b2_p4", 0.0), -1.0, MT_Z, 5, SEAT)
# --- bloque 4: el grito
at("pas1", T("b4_p1", 0.25), 0.55, 7.05, 0, SEAT); at("pas1", T("b4_p1", 0.55), 0.5, 7.0, 15, 1.72)
at("ivan", T("b4_p1", 0.6), 1.0, 1.5, 0, SEAT); at("ivan", T("b4_p1", 1.0), 0.75, 1.5, -15, 1.85)
at("carmen", T("b4_p1", 1.0), -0.55, 0.55, 0, SEAT); at("carmen", T("b4_p1", 1.35), -0.55, 0.55, 20, SEAT)
at("martina", T("b4_p2", 0.2), -1.0, MT_Z, 5, SEAT); at("martina", T("b4_p2", 0.6), -1.0, MT_Z, 30, SEAT)
at("tomas", T("b4_p2", 0.5), -0.55, MT_Z, 0, SEAT); at("tomas", T("b4_p2", 0.9), -0.55, MT_Z, -60, SEAT)
# infectados: en el vestíbulo delantero; se estrellan contra la ventanita (b4_p4) y revientan la puerta (b4_p6)
for i in range(5):
    at(f"inf{i}", 0, -0.3 + 0.3 * (i % 3), 13.0 + 0.6 * i, 180)
at("inf0", T("b4_p4", 0.0), 0.0, 11.5, 180); at("inf0", T("b4_p4", 0.6), 0.0, 9.25, 180, ease="easeIn")
at("inf1", T("b4_p4", 0.1), 0.3, 12.2, 180); at("inf1", T("b4_p4", 0.8), 0.25, 9.6, 180, ease="easeIn")
# b4_p5: Hugo entra por la puerta trasera; todos giran hacia él, en ola
door_keys("v5-puerta-trasera", T("b4_p5", -0.1), 0); door_keys("v5-puerta-trasera", T("b4_p5", 0.15), 95, "easeOut")
at("hugo", 0, 0.0, -10.2, 0)
at("hugo", T("b4_p5", 0.0), 0.0, -9.6, 0); at("hugo", T("b4_p5", 0.5), 0.0, -8.45, 0, ease="easeOut")
for name, x, z, dt in (("tomas", -0.55, MT_Z, 0.15), ("martina", -1.0, MT_Z, 0.3), ("carmen", -0.55, 0.55, 0.45),
                       ("ivan", 0.75, 1.5, 0.2), ("pas2", -1.0, 4.2, 0.55), ("pas3", 1.0, -6.1, 0.05)):
    hh = CAST[name]["h"] if name == "ivan" else SEAT
    at(name, T("b4_p5", dt), x, z, CAST[name]["keys"][-1]["yaw"], hh)
    at(name, T("b4_p5", dt + 0.35), x, z, 180 if name != "pas3" else 170, hh)
at("hugo", T("b4_p5", 2.6), 0.0, -8.45, 0); at("hugo", T("b4_p5", 3.0), 0.55, -8.55, -40)
# b4_p6: estampida hacia la puerta trasera; la delantera revienta y entran los infectados
for name, x0, z0, x1, z1, d0 in (("tomas", -0.55, MT_Z, -0.05, -6.0, 0.0), ("martina", -1.0, MT_Z, 0.12, -5.5, 0.08),
                                  ("carmen", -0.55, 0.55, -0.05, -5.2, 0.0), ("ivan", 0.75, 1.5, 0.1, -4.5, 0.0),
                                  ("pas2", -1.0, 4.2, -0.05, -2.0, 0.2)):
    at(name, T("b4_p6", 0.0), x0 + (0.4 if x0 < 0 else -0.4) * 0.6, z0 - 0.4, 180, CAST[name]["h"])
    at(name, T("b4_p6", 2.0), x1, z1 - 0.0, 180, CAST[name]["h"], ease="linear")
at("martina", T("b4_p6", 0.9), -0.05, -4.9, 180, ease="linear"); at("martina", T("b4_p6", 1.2), 0.0, -5.3, 20, ease="linear")
at("martina", T("b4_p6", 1.5), 0.05, -5.6, 180, ease="linear")
door_keys("v5-puerta-delantera", T("b4_p6", 0.95), 0, "linear"); door_keys("v5-puerta-delantera", T("b4_p6", 1.05), -100, "easeOut")
for i in range(3):
    at(f"inf{i}", T("b4_p6", 1.0 + 0.15 * i), -0.1 + 0.2 * i, 9.6, 180)
    at(f"inf{i}", T("b4_p6", 2.0), -0.1 + 0.2 * i, 5.0 - 0.8 * i, 180, ease="linear")

# --- bloque 5: fuelle. El grupo aparece en el fuelle (corte).
B5 = START["b5_p1"]
for name, x, z, yaw in (("hugo", -0.02, -11.1, 160), ("tomas", -0.3, -10.45, 180), ("martina", 0.15, -10.2, 180),
                        ("ivan", 0.25, -9.6, 0), ("carmen", -0.3, -9.75, 0)):
    at(name, B5 - 0.04, CAST[name]["keys"][-1]["x"], CAST[name]["keys"][-1]["z"], CAST[name]["keys"][-1]["yaw"], CAST[name]["h"], hold=True)
    at(name, B5, x, z, yaw)
door_keys("v5-puerta-trasera", B5 - 0.04, 95, "hold"); door_keys("v5-puerta-trasera", B5, 70)
door_keys("v5-puerta-trasera", T("b5_p2", 0.15), 70, "easeIn"); door_keys("v5-puerta-trasera", T("b5_p2", 0.35), 0, "easeOut")
for i in range(3):   # los infectados corren por el vagón 5 hacia la puerta del fuelle
    at(f"inf{i}", B5, -0.1 + 0.2 * i, -2.0 - 0.8 * i, 180)
    at(f"inf{i}", T("b5_p2", 1.4), -0.3 + 0.3 * i, -8.0 - 0.25 * i, 180, ease="linear")
# Hugo fuerza la llave (se mece)
for k, dx in enumerate((0.0, 0.05, -0.03, 0.05, 0.0)):
    at("hugo", T("b5_p1", 0.25 * k), -0.02 + dx, -11.1, 160)
# Iván cierra la puerta y empuja al grupo; Carmen queda última, de espaldas a la puerta del vagón 5
at("ivan", T("b5_p2", 0.35), 0.25, -9.55, 0); at("ivan", T("b5_p2", 0.6), 0.25, -9.7, 180)
at("ivan", T("b5_p2", 1.4), 0.25, -10.15, 180)
at("tomas", T("b5_p2", 0.6), -0.3, -10.45, 180); at("tomas", T("b5_p2", 1.4), -0.3, -10.75, 180)
at("martina", T("b5_p2", 0.6), 0.15, -10.2, 180); at("martina", T("b5_p2", 1.4), 0.12, -10.55, 180)
at("carmen", T("b5_p2", 0.6), -0.3, -9.75, 0); at("carmen", T("b5_p2", 1.4), -0.25, -9.4, 180)
# b5_p3: el brazo rompe el vidrio y la agarra; vidrio fuera
at("inf0", T("b5_p3", 0.0), 0.0, -8.4, 180); at("inf0", T("b5_p3", 0.15), 0.0, -8.88, 180, ease="easeIn")
at("carmen", T("b5_p3", 0.2), -0.25, -9.4, 180); at("carmen", T("b5_p3", 0.55), -0.15, -9.22, 160)
# b5_p4: choca contra la puerta rota; Iván la arranca
at("carmen", T("b5_p4", 0.3), -0.15, -9.2, 170); at("carmen", T("b5_p4", 0.9), -0.15, -9.25, 170)
at("ivan", T("b5_p4", 0.6), 0.1, -9.75, 0); at("ivan", T("b5_p4", 1.2), 0.2, -10.2, 180)
at("carmen", T("b5_p4", 1.25), -0.2, -9.9, 180, ease="easeIn")
at("inf0", T("b5_p4", 1.0), 0.0, -8.88, 180); at("inf0", T("b5_p4", 1.3), 0.0, -8.7, 180)
# b5_p6: la llave gira; Hugo empuja la puerta con el hombro
at("hugo", T("b5_p6", 0.6), -0.02, -11.1, 160); at("hugo", T("b5_p6", 1.2), 0.05, -11.45, 180)
door_keys("uv-puerta", T("b5_p6", 0.7), 0, "easeIn"); door_keys("uv-puerta", T("b5_p6", 1.3), 75, "easeOut")
# b5_p7: el grupo entra en tropel al último vagón; la cámara retrocede
P7 = START["b5_p7"]
for name, x0, z0, x1, z1, d in (("tomas", -0.25, -11.2, -0.2, -12.9, 0.0), ("martina", 0.1, -11.0, 0.3, -12.7, 0.1),
                                ("ivan", 0.1, -10.6, -0.1, -12.2, 0.35), ("carmen", -0.15, -10.4, -0.5, -12.45, 0.3)):
    at(name, P7 - 0.04, CAST[name]["keys"][-1]["x"], CAST[name]["keys"][-1]["z"], CAST[name]["keys"][-1]["yaw"], CAST[name]["h"], hold=True)
    at(name, P7 + d, x0, z0, 180); at(name, P7 + 1.2, x1, z1, 180, ease="linear")
at("hugo", P7, 0.2, -11.0, 180)
# b5_p8: Hugo entra último, cierra con el cuerpo, aplasta la mano y cierra con llave
P8 = START["b5_p8"]
at("hugo", P8, 0.15, -11.85, 0); at("hugo", P8 + 0.35, 0.2, -11.75, 20)
for name, x, z in (("tomas", -0.2, -13.1), ("martina", 0.3, -13.0), ("ivan", -0.1, -12.9), ("carmen", -0.5, -12.8)):
    at(name, P8, x, z, 0)
door_keys("uv-puerta", P8, 60, "easeIn"); door_keys("uv-puerta", P8 + 0.3, 6, "linear"); door_keys("uv-puerta", P8 + 0.55, 0, "easeOut")
at("inf0", P8 - 0.04, 0.0, -8.7, 180, hold=True); at("inf0", P8, 0.45, -11.2, 180)
at("inf0", P8 + 0.55, 0.45, -11.2, 180); at("inf0", P8 + 0.8, 0.3, -10.9, 180)
# b5_p9: una cara se estrella contra la ventanita
P9 = START["b5_p9"]
at("inf1", P9 - 0.04, CAST["inf1"]["keys"][-1]["x"], CAST["inf1"]["keys"][-1]["z"], 180, hold=True)
at("inf1", P9, 0.0, -10.6, 180); at("inf1", P9 + 0.3, 0.0, -11.3, 180, ease="easeIn")
# --- bloque 6: golpes, retroceden; Iván contra la puerta; un grito lejano se los lleva
B6 = START["b6_p1"]
for name, x, z, yaw in (("ivan", 0.0, -11.85, 180), ("hugo", 0.45, -12.05, 200), ("tomas", -0.2, -12.9, 0),
                        ("martina", 0.3, -12.75, 0), ("carmen", -0.5, -12.5, 0)):
    at(name, B6 - 0.04, CAST[name]["keys"][-1]["x"], CAST[name]["keys"][-1]["z"], CAST[name]["keys"][-1]["yaw"], CAST[name]["h"], hold=True)
    at(name, B6, x, z, yaw)
for name, z in (("tomas", -13.3), ("martina", -13.2), ("carmen", -12.9)):
    at(name, B6 + 1.2, CAST[name]["keys"][-1]["x"], z, 0, ease="easeOut")
for i in range(3):
    at(f"inf{i}", B6 - 0.04, CAST[f"inf{i}"]["keys"][-1]["x"], CAST[f"inf{i}"]["keys"][-1]["z"], 180, hold=True)
    at(f"inf{i}", B6, -0.3 + 0.3 * i, -11.05 + 0.25 * (i % 2), 180)
    at(f"inf{i}", B6 + 1.25, -0.3 + 0.3 * i, -11.05 + 0.25 * (i % 2), 180)
    at(f"inf{i}", B6 + 1.95, -0.3 + 0.3 * i, -9.4, 0, ease="easeIn")
at("inf1", B6 - 0.04, 0.0, -11.3, 180, hold=True)
# b6_p2: Carmen se mira la palma y mira a los demás
at("carmen", T("b6_p2", 0.0), -0.6, -12.9, -10); at("carmen", T("b6_p2", 0.8), -0.6, -12.9, -10)
at("carmen", T("b6_p2", 1.2), -0.6, -12.9, 60)
# b6_p3: Tomás gira la cabeza hacia Martina (+x); ella mira el piso
at("tomas", T("b6_p3", 0.3), -0.2, -13.3, 0); at("tomas", T("b6_p3", 0.8), -0.2, -13.3, 70)
# Iván deja la puerta y se corre a la izquierda (no tapa los planos tomados desde la puerta)
at("ivan", T("b6_p1", 1.6), 0.0, -11.85, 180); at("ivan", T("b6_p2", 0.0), -1.0, -12.3, 150)
at("hugo", T("b6_p2", 0.0), 0.62, -11.8, 200)
# --- bloque 7: Diego
B7 = START["b7_p1"]
at("diego", 0, 0.9, -10.4, 180)
for name, x, z, yaw in (("tomas", -0.25, -13.3, 0), ("martina", 0.35, -13.2, 0), ("carmen", -0.6, -13.65, 0),
                        ("ivan", -0.15, -14.25, 0), ("hugo", 0.62, -11.78, 200)):
    at(name, B7 - 0.04, CAST[name]["keys"][-1]["x"], CAST[name]["keys"][-1]["z"], CAST[name]["keys"][-1]["yaw"], CAST[name]["h"], hold=True)
    at(name, B7, x, z, yaw)
for i in range(3):   # sombras al fondo, del lado del vagón 5
    at(f"inf{i}", B7, -0.3 + 0.3 * i, -8.0 - 0.3 * i, 180)
at("diego", T("b7_p2", 0.0), 0.75, -10.9, 200); at("diego", T("b7_p2", 0.25), 0.0, -11.1, 180, ease="easeOut")
at("diego", T("b7_p2", 2.5), 0.0, -11.1, 180); at("diego", T("b7_p2", 2.9), 0.0, -11.1, 40)
at("diego", T("b7_p2", 3.6), 0.0, -11.1, 60)
for i in range(3):
    at(f"inf{i}", T("b7_p2", 3.6), -0.3 + 0.3 * i, -8.9 - 0.2 * i, 180, ease="linear")
# b7_p3: las cabezas se giran hacia Martina, una por una
for name, dt, yaw in (("tomas", 0.6, 70), ("carmen", 1.1, 45), ("ivan", 1.6, 30)):
    k = CAST[name]["keys"][-1]
    at(name, T("b7_p3", dt), k["x"], k["z"], 0); at(name, T("b7_p3", dt + 0.4), k["x"], k["z"], yaw)
# b7_p5: Diego golpea con la palma izquierda y mira hacia atrás; las sombras más cerca
at("diego", T("b7_p5", 0.0), 0.0, -11.1, 180); at("diego", T("b7_p5", 0.15), 0.0, -11.2, 180)
at("diego", T("b7_p5", 0.4), 0.0, -11.1, 180); at("diego", T("b7_p5", 0.8), 0.0, -11.1, 40)
for i in range(3):
    at(f"inf{i}", T("b7_p5", 1.2), -0.3 + 0.3 * i, -9.6 - 0.2 * i, 180, ease="linear")
# b7_p6: Martina mira a Tomás (-x) y después la manija (junto a la cámara)
at("martina", T("b7_p6", 0.3), 0.35, -13.2, 0); at("martina", T("b7_p6", 0.7), 0.35, -13.2, -55)
at("martina", T("b7_p6", 1.3), 0.35, -13.2, -55); at("martina", T("b7_p6", 1.75), 0.35, -13.2, 8)

# ----------------------------------------------------------------------------------------------
def euler_xyz_for_nose(yaw_deg):
    """Rotación del cono (punta en +y) para que apunte hacia yaw: R = Ry(yaw)·Rx(90), en Euler XYZ (three.js)."""
    a = math.radians(yaw_deg); c, s = math.cos(a), math.sin(a)
    Ry = [[c, 0, s], [0, 1, 0], [-s, 0, c]]; Rx = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]
    m = [[sum(Ry[i][k] * Rx[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    b = math.asin(max(-1, min(1, m[0][2])))
    if abs(m[0][2]) < 0.9999:
        ax = math.atan2(-m[1][2], m[2][2]); cz = math.atan2(-m[0][1], m[0][0])
    else:
        ax = math.atan2(m[2][1], m[1][1]); cz = 0
    return [round(math.degrees(ax), 2), round(math.degrees(b), 2), round(math.degrees(cz), 2)]

def lerp(a, b, u): return a + (b - a) * u
def smooth(u): return u * u * (3 - 2 * u)

for name, c in CAST.items():
    keys = sorted(c["keys"], key=lambda k: k["t"])
    # sin claves duplicadas en el mismo tiempo (la última gana)
    dedup = {}
    for k in keys: dedup[k["t"]] = k
    keys = [dedup[t] for t in sorted(dedup)]
    k0 = keys[0]
    add("cylinder", f"{name}", (k0["x"], 0, k0["z"]), c["color"], r=R_BODY, h=1, scale=[1, k0["h"], 1], note="personaje")
    nose_pos = lambda k: [round(k["x"] + math.sin(math.radians(k["yaw"])) * (R_BODY - 0.03), 3), round(k["h"] - 0.17, 3),
                          round(k["z"] + math.cos(math.radians(k["yaw"])) * (R_BODY - 0.03), 3)]
    add("cone", f"{name}-nariz", nose_pos(k0), c["color"], r=0.06, h=0.16, rotation=euler_xyz_for_nose(k0["yaw"]), note="nariz")
    if len(keys) == 1:
        continue
    for i, k in enumerate(keys):
        op(op="anim.key", id=name, t=k["t"], position=[k["x"], 0, k["z"]], scale=[1, k["h"], 1], ease=k["ease"])
        op(op="anim.key", id=f"{name}-nariz", t=k["t"], position=nose_pos(k), rotation=euler_xyz_for_nose(k["yaw"]), ease=k["ease"])
        if i + 1 < len(keys) and k["ease"] != "hold":
            n = keys[i + 1]; dyaw = n["yaw"] - k["yaw"]
            steps = int(abs(dyaw) // 12)
            for j in range(1, steps + 1):   # claves intermedias para que la nariz gire limpio
                u = j / (steps + 1); us = smooth(u)
                mid = dict(x=lerp(k["x"], n["x"], us), z=lerp(k["z"], n["z"], us), h=lerp(k["h"], n["h"], us), yaw=lerp(k["yaw"], n["yaw"], us))
                tt = round(lerp(k["t"], n["t"], u), 4)
                op(op="anim.key", id=f"{name}-nariz", t=tt, position=nose_pos(mid), rotation=euler_xyz_for_nose(mid["yaw"]), ease="linear")

# ----------------------------------------------------------------------------------------------
# Tomas de cámara: una por plano, en orden, cada una mirando su tramo de la acción.
FOV = lambda lens: round(math.degrees(2 * math.atan(18 / lens)), 3)   # vertical: en 9:16 el lado largo del sensor full frame (36 mm) va vertical
first = True
for s in SHOTS:
    if first:
        op(op="shot.update", name=s["id"])
        op(op="timeline", duration=s["dur"], fps=FPS, start=0)
        op(op="key.clear")
        sh = None; first = False
    else:
        op(op="shot.add", name=s["id"], id=s["id"], blank=True, switch=True, start=START[s["id"]], duration=s["dur"])
        op(op="timeline", duration=s["dur"], fps=FPS, start=START[s["id"]])
        op(op="key.clear")
    for k in s["keys"]:
        d = dict(op="key.add", t=k["t"], position=[round(v, 3) for v in k["pos"]], target=[round(v, 3) for v in k["tgt"]], fov=FOV(k["lens"]), ease=k["ease"])
        op(**d)
    for i, k in enumerate(s["keys"]):
        if k.get("shudder"):
            op(op="key.update", index=i, shudder=k["shudder"])

out_ops, out_shots = sys.argv[1], sys.argv[2]
json.dump([o for o in OPS if o], open(out_ops, "w"), ensure_ascii=False)
json.dump(dict(total=TOTAL, shots=[dict(id=s["id"], start=START[s["id"]], dur=s["dur"], lens=[k["lens"] for k in s["keys"]]) for s in SHOTS]),
          open(out_shots, "w"), ensure_ascii=False, indent=1)
print(f"{len(OPS)} ops · {len(SHOTS)} planos · {TOTAL} s · {sum(1 for o in OPS if o.get('op')=='add')} objetos")
