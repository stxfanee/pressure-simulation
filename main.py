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

# Functie cilindru cu deformare
def calculeaza_cilindru(r, deformare=0.0):
    theta = np.linspace(0, 2 * np.pi, 50)
    z_vals = np.linspace(-inaltime/2, inaltime/2, 30)
    theta_grid, z_grid = np.meshgrid(theta, z_vals)

    n_cute = 5  # cute pe circumferinta

    # Deformare mai mare la mijloc, mai mica la capete
    factor_z = 1 - (z_grid / (inaltime/2))**2

    # Cute neregulate
    cute = deformare * factor_z * (
        0.6 * np.cos(n_cute * theta_grid) +
        0.3 * np.cos(2 * n_cute * theta_grid) +
        0.1 * np.cos(3 * theta_grid)
    )

    r_local = r * (1 - np.abs(cute))
    r_local = np.maximum(r_local, r * 0.05)  # nu merge sub 0

    x = r_local * np.cos(theta_grid)
    y = r_local * np.sin(theta_grid)

    # Inaltimea se comprima usor
    z_final = z_grid * (1 - deformare * 0.3)

    return x, y, z_final

# Frames animatie
n_frames = 30
raze = np.linspace(raza, raza * 0.1, n_frames)

x0, y0, z0 = calculeaza_cilindru(raza)
fig = go.Figure(data=[
    go.Surface(x=x0, y=y0, z=z0, colorscale='Blues', showscale=False)
])

frames = []
for i, r in enumerate(raze):
    deformare = i / n_frames
    x_f, y_f, z_f = calculeaza_cilindru(r, deformare)
    frames.append(go.Frame(data=[
        go.Surface(x=x_f, y=y_f, z=z_f, colorscale='Blues', showscale=False)
    ]))

fig.frames = frames

fig.update_layout(
    updatemenus=[dict(
        type='buttons',
        buttons=[dict(label='Play', method='animate',
                      args=[None, {'frame': {'duration': 100},
                                   'transition': {'duration': 50}}])]
    )],
    scene=dict(
        xaxis=dict(range=[-raza*1.2, raza*1.2], autorange=False),
        yaxis=dict(range=[-raza*1.2, raza*1.2], autorange=False),
        zaxis=dict(range=[-inaltime/2*1.2, inaltime/2*1.2], autorange=False)
    )
)

fig.write_html("cilindru.html")
webbrowser.open("cilindru.html")