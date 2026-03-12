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

xs = np.linspace(-5, 10, 800)
xs_conv = np.linspace(0.5001, 5.4999, 600)
xs_center = np.linspace(2.5, 3.5, 400)
xs_edge = np.linspace(5.3, 5.4999, 400)
xs_div_left = np.linspace(-5, 0.5, 400)
xs_div_right = np.linspace(5.5, 10, 400)

# ---------------------------------------------------------
# Calcul
# ---------------------------------------------------------

conv_values = [1 if converge(x) else 0 for x in xs]

def compute(xs_local):
    return (
        np.array([partial_sum(x, 2) for x in xs_local]),
        np.array([partial_sum(x, 3) for x in xs_local]),
        np.array([partial_sum(x, 4) for x in xs_local]),
        np.array([S(x) for x in xs_local])
    )

y2_c, y3_c, y4_c, yS_c = compute(xs_center)
y2_e, y3_e, y4_e, yS_e = compute(xs_edge)

y2_L = np.array([partial_sum(x, 2) for x in xs_div_left])
y3_L = np.array([partial_sum(x, 3) for x in xs_div_left])
y4_L = np.array([partial_sum(x, 4) for x in xs_div_left])

y2_R = np.array([partial_sum(x, 2) for x in xs_div_right])
y3_R = np.array([partial_sum(x, 3) for x in xs_div_right])
y4_R = np.array([partial_sum(x, 4) for x in xs_div_right])

d2 = np.abs(yS_c - y2_c)
d3 = np.abs(yS_c - y3_c)
d4 = np.abs(yS_c - y4_c)

# ---------------------------------------------------------
# SUBPLOT-URI
# ---------------------------------------------------------

fig, axs = plt.subplots(4, 2, figsize=(15, 18))
fig.suptitle("Seria de puteri – toate reprezentările într-o singură figură", fontsize=18)

# ---------------- a) Mulțimea de convergență ----------------
axs[0,0].plot(xs, conv_values)
axs[0,0].set_title("a) Mulțimea de convergență")
axs[0,0].set_xlabel("x")
axs[0,0].set_ylabel("Convergență")
axs[0,0].grid(True)

# ---------------- b) Convergență – zona centrală ----------------
axs[0,1].plot(xs_center, y2_c, label="S₂")
axs[0,1].plot(xs_center, y3_c, label="S₃")
axs[0,1].plot(xs_center, y4_c, label="S₄")
axs[0,1].plot(xs_center, yS_c, label="S", linewidth=3, color='black')
axs[0,1].set_title("b) Zona centrală – S₂, S₃, S₄, S")
axs[0,1].grid(True)
axs[0,1].legend()

# ---------------- b) Convergență – zona de lângă 5.5 ----------------
axs[1,0].plot(xs_edge, y2_e, label="S₂")
axs[1,0].plot(xs_edge, y3_e, label="S₃")
axs[1,0].plot(xs_edge, y4_e, label="S₄")
axs[1,0].plot(xs_edge, yS_e, label="S", linewidth=3, color='black')
axs[1,0].set_title("b) Zona de lângă 5.5 – S₂, S₃, S₄, S")
axs[1,0].grid(True)
axs[1,0].legend()

# ---------------- b) Divergență – stânga ----------------
axs[1,1].plot(xs_div_left, y2_L, label="S₂")
axs[1,1].plot(xs_div_left, y3_L, label="S₃")
axs[1,1].plot(xs_div_left, y4_L, label="S₄")
axs[1,1].set_title("b) Divergență – partea stângă")
axs[1,1].grid(True)
axs[1,1].legend()

# ---------------- b) Divergență – dreapta ----------------
axs[2,0].plot(xs_div_right, y2_R, label="S₂")
axs[2,0].plot(xs_div_right, y3_R, label="S₃")
axs[2,0].plot(xs_div_right, y4_R, label="S₄")
axs[2,0].set_title("b) Divergență – partea dreaptă")
axs[2,0].grid(True)
axs[2,0].legend()

# ---------------- Diferențe S - Sₙ ----------------
axs[2,1].plot(xs_center, d2, label="|S - S₂|")
axs[2,1].plot(xs_center, d3, label="|S - S₃|")
axs[2,1].plot(xs_center, d4, label="|S - S₄|")
axs[2,1].set_yscale("log")
axs[2,1].set_title("Diferențele S(x) − Sₙ(x) (log)")
axs[2,1].grid(True)
axs[2,1].legend()

# ---------------- Erori pentru n mari ----------------
for n in [2, 3, 4, 10, 20]:
    err = np.abs(yS_c - np.array([partial_sum(x, n) for x in xs_center]))
    axs[3,0].plot(xs_center, err, label=f"n={n}")

axs[3,0].set_yscale("log")
axs[3,0].set_title("Erori |S - Sₙ| pentru n=2,3,4,10,20")
axs[3,0].grid(True)
axs[3,0].legend()

# ---------------- Placeholder pentru animație ----------------
axs[3,1].text(0.5, 0.5, "Animația se afișează separat", ha='center', va='center', fontsize=14)
axs[3,1].set_title("Animație (separat)")
axs[3,1].axis("off")

plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.show()
