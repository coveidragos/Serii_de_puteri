import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ---------------------------------------------------------
# Funcții utile
# ---------------------------------------------------------

def converge(x):
    return abs((2/5) * (x - 3)) < 1

def S(x):
    return 5 / (11 - 2*x)

def partial_sum(x, n):
    return sum((2/5)**k * (x - 3)**k for k in range(n))

# ---------------------------------------------------------
# Domenii
# ---------------------------------------------------------

xs = np.linspace(-5, 10, 800)              # pentru punctul a)
xs_conv = np.linspace(0.5001, 5.4999, 600)
xs_center = np.linspace(2.5, 3.5, 400)     # zona centrală
xs_edge = np.linspace(5.3, 5.4999, 400)    # aproape de 5.5
xs_div_left = np.linspace(-5, 0.5, 400)
xs_div_right = np.linspace(5.5, 10, 400)

# ---------------------------------------------------------
# a) Mulțimea de convergență – reprezentare grafică
# ---------------------------------------------------------

conv_values = [1 if converge(x) else 0 for x in xs]

plt.figure(figsize=(10,4))
plt.plot(xs, conv_values, label="Convergență (1 = converge, 0 = diverge)")
plt.title("Mulțimea de convergență a seriei")
plt.xlabel("x")
plt.ylabel("Convergență")
plt.grid(True)
plt.legend()
plt.show()

# ---------------------------------------------------------
# Pregătire pentru b)
# ---------------------------------------------------------

def compute_all(xs_local):
    return (
        np.array([partial_sum(x, 2) for x in xs_local]),
        np.array([partial_sum(x, 3) for x in xs_local]),
        np.array([partial_sum(x, 4) for x in xs_local]),
        np.array([S(x) for x in xs_local])
    )

y2_c, y3_c, y4_c, yS_c = compute_all(xs_center)
y2_e, y3_e, y4_e, yS_e = compute_all(xs_edge)

# ---------------------------------------------------------
# b) I) Zona centrală – S2, S3, S4, S
# ---------------------------------------------------------

plt.figure(figsize=(10,6))
plt.plot(xs_center, y2_c, label="S₂(x)", linewidth=2)
plt.plot(xs_center, y3_c, label="S₃(x)", linewidth=2)
plt.plot(xs_center, y4_c, label="S₄(x)", linewidth=2)
plt.plot(xs_center, yS_c, label="S(x)", linewidth=3, color='black')

plt.title("Zona centrală a intervalului de convergență")
plt.xlabel("x")
plt.ylabel("Valoare")
plt.grid(True)
plt.legend()
plt.show()

# ---------------------------------------------------------
# b) I) Zona de lângă 5.5 – S2, S3, S4, S
# ---------------------------------------------------------

plt.figure(figsize=(10,6))
plt.plot(xs_edge, y2_e, label="S₂(x)", linewidth=2)
plt.plot(xs_edge, y3_e, label="S₃(x)", linewidth=2)
plt.plot(xs_edge, y4_e, label="S₄(x)", linewidth=2)
plt.plot(xs_edge, yS_e, label="S(x)", linewidth=3, color='black')

plt.title("Zona de lângă capătul intervalului (x → 5.5)")
plt.xlabel("x")
plt.ylabel("Valoare")
plt.grid(True)
plt.legend()
plt.show()

# ---------------------------------------------------------
# b) II) Pe mulțimea de divergență – S2, S3, S4
# ---------------------------------------------------------

# Stânga
y2_L = [partial_sum(x, 2) for x in xs_div_left]
y3_L = [partial_sum(x, 3) for x in xs_div_left]
y4_L = [partial_sum(x, 4) for x in xs_div_left]

# Dreapta
y2_R = [partial_sum(x, 2) for x in xs_div_right]
y3_R = [partial_sum(x, 3) for x in xs_div_right]
y4_R = [partial_sum(x, 4) for x in xs_div_right]

plt.figure(figsize=(10,6))
plt.plot(xs_div_left, y2_L, label="S₂(x) – stânga")
plt.plot(xs_div_left, y3_L, label="S₃(x) – stânga")
plt.plot(xs_div_left, y4_L, label="S₄(x) – stânga")

plt.plot(xs_div_right, y2_R, label="S₂(x) – dreapta")
plt.plot(xs_div_right, y3_R, label="S₃(x) – dreapta")
plt.plot(xs_div_right, y4_R, label="S₄(x) – dreapta")

plt.title("Sume parțiale pe mulțimea de divergență")
plt.xlabel("x")
plt.ylabel("Valoare")
plt.grid(True)
plt.legend()
plt.show()

# ---------------------------------------------------------
# Diferențele S(x) − Sₙ(x) în zona centrală
# ---------------------------------------------------------

d2 = np.abs(yS_c - y2_c)
d3 = np.abs(yS_c - y3_c)
d4 = np.abs(yS_c - y4_c)

plt.figure(figsize=(10,6))
plt.plot(xs_center, d2, label="|S - S₂|", linewidth=2)
plt.plot(xs_center, d3, label="|S - S₃|", linewidth=2)
plt.plot(xs_center, d4, label="|S - S₄|", linewidth=2)

plt.yscale("log")
plt.title("Diferențele în zona centrală (scară logaritmică)")
plt.xlabel("x")
plt.ylabel("Diferență (log)")
plt.grid(True)
plt.legend()
plt.show()

# ---------------------------------------------------------
# Animație – convergența sumelor parțiale în zona centrală
# ---------------------------------------------------------

fig, ax = plt.subplots(figsize=(10,6))
ax.plot(xs_center, yS_c, color='black', linewidth=3, label="S(x)")
line, = ax.plot([], [], color='red', linewidth=2, label="S_n(x)")

ax.set_xlim(xs_center.min(), xs_center.max())
ax.set_ylim(yS_c.min() - 0.1, yS_c.max() + 0.1)

ax.set_title("Convergența sumelor parțiale (zona centrală)")
ax.set_xlabel("x")
ax.set_ylabel("Valoare")
ax.grid(True)
ax.legend()

def update(n):
    y_n = np.array([partial_sum(x, n) for x in xs_center])
    line.set_data(xs_center, y_n)
    ax.set_title(f"Convergența sumelor parțiale – n = {n}")
    return line,

ani = FuncAnimation(fig, update, frames=range(1, 21), interval=300, blit=True)
plt.show()

# ---------------------------------------------------------
# Eroarea |S(x) − Sₙ(x)| pentru n = 2,3,4,10,20
# ---------------------------------------------------------

plt.figure(figsize=(10,6))

for n in [2, 3, 4, 10, 20]:
    err = np.abs(yS_c - np.array([partial_sum(x, n) for x in xs_center]))
    plt.plot(xs_center, err, label=f"n={n}", linewidth=2)

plt.yscale("log")
plt.title("Eroarea |S(x) − Sₙ(x)| (scară logaritmică)")
plt.xlabel("x")
plt.ylabel("Eroare (log)")
plt.grid(True)
plt.legend()
plt.show()
