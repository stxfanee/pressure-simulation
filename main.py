import numpy as np
import plotly.graph_objects as go

# Inputuri utilizator
raza = float(input("Introdu raza cilindrului (m):  [Enter = 0.033]: ") or 0.033)
inaltime = float(input("Introdu inaltimea cilindrului (m):  [Enter = 0.115]: ") or 0.115)

# Coordonate cilindru
theta = np.linspace(0, 2 * np.pi, 100)
z = np.linspace(-inaltime/2, inaltime/2, 50)
theta_grid, z_grid = np.meshgrid(theta, z)

x = raza * np.cos(theta_grid)
y = raza * np.sin(theta_grid)

fig = go.Figure()

# Suprafata laterala
fig.add_trace(go.Surface(
    x=x, y=y, z=z_grid,
    colorscale='Blues',
    showscale=False
))

# Capace sus si jos
theta_disc = np.linspace(0, 2 * np.pi, 100)
r_disc = np.linspace(0, raza, 50)
theta_d, r_d = np.meshgrid(theta_disc, r_disc)

x_disc = r_d * np.cos(theta_d)
y_disc = r_d * np.sin(theta_d)

# Capac jos
fig.add_trace(go.Surface(
    x=x_disc, y=y_disc,
    z=np.full_like(x_disc, -inaltime/2),
    colorscale='Blues',
    showscale=False
))

# Capac sus
fig.add_trace(go.Surface(
    x=x_disc, y=y_disc,
    z=np.full_like(x_disc, inaltime/2),
    colorscale='Blues',
    showscale=False
))

# Proprietati material (otel S235 implicit)
E = float(input("Modul elasticitate E (Pa) [Enter = 69e9]: ") or 69e9)
t = float(input("Grosime perete t (m) [Enter = 0.0001]: ") or 0.0001)
v = float(input("Coeficient Poisson [Enter = 0.33]: ") or 0.33)

# Formula Windenburg-Trilling (mai precisa, include lungimea)
L = inaltime
D = 2 * raza

P_collapse = (2.42 * E * (t / D)**2.5) / (
    (1 - v**2)**0.75 * (L/D - 0.45 * (t/D)**0.5)
)

print(f"\nPresiunea de colaps: {P_collapse/1e6:.6f} MPa")
print(f"Presiunea de colaps: {P_collapse/1e5:.6f} bar")

fig.write_html("cilindru.html")   # 1. salveaza

import webbrowser
webbrowser.open("cilindru.html")  # 2. deschide