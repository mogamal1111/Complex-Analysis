# Complex Analysis

**Complex Analysis in Engineering Applications** — a Python companion to the engineering mathematics report, covering Part 2 (Analytic Functions and Mathematical Methods) and Part 5 (Signal Processing and Heat Transfer).

The repository combines mathematical demonstrations, symbolic and numerical calculations, and engineering simulations. It includes the input data, generated figures, and numerical results needed to reproduce the examples.

## Getting started

Use Python 3.11 or later (Python 3.13 is recommended for consistency with the original project). Open a terminal in the repository root.

```bash
python -m pip install -r requirements.txt
```

An optional isolated environment can be created with `python -m venv .venv`. On Windows PowerShell, activate it with `.\.venv\Scripts\Activate.ps1`; on macOS/Linux, use `source .venv/bin/activate`.

## Part 2 — Analytic Functions and Mathematical Methods

| Section | Script | Purpose |
| --- | --- | --- |
| 2.1 | `src/complex_differentiation.py` | Directional difference quotients for analytic and non-analytic functions |
| 2.2 | `src/analytic_functions.py` | Open neighborhoods, entire functions, singularities and isolated differentiability |
| 2.3 | `src/cauchy_riemann.py` | Symbolic partial derivatives, Cauchy–Riemann residuals and orthogonal level curves |
| 2.4 | `src/complex_integration.py` | Numerical contour integration and path dependence |
| 2.5 | `src/cauchy_integral_theorem.py` | Closed-contour integration, singularity location and orientation |

Run the examples individually:

```bash
python src/complex_differentiation.py
python src/analytic_functions.py
python src/cauchy_riemann.py
python src/complex_integration.py
python src/cauchy_integral_theorem.py
```

### Mathematical results

- For `f(z) = z²`, directional difference quotients at `z = 1+i` approach `2+2i`; for `f(z) = conjugate(z)`, they depend on the approach angle.
- Polynomial functions are entire; `1/z` is analytic away from zero; `|z|²` is differentiable only at zero and is nowhere analytic.
- The Cauchy–Riemann equations are verified symbolically for selected functions. The real and imaginary level curves of `z²` are orthogonal at regular points.
- Integration of `f(z) = z` from `0` to `1+i` yields `i` along all three selected paths. Integration of `conjugate(z)` yields `1`, `1+i`, and `1+i/3` along the straight, piecewise linear, and parabolic paths, respectively.
- The closed-contour integrals of the selected entire functions vanish within numerical tolerance. For `1/z`, a counterclockwise circle enclosing zero yields `2πi`, a circle excluding zero yields zero, and reversing the enclosing circle yields `-2πi`.

The numerical tests use analytical benchmark values and an absolute tolerance of `1e-10` for contour integrals. These examples illustrate the mathematical results; numerical experiments do not constitute general proofs.

### Selected figures

| Differentiation | Analytic functions |
| --- | --- |
| ![Approach directions](figures/differentiation/approach_directions.png) | ![Open neighborhood](figures/analytic_functions/complex_neighborhood.png) |
| **Cauchy–Riemann equations** | **Complex integration** |
| ![Orthogonal level curves](figures/cauchy_riemann/orthogonal_level_curves.png) | ![Integration contours](figures/complex_integration/integration_paths.png) |

![Cauchy's integral theorem and enclosed singularity](figures/cauchy_integral_theorem/cauchy_theorem_comparison.png)

Numerical data: [complex integration CSV](results/complex_integration_results.csv) and [Cauchy's integral theorem CSV](results/cauchy_integral_theorem_results.csv).

## Part 5 — Complex Analysis in Signal Processing and Heat Transfer

### Audio processing

```bash
python src/audio_fourier.py
```

Librosa loads the supplied audio signal. NumPy computes the discrete Fourier transform using FFT, and the script calculates magnitude and phase. The output compares the time-domain waveform with its shifted frequency magnitude spectrum.

![Audio Fourier analysis](results/audio/audio_fourier_analysis.png)

### Image processing

```bash
python src/image_fourier.py
```

Pillow loads the supplied E-JUST building image and converts it to grayscale. NumPy computes the two-dimensional DFT using `fft2`. Gaussian low-pass and complementary high-pass filters are applied in the frequency domain, followed by inverse transforms. Low-pass filtering suppresses fine detail, whereas high-pass filtering emphasizes edges and high-frequency detail.

![Image Fourier analysis](results/images/image_fourier_analysis.png)

### Heat diffusion

```bash
python src/heat_diffusion.py
```

The simulation models one-dimensional diffusion of an initial localized temperature increase using Fourier coefficients and inverse FFT. The spectral implementation assumes periodic spatial boundaries and no ongoing heat source. It illustrates heat redistribution rather than a complete electronic-device thermal model.

| Parameter | Value |
| --- | --- |
| Component length | 0.01 m |
| Spatial samples | 256 |
| Thermal diffusivity | 1e-5 m²/s |
| Background temperature | 25 °C |
| Peak initial temperature increase | 50 °C |
| Simulation times | 0, 0.1, 0.5, 1.0 s |

![Heat diffusion](results/heat/heat_diffusion_plot.png)

The Part 5 scripts display plots interactively; close the plot window to complete execution if necessary. For non-interactive runs, use the Matplotlib Agg backend.

## Repository structure

```text
Complex-Analysis/
├── data/
│   ├── audio/trumpet.wav
│   └── images/input_image.webp
├── figures/
│   ├── analytic_functions/
│   ├── cauchy_integral_theorem/
│   ├── cauchy_riemann/
│   ├── complex_integration/
│   └── differentiation/
├── results/
│   ├── audio/
│   ├── heat/
│   ├── images/
│   ├── cauchy_integral_theorem_results.csv
│   └── complex_integration_results.csv
├── src/
│   ├── analytic_functions.py
│   ├── audio_fourier.py
│   ├── cauchy_integral_theorem.py
│   ├── cauchy_riemann.py
│   ├── complex_differentiation.py
│   ├── complex_integration.py
│   ├── heat_diffusion.py
│   └── image_fourier.py
├── .gitignore
├── README.md
└── requirements.txt
```

All paths are resolved relative to the script location. Keep `complex_integration.py` and `cauchy_integral_theorem.py` in the same directory because the latter imports the numerical integration function from the former. Running the scripts regenerates their associated PNG and CSV outputs.

## Dependencies and validation

Direct third-party dependencies: NumPy, Matplotlib, SymPy, SciPy, Librosa and Pillow. Transitive dependencies are installed automatically by pip.

All eight scripts were executed successfully in the merged project using a non-interactive Matplotlib backend. The Cauchy–Riemann symbolic checks, six complex integration benchmarks, and twelve closed-contour integration benchmarks passed. The environment used NumPy 2.3.5, Matplotlib 3.10.8, SymPy 1.14.0, SciPy 1.17.0, Librosa 0.11.0 and Pillow 12.3.0. The dependency list is intentionally unpinned; exact floating-point errors and plot rendering may vary across environments.

## References and resources

- Bulboacă, T., Joshi, S. B., & Goswami, P. (2019). *Complex Analysis: Theory and Applications*. De Gruyter. https://doi.org/10.1515/9783110657869
- MIT OpenCourseWare, *Complex Variables with Applications*: https://ocw.mit.edu/courses/18-04-complex-variables-with-applications-spring-2018/pages/lecture-notes/
- Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261–272. https://doi.org/10.1038/s41592-019-0686-2
- NumPy Fourier transforms: https://numpy.org/doc/stable/reference/routines.fft.html
- SymPy calculus: https://docs.sympy.org/latest/tutorials/intro-tutorial/calculus.html
- Librosa documentation: https://librosa.org/doc/latest/index.html

## Project contributions

Part 2 and Part 5 were developed as separate contributions to the group report and combined into this repository. The supplied audio and image are retained as project inputs. Their original ownership and licensing are not established by the supplied files; verify permission before public redistribution.
