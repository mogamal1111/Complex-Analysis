
"""
Complex Analysis in Engineering Applications
Section 2.4: Complex Integration

Numerical contour integration, path dependence,
path independence, and mathematical validation.
"""

from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = ROOT / "figures" / "complex_integration"
RESULTS_DIR = ROOT / "results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 11,
    "axes.titlesize": 12,
    "figure.facecolor": "white",
    "savefig.dpi": 300
})

BLUE = "#24578A"
ORANGE = "#B65D32"
GREEN = "#25866E"


# --------------------------------------------------
# 2. Mathematical Functions
# --------------------------------------------------

def analytic_function(z):
    """An entire function with path-independent integrals."""
    return z


def conjugate_function(z):
    """A non-analytic function with path-dependent integrals."""
    return np.conj(z)


# --------------------------------------------------
# 3. Contour Parametrization
# --------------------------------------------------

def straight_line(t):
    return t * (1 + 1j)


def straight_line_derivative(t):
    return 1 + 1j


def horizontal_segment(t):
    return t


def horizontal_derivative(t):
    return 1


def vertical_segment(t):
    return 1 + 1j*t


def vertical_derivative(t):
    return 1j


def parabolic_path(t):
    return t + 1j*t**2


def parabolic_derivative(t):
    return 1 + 2j*t


CONTOURS = {
    "Straight line": [
        (straight_line, straight_line_derivative)
    ],

    "Piecewise linear": [
        (horizontal_segment, horizontal_derivative),
        (vertical_segment, vertical_derivative)
    ],

    "Parabolic": [
        (parabolic_path, parabolic_derivative)
    ]
}


# --------------------------------------------------
# 4. Numerical Contour Integration
# --------------------------------------------------

def integrate_segment(function, path, derivative):
    """
    Evaluate a complex contour integral by integrating
    its real and imaginary components separately.
    """

    def integrand(t):
        return function(path(t)) * derivative(t)

    real_part, _ = quad(
        lambda t: np.real(integrand(t)),
        0, 1,
        epsabs=1e-12,
        epsrel=1e-12
    )

    imaginary_part, _ = quad(
        lambda t: np.imag(integrand(t)),
        0, 1,
        epsabs=1e-12,
        epsrel=1e-12
    )

    return complex(real_part, imaginary_part)


def integrate_contour(function, segments):
    """Evaluate an integral along a complete contour."""

    total = 0j

    for path, derivative in segments:

        total += integrate_segment(
            function,
            path,
            derivative
        )

    return total


# --------------------------------------------------
# 5. Analytical Benchmarks
# --------------------------------------------------

EXACT_RESULTS = {
    "f(z) = z": {
        "Straight line": 1j,
        "Piecewise linear": 1j,
        "Parabolic": 1j
    },

    "f(z) = conjugate(z)": {
        "Straight line": 1 + 0j,
        "Piecewise linear": 1 + 1j,
        "Parabolic": 1 + 1j/3
    }
}


# --------------------------------------------------
# 6. Numerical Verification
# --------------------------------------------------

def verify_integrals():

    print("=" * 70)
    print("COMPLEX INTEGRATION ANALYSIS")
    print("=" * 70)

    print("Initial point: z0 = 0")
    print("Final point:   z1 = 1 + i")

    functions = {
        "f(z) = z": analytic_function,
        "f(z) = conjugate(z)": conjugate_function
    }

    results = []

    for name, function in functions.items():

        print("\n" + "-" * 70)
        print(f"Function: {name}")
        print("-" * 70)

        for path_name, segments in CONTOURS.items():

            numerical = integrate_contour(
                function,
                segments
            )

            exact = EXACT_RESULTS[name][path_name]

            error = abs(numerical - exact)

            results.append({
                "function": name,
                "path": path_name,
                "numerical": numerical,
                "exact": exact,
                "error": error
            })

            print(f"\nPath: {path_name}")
            print(f"Numerical integral: {numerical:.10f}")
            print(f"Exact integral:     {exact:.10f}")
            print(f"Absolute error:     {error:.2e}")

    return results


# --------------------------------------------------
# 7. Integration Path Visualization
# --------------------------------------------------

def plot_integration_paths():

    fig, ax = plt.subplots(
        figsize=(6.5, 5)
    )

    t = np.linspace(0, 1, 300)

    straight = straight_line(t)
    parabola = parabolic_path(t)

    horizontal = horizontal_segment(t)
    vertical = vertical_segment(t)

    # Straight-line contour
    ax.plot(
        straight.real,
        straight.imag,
        color=BLUE,
        linewidth=2,
        label=r"$C_1$: Straight line"
    )

    # Piecewise linear contour
    ax.plot(
        np.real(horizontal),
        np.imag(horizontal),
        color=ORANGE,
        linestyle="--",
        linewidth=2,
        label=r"$C_2$: Piecewise linear"
    )

    ax.plot(
        np.real(vertical),
        np.imag(vertical),
        color=ORANGE,
        linestyle="--",
        linewidth=2
    )

    # Parabolic contour
    ax.plot(
        parabola.real,
        parabola.imag,
        color=GREEN,
        linewidth=2,
        linestyle="-.",
        label=r"$C_3$: Parabolic"
    )

    # Endpoints and intermediate point
    ax.scatter(
        [0, 1, 1],
        [0, 0, 1],
        color="black",
        s=35,
        zorder=5
    )

    ax.annotate(
        r"$z_0=0$",
        (0, 0),
        xytext=(-5, -18),
        textcoords="offset points"
    )

    ax.annotate(
        r"$1$",
        (1, 0),
        xytext=(6, -16),
        textcoords="offset points"
    )

    ax.annotate(
        r"$z_1=1+i$",
        (1, 1),
        xytext=(8, 5),
        textcoords="offset points"
    )

    # Direction arrows
    arrow_paths = [
        (straight_line, BLUE, 0.40, 0.55),
        (horizontal_segment, ORANGE, 0.40, 0.60),
        (vertical_segment, ORANGE, 0.40, 0.60),
        (parabolic_path, GREEN, 0.65, 0.80)
    ]

    for path, color, start_t, end_t in arrow_paths:

        start = path(start_t)
        end = path(end_t)

        ax.annotate(
            "",
            xy=(np.real(end), np.imag(end)),
            xytext=(np.real(start), np.imag(start)),
            arrowprops=dict(
                arrowstyle="->",
                color=color,
                linewidth=1.8
            )
        )

    ax.axhline(
        0, color="gray", linewidth=0.8
    )

    ax.axvline(
        0, color="gray", linewidth=0.8
    )

    ax.set_xlim(-0.2, 1.3)
    ax.set_ylim(-0.2, 1.2)

    ax.set_aspect("equal")
    ax.set_xlabel(r"Real Axis $\mathrm{Re}(z)$")
    ax.set_ylabel(r"Imaginary Axis $\mathrm{Im}(z)$")

    ax.set_title("Complex Integration Contours")
    ax.grid(alpha=0.15)

    ax.legend(
        loc="upper left",
        fontsize=9
    )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "integration_paths.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 8. Path Dependence Comparison
# --------------------------------------------------

def plot_integral_comparison(results):

    function_names = [
        "f(z) = z",
        "f(z) = conjugate(z)"
    ]

    titles = [
        r"(a) $f(z)=z$: Path Independent",
        r"(b) $f(z)=\overline{z}$: Path Dependent"
    ]

    fig, axes = plt.subplots(
        1, 2,
        figsize=(10, 4.5)
    )

    positions = np.arange(3)
    width = 0.32

    for ax, name, title in zip(
        axes, function_names, titles
    ):

        selected = [
            row for row in results
            if row["function"] == name
        ]

        values = np.array([
            row["numerical"]
            for row in selected
        ])

        # Suppress insignificant round-off for display only.
        values.real[np.abs(values.real) < 1e-12] = 0
        values.imag[np.abs(values.imag) < 1e-12] = 0

        real_bars = ax.bar(
            positions - width/2,
            values.real,
            width,
            color=BLUE,
            label="Real component"
        )

        imaginary_bars = ax.bar(
            positions + width/2,
            values.imag,
            width,
            color=ORANGE,
            label="Imaginary component"
        )

        ax.bar_label(
            real_bars,
            fmt="%.3f",
            padding=3,
            fontsize=9
        )

        ax.bar_label(
            imaginary_bars,
            fmt="%.3f",
            padding=3,
            fontsize=9
        )

        ax.set_xticks(positions)

        ax.set_xticklabels([
            "Straight\nline",
            "Piecewise\nlinear",
            "Parabolic"
        ])

        ax.set_ylim(0, 1.35)
        ax.set_ylabel("Integral component")
        ax.set_title(title)
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)
        ax.legend(fontsize=9)

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "path_dependence_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 9. Numerical Error Visualization
# --------------------------------------------------

def plot_numerical_errors(results):

    labels = [
        f"{row['path']}\n"
        + (
            "f(z) = z"
            if row["function"] == "f(z) = z"
            else "f(z) = conj(z)"
        )
        for row in results
    ]

    errors = [
        row["error"] for row in results
    ]

    fig, ax = plt.subplots(
        figsize=(9, 4.5)
    )

    positions = np.arange(len(errors))

    ax.bar(
        positions,
        errors,
        color=[BLUE]*3 + [ORANGE]*3
    )

    ax.set_xticks(positions)
    ax.set_xticklabels(labels, fontsize=9)

    ax.set_ylabel("Absolute numerical error")
    ax.set_title(
        "Numerical and Analytical Integration Accuracy"
    )

    ax.ticklabel_format(
        axis="y",
        style="sci",
        scilimits=(0, 0)
    )

    ax.set_ylim(
        0,
        max(max(errors)*1.4, 1e-16)
    )

    for index, error in enumerate(errors):

        ax.annotate(
            f"{error:.1e}",
            (index, error),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            fontsize=9
        )

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "numerical_integration_error.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 10. Export Results
# --------------------------------------------------

def export_results(results):

    output_file = (
        RESULTS_DIR / "complex_integration_results.csv"
    )

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Function",
            "Contour",
            "Numerical Real",
            "Numerical Imaginary",
            "Exact Real",
            "Exact Imaginary",
            "Absolute Error"
        ])

        for row in results:

            writer.writerow([
                row["function"],
                row["path"],
                row["numerical"].real,
                row["numerical"].imag,
                row["exact"].real,
                row["exact"].imag,
                row["error"]
            ])

    print(f"\nCSV results saved in: {output_file}")


# --------------------------------------------------
# 11. Mathematical Validation
# --------------------------------------------------

def validate_results(results):

    for row in results:

        assert row["error"] < 1e-10, (
            f"Validation failed: "
            f"{row['function']} - {row['path']}"
        )

    analytic_values = [
        row["numerical"]
        for row in results
        if row["function"] == "f(z) = z"
    ]

    conjugate_values = [
        row["numerical"]
        for row in results
        if row["function"] == "f(z) = conjugate(z)"
    ]

    # Validate path independence
    assert np.allclose(
        analytic_values,
        1j,
        rtol=0,
        atol=1e-10
    )

    # Validate path dependence for selected contours
    for i in range(len(conjugate_values)):
        for j in range(i + 1, len(conjugate_values)):

            assert not np.isclose(
                conjugate_values[i],
                conjugate_values[j],
                rtol=0,
                atol=1e-10
            )

    print("\n" + "-" * 70)
    print("MATHEMATICAL VALIDATION")
    print("-" * 70)

    print("All numerical validation tests passed.")
    print("Path independence successfully verified.")
    print("Path dependence successfully demonstrated.")

    max_error = max(
        row["error"] for row in results
    )

    print(f"Maximum absolute error: {max_error:.2e}")


# --------------------------------------------------
# 12. Main Program
# --------------------------------------------------

def main():

    results = verify_integrals()

    validate_results(results)

    plot_integration_paths()
    plot_integral_comparison(results)
    plot_numerical_errors(results)

    export_results(results)

    print("\n" + "=" * 70)
    print("Analysis completed successfully.")
    print(f"Figures saved in: {OUTPUT_DIR}")
    print("=" * 70)


if __name__ == "__main__":
    main()
