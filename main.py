import numpy as np
import plotly.graph_objects as go
import webbrowser

# Inputuri utilizator
raza = float(input("Introdu raza cilindrului (m) [Enter = 0.033]: ") or 0.033)
inaltime = float(input("Introdu inaltimea cilindrului (m) [Enter = 0.115]: ") or 0.115)
E = float(input("Modul elasticitate E (Pa) [Enter = 69e9]: ") or 69e9)
t = float(input("Grosime perete t (m) [Enter = 0.0001]: ") or 0.0001)
v = float(input("Coeficient Poisson [Enter = 0.33]: ") or 0.33)

# Formula Windenburg-Trilling
L = inaltime
D = 2 * raza
P_collapse = (2.42 * E * (t / D)**2.5) / (
    (1 - v**2)**0.75 * (L/D - 0.45 * (t/D)**0.5)
)
print(f"\nPresiunea de colaps: {P_collapse/1e6:.6f} MPa")
print(f"Presiunea de colaps: {P_collapse/1e5:.6f} bar")

def calculeaza_cilindru(r, deformare=0.0):
    theta = np.linspace(0, 2 * np.pi, 50)
    x_vals = np.linspace(-inaltime/2, inaltime/2, 30)
    theta_grid, x_grid = np.meshgrid(theta, x_vals)  # linia lipsa!
    theta_grid = theta_grid + deformare * 0.2

    raza_y = r * (1 - deformare * 0.9)
    raza_y = np.maximum(raza_y, r * 0.05)
    raza_z = r * (1 - deformare * 0.3)

    imperfection = 0.08 * np.sin(3 * theta_grid)

    # Cute Yoshimura - romburi pe suprafata
    n_axial = 4   # cute pe lungime
    n_circ  = 6   # cute pe circumferinta

    cute = deformare * r * 0.4 * (
        np.sin(n_circ * theta_grid) *
        np.sin(n_axial * np.pi * x_grid / inaltime)
        )

    y = (raza_y + cute) * np.cos(theta_grid)
    z = (raza_z + cute) * np.sin(theta_grid)
    return x_grid, y, z

def calculeaza_capac(r, deformare, x_pos):
    theta = np.linspace(0, 2 * np.pi, 50)
    r_disc = np.linspace(0, 1, 20)
    theta_d, r_d = np.meshgrid(theta, r_disc)

    raza_y = np.maximum(r * (1 - deformare * 0.9), r * 0.05)
    raza_z = r * (1 - deformare * 0.3)

    y = r_d * raza_y * np.cos(theta_d)
    z = r_d * raza_z * np.sin(theta_d)
    x = np.full_like(y, x_pos)

    return x, y, z

# Frames animatie
n_frames = 30
raze = raza * (1 - (np.linspace(0, 1, n_frames))**2)

# Frame initial
x0, y0, z0 = calculeaza_cilindru(raza)
xc1, yc1, zc1 = calculeaza_capac(raza, 0.0, -inaltime/2)
xc2, yc2, zc2 = calculeaza_capac(raza, 0.0,  inaltime/2)

fig = go.Figure(data=[
    go.Surface(x=x0,  y=y0,  z=z0,  colorscale='Blues', showscale=False),
    go.Surface(x=xc1, y=yc1, z=zc1, colorscale='Blues', showscale=False),
    go.Surface(x=xc2, y=yc2, z=zc2, colorscale='Blues', showscale=False),
])

frames = []
for i, r in enumerate(raze):
    deformare = i / n_frames
    if i > n_frames * 0.7:  # INAUNTRU buclei!
        deformare *= 2
    x_f,   y_f,   z_f   = calculeaza_cilindru(r, deformare)
    xc1_f, yc1_f, zc1_f = calculeaza_capac(r, deformare, -inaltime/2)
    xc2_f, yc2_f, zc2_f = calculeaza_capac(r, deformare,  inaltime/2)
    frames.append(go.Frame(data=[
        go.Surface(x=x_f,   y=y_f,   z=z_f,   colorscale='Blues', showscale=False),
        go.Surface(x=xc1_f, y=yc1_f, z=zc1_f, colorscale='Blues', showscale=False),
        go.Surface(x=xc2_f, y=yc2_f, z=zc2_f, colorscale='Blues', showscale=False),
    ]))

if i > n_frames * 0.7:
    deformare *= 2

fig.frames = frames

fig.update_layout(
    updatemenus=[dict(
        type='buttons',
        buttons=[dict(label='Play', method='animate',
                      args=[None, {'frame': {'duration': 100},
                                   'transition': {'duration': 50}}])]
    )],
    scene=dict(
        xaxis=dict(range=[-inaltime/2*1.2, inaltime/2*1.2], autorange=False),
        yaxis=dict(range=[-raza*1.2, raza*1.2], autorange=False),
        zaxis=dict(range=[-raza*1.2, raza*1.2], autorange=False)
    )
)

fig.write_html("cilindru.html")
webbrowser.open("cilindru.html")