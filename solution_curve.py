import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt


rho = 0.988
y = 0.13
k = 0.5
X_0 = 0.15
S_0 = 45.84

def system(vars, t):
    X, S = vars
    growth_term = (rho * S * X) / (S + k)
    dXdt = growth_term
    dSdt = -(1/y) * growth_term
    return [dXdt, dSdt]

t = np.linspace(0, 2.5, 100)
sol = odeint(system, [X_0, S_0], t)

fig, ax1 = plt.subplots(figsize=(10, 6))

color = 'tab:blue'
ax1.set_xlabel('Time (Days)')
ax1.set_ylabel('Biovolume', color=color)
ax1.plot(t, sol[:, 0], color=color, linewidth=2, label='Biovolume')
ax1.tick_params(axis='y', labelcolor=color)

ax2 = ax1.twinx()
color = 'tab:red'
ax2.set_ylabel('S Concentration', color=color)
ax2.plot(t, sol[:, 1], color=color, linewidth=2, label='S Concentration')
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Phytoplankton Growth Model')
fig.tight_layout()
plt.savefig('final_batch_model.png')
plt.show()

print(f"At t=2.5 days:")
print(f"X ≈ {sol[-1, 0]:.4f}")
print(f"S ≈ {sol[-1, 1]:.4f}")