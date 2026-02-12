import tkinter as tk
import math

width = 800
height = 800
distancia_z = 2.0
fps = 60
root = tk.Tk()
canv = tk.Canvas(root, width=width, height=height)
canv.pack()
angulo = 0

puntos = [
    {"x": 0.5, "y": 0.5, "z": 0.5},
    {"x": -0.5, "y": 0.5, "z": 0.5},
    {"x": -0.5, "y": -0.5, "z": 0.5},
    {"x": 0.5, "y": -0.5, "z": 0.5},
    # Parte abajo cubo
    {"x": 0.5, "y": 0.5, "z": -0.5},
    {"x": -0.5, "y": 0.5, "z": -0.5},
    {"x": -0.5, "y": -0.5, "z": -0.5},
    {"x": 0.5, "y": -0.5, "z": -0.5},
]

caras = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 4], [1, 5], [2, 6], [3, 7]]


def borrar():
    canv.delete("all")


def dibujar_punto(cords):
    fill = "#000"
    r = 3
    x0 = cords["x"] - r
    x1 = cords["x"] + r
    y0 = cords["y"] - r
    y1 = cords["y"] + r
    canv.create_oval(x0, y0, x1, y1, fill=fill)


def dibujar_linea(p1, p2):
    canv.create_line(p1["x"], p1["y"], p2["x"], p2["y"])


def pantalla(p):
    return {"x": (p["x"] + 1) / 2 * width, "y": (1 - p["y"]) / 2 * height}


def proyectar(p3d):

    z_final = p3d["z"] + distancia_z

    if z_final < 0.1:
        return None

    x = p3d["x"] / z_final
    y = p3d["y"] / z_final
    return {"x": x, "y": y}


def traslacion_z(p3d):
    dz = 0.04
    p3d["z"] += dz
    return p3d


def traslacion_x(p3d):
    dx = 0.01
    p3d["x"] += dx
    return p3d


def traslacion_y(p3d):
    dy = 0.01
    p3d["y"] += dy
    return p3d


def rotar_xz(p3d, angulo):
    angulo = math.pi / 180 * angulo
    s = math.sin(angulo)
    c = math.cos(angulo)

    x = p3d["x"]
    z = p3d["z"]

    p3d["x"] = x * c - z * s
    p3d["z"] = x * s + z * c

    return p3d


def rotar_xy(p3d, angulo):
    angulo = math.pi / 180 * angulo
    s = math.sin(angulo)
    c = math.cos(angulo)

    x = p3d["x"]
    y = p3d["y"]

    p3d["x"] = x * c - y * s
    p3d["y"] = x * s + y * c

    return p3d


def rotar_zy(p3d, angulo):
    angulo = math.pi / 180 * angulo
    s = math.sin(angulo)
    c = math.cos(angulo)

    z = p3d["z"]
    y = p3d["y"]

    p3d["z"] = z * c - y * s
    p3d["y"] = z * s + y * c

    return p3d


def bucle_principal():

    borrar()

    velocidad = 0.1
    for punto in puntos:
        rotar_xz(punto, 30 * velocidad)

    for cara in caras:
        for i in range(len(cara)):
            p1 = pantalla(proyectar(puntos[cara[i]]))
            p2 = pantalla(proyectar(puntos[cara[(i + 1) % len(cara)]]))
            dibujar_linea(p1, p2)

    root.after(int(1000 / fps), bucle_principal)


bucle_principal()


root.mainloop()
