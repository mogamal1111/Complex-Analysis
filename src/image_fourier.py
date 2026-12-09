
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

PROJECT_DIR = Path(__file__).resolve().parent.parent

image_path = PROJECT_DIR / "data" / "images" / "input_image.webp"
results_dir = PROJECT_DIR / "results" / "images"
results_dir.mkdir(parents=True, exist_ok=True)

image = Image.open(image_path).convert("L")
image_array = np.asarray(image, dtype=np.float32)

height, width = image_array.shape

image_fft = np.fft.fft2(image_array)
image_fft_shifted = np.fft.fftshift(image_fft)

magnitude_spectrum = np.log1p(np.abs(image_fft_shifted))

y, x = np.ogrid[:height, :width]
center_y, center_x = height // 2, width // 2

distance = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)

cutoff = 0.08 * min(height, width)

low_pass_filter = np.exp(-(distance ** 2) / (2 * cutoff ** 2))
high_pass_filter = 1 - low_pass_filter

low_pass_fft = image_fft_shifted * low_pass_filter
high_pass_fft = image_fft_shifted * high_pass_filter

low_pass_image = np.fft.ifft2(
    np.fft.ifftshift(low_pass_fft)
).real

high_pass_image = np.fft.ifft2(
    np.fft.ifftshift(high_pass_fft)
).real

high_pass_display = np.abs(high_pass_image)

plt.figure(figsize=(14, 8))

plt.subplot(2, 3, 1)
plt.imshow(image_array, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(magnitude_spectrum, cmap="gray")
plt.title("Fourier Magnitude Spectrum")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(low_pass_filter, cmap="gray")
plt.title("Low-pass Filter")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(low_pass_image, cmap="gray")
plt.title("Low-pass Filtered Image")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(high_pass_filter, cmap="gray")
plt.title("High-pass Filter")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(
    high_pass_display,
    cmap="gray",
    vmin=0,
    vmax=np.percentile(high_pass_display, 99)
)
plt.title("High-pass Filtered Image")
plt.axis("off")

plt.tight_layout()
plt.savefig(results_dir / "image_fourier_analysis.png", dpi=300)
plt.show()

plt.imsave(
    results_dir / "low_pass_blur.png",
    low_pass_image,
    cmap="gray"
)

plt.imsave(
    results_dir / "high_pass_edges.png",
    high_pass_display,
    cmap="gray",
    vmin=0,
    vmax=np.percentile(high_pass_display, 99)
)

print("Original image shape:", image_array.shape)
print("Fourier transform shape:", image_fft.shape)
print("Low-pass image shape:", low_pass_image.shape)
print("High-pass image shape:", high_pass_image.shape)
