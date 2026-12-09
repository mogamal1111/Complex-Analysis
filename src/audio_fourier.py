
from pathlib import Path

import numpy as np
import librosa
import librosa.display
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent.parent

audio_path = PROJECT_DIR / "data" / "audio" / "trumpet.wav"
results_dir = PROJECT_DIR / "results" / "audio"
results_dir.mkdir(parents=True, exist_ok=True)

y, sr = librosa.load(audio_path)

y_dft = np.fft.fft(y)
frequencies = np.fft.fftfreq(len(y), d=1/sr)

magnitude = np.abs(y_dft)
phase = np.angle(y_dft)

print("Complex coefficient:", y_dft[1])
print("Magnitude:", magnitude[1])
print("Phase:", phase[1], "radians")

shifted_dft = np.fft.fftshift(y_dft)
shifted_frequencies = np.fft.fftshift(frequencies)
shifted_magnitude = np.abs(shifted_dft)

fig, ax = plt.subplots(2, 1, figsize=(10, 7))

librosa.display.waveshow(y, sr=sr, ax=ax[0])
ax[0].set_title("Audio Signal - Time Domain")
ax[0].set_xlabel("Time (seconds)")
ax[0].set_ylabel("Amplitude")

ax[1].plot(shifted_frequencies, shifted_magnitude)
ax[1].set_title("Fourier Transform - Frequency Domain")
ax[1].set_xlabel("Frequency (Hz)")
ax[1].set_ylabel("Magnitude")

plt.tight_layout()
plt.savefig(results_dir / "audio_fourier_analysis.png", dpi=300)
plt.show()
