import matplotlib.pyplot as plt #background negru in care lucrez
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(6, 8))
ax.set_xlim(-2, 2)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.set_facecolor('#0d1117')

plt.show()