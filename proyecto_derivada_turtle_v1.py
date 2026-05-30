"""
╔══════════════════════════════════════════════════════════════════════════╗
║     PROYECTO FINAL CÁLCULO I — APLICACIONES DE LA DERIVACIÓN            ║
║     Universidad Mariano Gálvez · Facultad de Ingeniería en Sistemas     ║
║     Visualización con Python + Turtle                                   ║
╚══════════════════════════════════════════════════════════════════════════╝
"""

import turtle
import math
ANCHO, ALTO = 1100, 700
screen = turtle.Screen()
screen.setup(ANCHO, ALTO)
screen.bgcolor("#1a1a2e")
screen.title("Aplicaciones de la Derivacion - Calculo I UMG")
screen.tracer(0)
BG       = "#1a1a2e"
C_AXIS   = "#e0e0e0"
C_F      = "#e94560"   # funcion principal
C_FP     = "#4ec9b0"   # primera derivada
C_FPP    = "#c586c0"   # segunda derivada
C_DOT    = "#ffd700"   # puntos
C_TITLE  = "#ffd700"
C_TEXT   = "#dcdcdc"
C_TANG   = "#ff9900"   # tangente
C_DIM    = "#555577"


# ──────────────────────────────────────────────────────────────────────────────
#  HELPERS
# ──────────────────────────────────────────────────────────────────────────────
def pen(color=C_F, size=2):
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.pencolor(color)
    t.pensize(size)
    return t

def txt(t, texto, x, y, color=C_TEXT, font=("Courier", 10, "normal"), align="left"):
    t.penup()
    t.goto(x, y)
    t.pencolor(color)
    t.write(texto, align=align, font=font)

def plot(color, size, ox, oy, sx, sy, fn, xmin, xmax,
         ymin=-1e9, ymax=1e9, steps=500):
    t = pen(color, size)
    dx = (xmax - xmin) / steps
    first = True
    x = xmin
    while x <= xmax + dx / 2:
        try:
            y = fn(x)
        except Exception:
            first = True
            x += dx
            continue
        if y < ymin or y > ymax:
            first = True
            x += dx
            continue
        px, py = ox + x * sx, oy + y * sy
        if first:
            t.penup(); t.goto(px, py); t.pendown()
            first = False
        else:
            t.goto(px, py)
        x += dx

def dot(ox, oy, sx, sy, xv, yv, color=C_DOT, r=6, label="", off=(10, 5)):
    t = pen(color, 2)
    px, py = ox + xv * sx, oy + yv * sy
    t.penup(); t.goto(px, py - r); t.pendown()
    t.fillcolor(color); t.begin_fill()
    t.circle(r)
    t.end_fill()
    if label:
        txt(t, label, px + off[0], py + off[1], color,
            ("Courier", 9, "bold"))


def vline(ox, oy, sx, sy, xv, ymin, ymax, color=C_DIM):
    t = pen(color, 1)
    px = ox + xv * sx
    seg_px = 8
    seg_u = seg_px / sy
    y = ymin
    while y < ymax:
        t.penup(); t.goto(px, oy + y * sy)
        yn = min(y + seg_u, ymax)
        t.pendown(); t.goto(px, oy + yn * sy)
        y += 2 * seg_u


def axes(ox, oy, sx, sy, xmin, xmax, ymin, ymax,
         lx="x", ly="y", tx=1, ty=1):
    t = pen(C_AXIS, 2)
    # eje X
    t.penup(); t.goto(ox + xmin * sx - 15, oy)
    t.pendown(); t.goto(ox + xmax * sx + 20, oy)
    # eje Y
    t.penup(); t.goto(ox, oy + ymin * sy - 15)
    t.pendown(); t.goto(ox, oy + ymax * sy + 20)

    tl = pen(C_AXIS, 1)
    # ticks X
    x = math.ceil(xmin / tx) * tx
    while x <= xmax + 1e-9:
        px = ox + x * sx
        tl.penup(); tl.goto(px, oy - 5); tl.pendown(); tl.goto(px, oy + 5)
        if abs(x) > 1e-9:
            txt(tl, str(round(x, 1)), px - 6, oy - 17,
                C_TEXT, ("Courier", 7, "normal"))
        x = round(x + tx, 9)
    # ticks Y
    y = math.ceil(ymin / ty) * ty
    while y <= ymax + 1e-9:
        py = oy + y * sy
        tl.penup(); tl.goto(ox - 5, py); tl.pendown(); tl.goto(ox + 5, py)
        if abs(y) > 1e-9:
            txt(tl, str(round(y, 1)), ox - 38, py - 6,
                C_TEXT, ("Courier", 7, "normal"))
        y = round(y + ty, 9)

    txt(tl, lx, ox + xmax * sx + 22, oy - 6, C_TEXT, ("Courier", 9, "bold"))
    txt(tl, ly, ox + 6, oy + ymax * sy + 18, C_TEXT, ("Courier", 9, "bold"))

"""
=============================== NAVIGATION BAR ==============================
"""
def nav_bar():
    t = pen(C_DIM, 1)
    y = -ALTO // 2 + 26
    t.penup(); t.goto(-ANCHO // 2 + 10, y)
    t.pendown(); t.goto(ANCHO // 2 - 10, y)
    txt(t,
        "  [M] Menu    [1] Ejemplo 1    [2] Ejemplo 2    [3] Ejemplo 3    [Q] Salir",
        -ANCHO // 2 + 20, -ALTO // 2 + 8,
        "#7777aa", ("Courier", 9, "normal"))

"""
=============================== Get Keys ==============================
"""
def registrar_teclas():
    screen.onkey(menu,     "m");  screen.onkey(menu,     "M")
    screen.onkey(ej1,      "1")
    screen.onkey(ej2,      "2")
    screen.onkey(ej3,      "3")
    screen.onkey(_salir,   "q");  screen.onkey(_salir,   "Q")
    screen.onkey(_salir,   "Escape")
    screen.listen()


def _salir():
    screen.bye()

"""
=============================== CLEANER ==============================
"""
def _init(titulo, subtitulo):
    screen.clear()
    screen.bgcolor(BG)
    screen.tracer(0)
    registrar_teclas()

    t = pen(C_TITLE)
    txt(t, titulo,    -ANCHO // 2 + 30, ALTO // 2 - 32,
        C_TITLE, ("Courier", 14, "bold"))
    txt(t, subtitulo, -ANCHO // 2 + 30, ALTO // 2 - 55,
        "#aaaaaa", ("Courier", 10, "normal"))


# ══════════════════════════════════════════════════════════════════════════════
#  EJEMPLO 1 — Optimizacion  V(x) = x(24-2x)(18-2x)
# ══════════════════════════════════════════════════════════════════════════════
def ej1():
    _init("EJEMPLO 1 - Optimizacion de Materiales",
          "Encontrar x que MAXIMIZA el volumen de una caja de carton 24x18 cm")

    V  = lambda x: x * (24 - 2*x) * (18 - 2*x)
    Vp = lambda x: 12*x**2 - 168*x + 432
    Vpp= lambda x: 24*x - 168

    x_opt = 7 - math.sqrt(13)
    v_max = V(x_opt)

    ox, oy = -200, -110
    sx, sy = 55, 0.47
    xmin, xmax = 0, 9
    ymin, ymax = -200, 700

    lx, ly = 190, 200
    tp = pen(C_TEXT)
    for texto, dy, color in [
        ("--- Funcion ---",                   0,   C_DIM),
        ("V(x) = x(24-2x)(18-2x)",           18,  C_F),
        ("     = 4x^3 - 84x^2 + 432x",       35,  C_F),
        ("--- Derivada ---",                  57,  C_DIM),
        ("V'(x) = 12x^2 - 168x + 432",       75,  C_FP),
        ("--- Punto critico ---",             97,  C_DIM),
        ("V'(x)=0 -> x^2-14x+36=0",         115,  C_TEXT),
        ("x = 7 +/- sqrt(13)",              132,  C_TEXT),
        (f"x opt = {x_opt:.4f} cm  (util)",  149,  C_DOT),
        ("--- Segunda derivada ---",         171,  C_DIM),
        ("V''(x) = 24x - 168",              189,  C_FPP),
        (f"V''({x_opt:.2f}) = {Vpp(x_opt):.1f} < 0  -> MAXIMO", 206, C_FPP),
        ("--- Volumen maximo ---",           228,  C_DIM),
        (f"V({x_opt:.2f}) = {v_max:.2f} cm^3", 246, C_DOT),
        ("",                                268,  C_DIM),
        ("-- V(x)  funcion",                280,  C_F),
        ("-- V'(x) derivada",               297,  C_FP),
        ("o  Maximo",                        314,  C_DOT),
    ]:
        txt(tp, texto, lx, ly - dy, color, ("Courier", 9, "normal"))

    axes(ox, oy, sx, sy, xmin, xmax, ymin, ymax,
         "x (cm)", "V (cm^3)", tx=1, ty=100)

    vline(ox, oy, sx, sy, x_opt, ymin, ymax)

    plot(C_F,  2, ox, oy, sx, sy, V,  xmin, xmax, ymin, ymax)
    plot(C_FP, 2, ox, oy, sx, sy, Vp, xmin, xmax, ymin, ymax)

    dot(ox, oy, sx, sy, x_opt, v_max, C_DOT,  7,
        f" Max ({x_opt:.2f}, {v_max:.1f})", (8, 8))
    dot(ox, oy, sx, sy, x_opt, 0, C_FP, 5, " x=3.39", (6, -18))

    nav_bar()
    screen.update()


# ══════════════════════════════════════════════════════════════════════════════
#  EJEMPLO 2 — Razon de Cambio  s(t) = 3t^3-5t^2+2t+1
# ══════════════════════════════════════════════════════════════════════════════
def ej2():
    _init("EJEMPLO 2 - Razon de Cambio Instantanea (Velocidad)",
          "Posicion de un vehiculo y velocidad/aceleracion en t = 2 s")

    s  = lambda t: 3*t**3 - 5*t**2 + 2*t + 1
    v  = lambda t: 9*t**2 - 10*t + 2
    a  = lambda t: 18*t - 10

    t0 = 2
    s0, v0, a0 = s(t0), v(t0), a(t0)

    ox, oy = -250, -80
    sx, sy = 70, 3.2
    tmin, tmax = -0.5, 4.5
    ymin, ymax = -20, 70

    lx, ly = 200, 210
    tp = pen(C_TEXT)
    for texto, dy, color in [
        ("--- Posicion ---",                      0,   C_DIM),
        ("s(t) = 3t^3 - 5t^2 + 2t + 1  [m]",   18,   C_F),
        ("--- 1a Derivada (velocidad) ---",       40,   C_DIM),
        ("v(t) = s'(t) = 9t^2 - 10t + 2  [m/s]",58,  C_FP),
        ("--- 2a Derivada (aceleracion) ---",     80,   C_DIM),
        ("a(t) = v'(t) = 18t - 10  [m/s^2]",    98,   C_FPP),
        ("--- Evaluacion en t = 2 ---",          120,   C_DIM),
        (f"s(2) = {s0}  m",                      138,   C_F),
        (f"v(2) = {v0}  m/s  <- resultado",      155,   C_DOT),
        (f"a(2) = {a0}  m/s^2",                  172,   C_FPP),
        ("--- Recta tangente en t=2 ---",        194,   C_DIM),
        (f"s = {v0}*(t-2) + {s0}",              212,   C_TANG),
        ("  pendiente = velocidad = 18 m/s",     229,   C_TANG),
        ("",                                     251,   C_DIM),
        ("-- s(t)  posicion",                    263,   C_F),
        ("-- v(t)  velocidad",                   280,   C_FP),
        ("-- a(t)  aceleracion",                 297,   C_FPP),
        ("-- tangente en t=2",                   314,   C_TANG),
        ("o  puntos en t=2",                     331,   C_DOT),
    ]:
        txt(tp, texto, lx, ly - dy, color, ("Courier", 9, "normal"))

    axes(ox, oy, sx, sy, tmin, tmax, ymin, ymax,
         "t (s)", "valor", tx=0.5, ty=10)

    vline(ox, oy, sx, sy, t0, ymin, ymax)

    tang = lambda t: v0 * (t - t0) + s0
    plot(C_TANG, 2, ox, oy, sx, sy, tang, tmin, tmax, ymin, ymax)

    plot(C_F,   2, ox, oy, sx, sy, s, tmin, tmax, ymin, ymax)
    plot(C_FP,  2, ox, oy, sx, sy, v, tmin, tmax, ymin, ymax)
    plot(C_FPP, 2, ox, oy, sx, sy, a, tmin, tmax, ymin, ymax)

    dot(ox, oy, sx, sy, t0, s0,  C_F,    6, f" s(2)={s0}m",       (8, 5))
    dot(ox, oy, sx, sy, t0, v0,  C_DOT,  7, f" v(2)={v0}m/s <-",  (8, 5))
    dot(ox, oy, sx, sy, t0, a0,  C_FPP,  5, f" a(2)={a0}m/s^2",   (8, 5))

    nav_bar()
    screen.update()


# ══════════════════════════════════════════════════════════════════════════════
#  EJEMPLO 3 — Concavidad  f(x) = x^3-6x^2+9x+1
# ══════════════════════════════════════════════════════════════════════════════
def ej3():
    _init("EJEMPLO 3 - Concavidad y Punto de Inflexion",
          "Analisis completo de f(x) = x^3 - 6x^2 + 9x + 1")

    f   = lambda x: x**3 - 6*x**2 + 9*x + 1
    fp  = lambda x: 3*x**2 - 12*x + 9
    fpp = lambda x: 6*x - 12

    xM, yM  = 1.0, f(1.0)
    xm, ym  = 3.0, f(3.0) 
    xi, yi  = 2.0, f(2.0)   

    ox, oy = -240, -120
    sx, sy = 75, 28
    xmin, xmax = -0.3, 5.3
    ymin, ymax = -5, 8

    lx, ly = 195, 230
    tp = pen(C_TEXT)
    for texto, dy, color in [
        ("--- Funcion ---",                        0,   C_DIM),
        ("f(x) = x^3 - 6x^2 + 9x + 1",           18,  C_F),
        ("--- 1a Derivada ---",                    40,  C_DIM),
        ("f'(x) = 3x^2 - 12x + 9",                58,  C_FP),
        ("f'(x)=0  ->  x=1  y  x=3",              75,  C_FP),
        ("--- 2a Derivada (concavidad) ---",        97,  C_DIM),
        ("f''(x) = 6x - 12",                      115,  C_FPP),
        ("f''(x)=0  ->  x=2  <- inflexion",        132,  C_FPP),
        ("--- Analisis de concavidad ---",          154,  C_DIM),
        ("x < 2  ->  f'' < 0  -> concava abajo",  172,  "#ff9900"),
        ("x > 2  ->  f'' > 0  -> concava arriba", 190,  "#56b4e9"),
        ("--- Puntos notables ---",                212,  C_DIM),
        (f"Max local : (1, {yM:.0f})",             230,  "#ff9900"),
        (f"Min local : (3, {ym:.0f})",             248,  "#56b4e9"),
        (f"Inflexion : ({xi:.0f}, {yi:.0f})  *",  266,  C_DOT),
        ("",                                       288,  C_DIM),
        ("-- f(x)",                                300,  C_F),
        ("-- f'(x)",                               317,  C_FP),
        ("-- f''(x)",                              334,  C_FPP),
    ]:
        txt(tp, texto, lx, ly - dy, color, ("Courier", 9, "normal"))

    axes(ox, oy, sx, sy, xmin, xmax, ymin, ymax,
         "x", "y", tx=0.5, ty=1)

    for xc in [xM, xm, xi]:
        vline(ox, oy, sx, sy, xc, ymin, ymax, "#444466")

    plot(C_F,   2, ox, oy, sx, sy, f,   xmin, xmax, ymin, ymax)
    plot(C_FP,  2, ox, oy, sx, sy, fp,  xmin, xmax, ymin, ymax)
    plot(C_FPP, 2, ox, oy, sx, sy, fpp, xmin, xmax, ymin, ymax)

    dot(ox, oy, sx, sy, xM, yM, "#ff9900", 6,
        f" Max ({xM:.0f},{yM:.0f})", (8, 6))
    dot(ox, oy, sx, sy, xm, ym, "#56b4e9", 6,
        f" Min ({xm:.0f},{ym:.0f})", (8, 6))
    dot(ox, oy, sx, sy, xi, yi, C_DOT, 8,
        f" * Inflexion ({xi:.0f},{yi:.0f})", (8, 6))
    dot(ox, oy, sx, sy, xi, 0, C_FPP, 5, " f''=0", (6, -18))

    nav_bar()
    screen.update()


# ══════════════════════════════════════════════════════════════════════════════
#  MENU
# ══════════════════════════════════════════════════════════════════════════════
def menu():
    screen.clear()
    screen.bgcolor(BG)
    screen.tracer(0)
    registrar_teclas()

    t = pen(C_TITLE)
    txt(t, "PROYECTO FINAL - CALCULO I",
        0, 250, C_TITLE, ("Courier", 18, "bold"), "center")
    txt(t, "Aplicaciones de la Derivacion",
        0, 215, "#aaaaaa", ("Courier", 13, "normal"), "center")
    txt(t, "Universidad Mariano Galvez  |  Facultad de Ingenieria en Sistemas",
        0, 190, "#666688", ("Courier", 10, "normal"), "center")

    tarjetas = [
        ("1", "Optimizacion",     "V(x)=x(24-2x)(18-2x)",
         "Maximos y minimos",      "Caja 24x18 cm",
         "x=3.39 -> V=654.98 cm^3", C_F),
        ("2", "Razon de Cambio",  "s(t)=3t^3-5t^2+2t+1",
         "Velocidad instantanea",  "Vehiculo en t=2s",
         "v(2) = 18 m/s",          C_FP),
        ("3", "Concavidad",       "f(x)=x^3-6x^2+9x+1",
         "Punto de inflexion",     "f''=0 en x=2",
         "Inflexion en (2,3)",     C_FPP),
    ]

    for i, (num, tit, func, sub, det, res, color) in enumerate(tarjetas):
        px = -360 + i * 360

# BORDER
        tb = pen(color, 2)
        tb.penup(); tb.goto(px - 155, 165)
        tb.pendown()
        for dw, dh in [(310,0),(0,-215),(-310,0),(0,215)]:
            tb.goto(tb.xcor()+dw, tb.ycor()+dh)

        tp = pen(C_TITLE)
        txt(tp, num,  px - 130, 120, color, ("Courier", 38, "bold"))
        txt(tp, tit,  px - 75,  132, color, ("Courier", 12, "bold"))
        txt(tp, func, px - 140, 100, "#dddddd", ("Courier", 9,  "bold"))
        txt(tp, sub,  px - 140,  80, "#aaaaaa", ("Courier", 9,  "normal"))
        txt(tp, det,  px - 140,  62, "#777788", ("Courier", 8,  "normal"))

        tl = pen(color, 1)
        tl.penup(); tl.goto(px-140, 48); tl.pendown(); tl.goto(px+140, 48)

        txt(tp, "Resultado:", px - 140, 28, color,  ("Courier", 9, "bold"))
        txt(tp, res,          px - 140,  8, C_DOT,  ("Courier", 9, "bold"))
        txt(tp, f"Presiona  [{num}]  para ver",
            px - 85, -38, color, ("Courier", 10, "bold"))

# INSTRUCTIONS
    txt(t, "-"*82, -ANCHO//2+60, -162, "#333355", ("Courier", 9, "normal"))
    txt(t, "  Teclas:  [1] Ejemplo 1    [2] Ejemplo 2    [3] Ejemplo 3    [Q] Salir",
        -ANCHO//2+60, -182, "#888899", ("Courier", 10, "normal"))
    txt(t, "-"*82, -ANCHO//2+60, -200, "#333355", ("Courier", 9, "normal"))
    txt(t, "Visualizacion con Python + Turtle  |  Seccion B",
        0, -240, "#444466", ("Courier", 9, "normal"), "center")
    screen.update()

# ══════════════════════════════════════════════════════════════════════════════
#  ARRANQUE
# ══════════════════════════════════════════════════════════════════════════════
registrar_teclas()
menu()
turtle.mainloop()
