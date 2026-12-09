
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

L = 0.01
N = 256
alpha = 1e-5

x = np.linspace(0, L, N, endpoint=False)
dx = L / N

T0 = 25 + 50 * np.exp(-((x - L/2) / 0.001)**2)

k = 2 * np.pi * np.fft.fftfreq(N, d=dx)

T_hat = np.fft.fft(T0)

times = [0, 0.1, 0.5, 1.0]

plt.figure(figsize=(9, 5))

for t in times:
    T_hat_t = T_hat * np.exp(-alpha * k**2 * t)
    T = np.fft.ifft(T_hat_t).real

    plt.plot(x * 1000, T, label=f"t = {t} s")

plt.xlabel("Position (mm)")
plt.ylabel("Temperature (°C)")
plt.title("Heat Diffusion in an Electronic Component")
plt.legend()
plt.grid(True)
plt.tight_layout()

output_dir = Path(__file__).resolve().parent.parent / "results" / "heat"
output_dir.mkdir(parents=True, exist_ok=True)

plt.savefig(output_dir / "heat_diffusion_plot.png", dpi=300)
plt.show()
