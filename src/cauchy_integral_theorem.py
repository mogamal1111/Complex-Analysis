
"""
Complex Analysis in Engineering Applications
Section 2.5: Cauchy's Integral Theorem

Numerical verification of closed-contour integrals,
singularity analysis, contour orientation,
and analytical benchmark validation.
"""

from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt

from complex_integration import integrate_contour


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = ROOT / "figures" / "cauchy_integral_theorem"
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
RED = "#C0392B"


# --------------------------------------------------
# 2. Mathematical Functions
# --------------------------------------------------

def polynomial_function(z):
    return z**2


def exponential_function(z):
    return np.exp(z)


def sine_function(z):
    return np.sin(z)


def reciprocal_function(z):
    return 1 / z


# --------------------------------------------------
# 3. Closed Contour Parametrization
# --------------------------------------------------

def circular_contour(
    center=0j,
    radius=1.0,
    orientation=1
):
    """Create a parametrized circular contour."""

    def path(t):
        return center + radius * np.exp(
            orientation * 2j * np.pi * t
        )

    def derivative(t):
        return (
            orientation
            * 2j
            * np.pi
            * radius
            * np.exp(orientation * 2j * np.pi * t)
        )

    return [(path, derivative)]


def elliptical_contour(a=1.5, b=0.8):
    """Create a counterclockwise elliptical contour."""

    def path(t):
        theta = 2 * np.pi * t

        return (
            a * np.cos(theta)
            + 1j * b * np.sin(theta)
        )

    def derivative(t):
        theta = 2 * np.pi * t

        return 2 * np.pi * (
            -a * np.sin(theta)
            + 1j * b * np.cos(theta)
        )

    return [(path, derivative)]


def line_segment(start, end):
    """Create a parametrized straight-line segment."""

    def path(t):
        return start + t * (end - start)

    def derivative(t):
        return end - start

    return path, derivative


def rectangular_contour():
    """Create a counterclockwise rectangular contour."""

    vertices = [
        -1.2 - 0.8j,
         1.2 - 0.8j,
         1.2 + 0.8j,
        -1.2 + 0.8j,
        -1.2 - 0.8j
    ]

    segments = []

    for i in range(len(vertices) - 1):

        segments.append(
            line_segment(
                vertices[i],
                vertices[i + 1]
            )
        )

    return segments


# --------------------------------------------------
# 4. Contour Definitions
# --------------------------------------------------

CONTOURS = {
    "Circle": circular_contour(),

    "Ellipse": elliptical_contour(),

    "Rectangle": rectangular_contour(),

    "Singularity inside": circular_contour(
        center=0j,
        radius=1
    ),

    "Singularity outside": circular_contour(
        center=2 + 0j,
        radius=1
    ),

    "Clockwise": circular_contour(
        center=0j,
        radius=1,
        orientation=-1
    )
}


# --------------------------------------------------
# 5. Numerical Test Cases
# --------------------------------------------------

def build_test_cases():

    functions = [
        ("f(z) = z^2", polynomial_function),
        ("f(z) = exp(z)", exponential_function),
        ("f(z) = sin(z)", sine_function)
    ]

    test_cases = []

    for function_name, function in functions:

        for contour_name in [
            "Circle",
            "Ellipse",
            "Rectangle"
        ]:

            test_cases.append({
                "function_name": function_name,
                "function": function,
                "contour_name": contour_name,
                "segments": CONTOURS[contour_name],
                "exact": 0j
            })

    singularity_cases = [
        ("Singularity inside", 2j * np.pi),
        ("Singularity outside", 0j),
        ("Clockwise", -2j * np.pi)
    ]

    for contour_name, exact in singularity_cases:

        test_cases.append({
            "function_name": "f(z) = 1/z",
            "function": reciprocal_function,
            "contour_name": contour_name,
            "segments": CONTOURS[contour_name],
            "exact": exact
        })

    return test_cases


# --------------------------------------------------
# 6. Numerical Verification
# --------------------------------------------------

def verify_theorem():

    print("=" * 70)
    print("CAUCHY'S INTEGRAL THEOREM")
    print("=" * 70)

    results = []

    for case in build_test_cases():

        numerical = integrate_contour(
            case["function"],
            case["segments"]
        )

        exact = case["exact"]
        error = abs(numerical - exact)

        print("\n" + "-" * 70)
        print(f"Function: {case['function_name']}")
        print(f"Contour:  {case['contour_name']}")
        print("-" * 70)

        print(f"Numerical integral: {numerical:.10f}")
        print(f"Exact integral:     {exact:.10f}")
        print(f"Absolute error:     {error:.2e}")

        results.append({
            "function": case["function_name"],
            "contour": case["contour_name"],
            "numerical": numerical,
            "exact": exact,
            "error": error
        })

    return results


# --------------------------------------------------
# 7. Complex Plane Configuration
# --------------------------------------------------

def configure_complex_plane(
    ax,
    xlim=(-2, 2),
    ylim=(-2, 2)
):

    ax.axhline(
        0, color="gray", linewidth=0.8
    )

    ax.axvline(
        0, color="gray", linewidth=0.8
    )

    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)

    ax.set_aspect("equal")

    ax.set_xlabel(r"Real Axis $\mathrm{Re}(z)$")
    ax.set_ylabel(r"Imaginary Axis $\mathrm{Im}(z)$")

    ax.grid(alpha=0.15)
    ax.set_axisbelow(True)


def draw_contour(
    ax,
    segments,
    color,
    linestyle="-",
    label=None
):
    """Draw contour segments and direction arrows."""

    t = np.linspace(0, 1, 500)

    for index, (path, _) in enumerate(segments):

        points = path(t)

        ax.plot(
            np.real(points),
            np.imag(points),
            color=color,
            linestyle=linestyle,
            linewidth=1.8,
            label=label if index == 0 else None
        )

        start = path(0.15)
        end = path(0.19)

        ax.annotate(
            "",
            xy=(end.real, end.imag),
            xytext=(start.real, start.imag),
            arrowprops=dict(
                arrowstyle="->",
                color=color,
                linewidth=1.8
            )
        )


# --------------------------------------------------
# 8. Cauchy's Integral Theorem Visualization
# --------------------------------------------------

def plot_theorem_comparison():

    fig, axes = plt.subplots(
        1, 2,
        figsize=(10, 4.8)
    )

    t = np.linspace(0, 2*np.pi, 500)

    X = np.cos(t)
    Y = np.sin(t)

    # Case A: Analytic function
    ax = axes[0]

    configure_complex_plane(
        ax,
        xlim=(-1.5, 1.5),
        ylim=(-1.5, 1.5)
    )

    ax.fill(
        X, Y,
        color=BLUE,
        alpha=0.09
    )

    draw_contour(
        ax,
        CONTOURS["Circle"],
        BLUE
    )

    ax.text(
        0, 0.18,
        "Analytic throughout",
        color=BLUE,
        fontsize=10,
        ha="center"
    )

    ax.text(
        0, -0.18,
        r"$f(z)=z^2$",
        fontsize=12,
        ha="center"
    )

    ax.text(
        0, -1.30,
        r"$\oint_C f(z)\,dz=0$",
        fontsize=13,
        color=BLUE,
        ha="center"
    )

    ax.text(
        1.05, 0.65,
        r"$C$",
        color=BLUE,
        fontsize=12
    )

    ax.set_title("(a) Analytic Region")

    # Case B: Enclosed singularity
    ax = axes[1]

    configure_complex_plane(
        ax,
        xlim=(-1.5, 1.5),
        ylim=(-1.5, 1.5)
    )

    ax.fill(
        X, Y,
        color=BLUE,
        alpha=0.09
    )

    draw_contour(
        ax,
        CONTOURS["Singularity inside"],
        BLUE
    )

    ax.scatter(
        0, 0,
        s=75,
        facecolors="white",
        edgecolors=RED,
        linewidths=2,
        zorder=5
    )

    ax.annotate(
        "Singularity",
        xy=(0, 0),
        xytext=(0.20, 0.48),
        color=RED,
        fontsize=10,
        arrowprops=dict(
            arrowstyle="->",
            color=RED,
            linewidth=1.2
        )
    )

    ax.text(
        0, -0.40,
        r"$f(z)=1/z$",
        fontsize=12,
        ha="center"
    )

    ax.text(
        0, -1.30,
        r"$\oint_C \frac{1}{z}\,dz=2\pi i$",
        fontsize=13,
        color=RED,
        ha="center"
    )

    ax.text(
        1.05, 0.65,
        r"$C$",
        color=BLUE,
        fontsize=12
    )

    ax.set_title("(b) Enclosed Singularity")

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "cauchy_theorem_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 9. Closed Contour Comparison
# --------------------------------------------------

def plot_closed_contours():

    fig, ax = plt.subplots(
        figsize=(6.5, 5.5)
    )

    configure_complex_plane(
        ax,
        xlim=(-2, 2),
        ylim=(-1.7, 1.7)
    )

    draw_contour(
        ax,
        CONTOURS["Circle"],
        BLUE,
        "-",
        "Circular contour"
    )

    draw_contour(
        ax,
        CONTOURS["Ellipse"],
        ORANGE,
        "--",
        "Elliptical contour"
    )

    draw_contour(
        ax,
        CONTOURS["Rectangle"],
        GREEN,
        "-.",
        "Rectangular contour"
    )

    ax.set_title(
        "Closed Contours in the Complex Plane"
    )

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        frameon=False,
        fontsize=9
    )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "closed_contours.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 10. Singularity Location Visualization
# --------------------------------------------------

def plot_singularity_location():

    fig, axes = plt.subplots(
        1, 2,
        figsize=(10, 4.5)
    )

    cases = [
        (
            "Singularity inside",
            "(a) Singularity Inside Contour",
            r"$I=2\pi i$"
        ),
        (
            "Singularity outside",
            "(b) Singularity Outside Contour",
            r"$I=0$"
        )
    ]

    for ax, (name, title, integral) in zip(
        axes, cases
    ):

        configure_complex_plane(
            ax,
            xlim=(-1.5, 3.5),
            ylim=(-1.8, 1.8)
        )

        draw_contour(
            ax,
            CONTOURS[name],
            BLUE
        )

        ax.scatter(
            0, 0,
            s=70,
            facecolors="white",
            edgecolors=RED,
            linewidths=2,
            zorder=5
        )

        ax.annotate(
            r"$z=0$",
            (0, 0),
            xytext=(-0.65, 0.65),
            color=RED,
            arrowprops=dict(
                arrowstyle="->",
                color=RED
            )
        )

        ax.text(
            1, -1.45,
            integral,
            ha="center",
            color=RED if name == "Singularity inside" else BLUE,
            fontsize=13
        )

        ax.set_title(title)

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "singularity_location.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 11. Analytical and Numerical Comparison
# --------------------------------------------------

def plot_integral_results(results):

    selected = [
        row for row in results
        if row["function"] == "f(z) = 1/z"
    ]

    numerical = np.array([
        row["numerical"].imag
        for row in selected
    ])

    exact = np.array([
        row["exact"].imag
        for row in selected
    ])

    # Remove insignificant round-off values
    # for visualization only.
    numerical[
        np.abs(numerical) < 1e-12
    ] = 0

    positions = np.arange(len(selected))
    width = 0.30

    fig, ax = plt.subplots(
        figsize=(7.5, 4.8)
    )

    numerical_bars = ax.bar(
        positions - width/2,
        numerical,
        width,
        color=BLUE,
        label="Numerical result"
    )

    exact_bars = ax.bar(
        positions + width/2,
        exact,
        width,
        color=ORANGE,
        label="Analytical result"
    )

    ax.bar_label(
        numerical_bars,
        fmt="%.4f",
        padding=3,
        fontsize=9
    )

    ax.bar_label(
        exact_bars,
        fmt="%.4f",
        padding=3,
        fontsize=9
    )

    ax.set_xticks(positions)

    ax.set_xticklabels([
        "Singularity\ninside",
        "Singularity\noutside",
        "Clockwise\ncontour"
    ])

    ax.axhline(
        0, color="gray", linewidth=0.8
    )

    ax.set_ylim(-8.5, 8.5)

    ax.set_ylabel("Imaginary component of integral")

    ax.set_title(
        r"Closed-Contour Integral of $f(z)=1/z$"
    )

    ax.legend(
        loc="upper center",
        fontsize=9
    )

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "closed_integral_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 12. Numerical Error Analysis
# --------------------------------------------------

def plot_numerical_errors(results):

    errors = np.array([
        row["error"]
        for row in results
    ])

    positions = np.arange(len(results))

    colors = (
        [BLUE]*3
        + [ORANGE]*3
        + [GREEN]*3
        + [RED]*3
    )

    labels = [
        "z^2\nCircle",
        "z^2\nEllipse",
        "z^2\nRectangle",
        "exp(z)\nCircle",
        "exp(z)\nEllipse",
        "exp(z)\nRectangle",
        "sin(z)\nCircle",
        "sin(z)\nEllipse",
        "sin(z)\nRectangle",
        "1/z\nInside",
        "1/z\nOutside",
        "1/z\nClockwise"
    ]

    fig, ax = plt.subplots(
        figsize=(12, 4.8)
    )

    ax.bar(
        positions,
        errors,
        color=colors
    )

    ax.set_xticks(positions)

    ax.set_xticklabels(
        labels,
        fontsize=8
    )

    ax.set_ylabel("Absolute numerical error")

    ax.set_title(
        "Cauchy's Integral Theorem: Numerical Accuracy"
    )

    ax.ticklabel_format(
        axis="y",
        style="sci",
        scilimits=(0, 0)
    )

    ax.set_ylim(
        0,
        max(np.max(errors)*1.35, 1e-16)
    )

    for index, error in enumerate(errors):

        ax.annotate(
            f"{error:.1e}",
            (index, error),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            fontsize=8
        )

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "cauchy_numerical_error.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 13. CSV Results Export
# --------------------------------------------------

def export_results(results):

    output_file = (
        RESULTS_DIR / "cauchy_integral_theorem_results.csv"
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
                row["contour"],
                row["numerical"].real,
                row["numerical"].imag,
                row["exact"].real,
                row["exact"].imag,
                row["error"]
            ])

    print(f"\nCSV results saved in: {output_file}")


# --------------------------------------------------
# 14. Mathematical Validation
# --------------------------------------------------

def validate_results(results):

    tolerance = 1e-10

    assert len(results) == 12

    for row in results:

        assert row["error"] < tolerance, (
            f"Validation failed: "
            f"{row['function']} - {row['contour']}"
        )

    # Entire functions have zero closed-contour integrals.
    for row in results[:9]:

        assert abs(
            row["numerical"]
        ) < tolerance

    # Enclosed singularity
    assert np.isclose(
        results[9]["numerical"],
        2j*np.pi,
        rtol=0,
        atol=tolerance
    )

    # External singularity
    assert abs(
        results[10]["numerical"]
    ) < tolerance

    # Reversed orientation
    assert np.isclose(
        results[11]["numerical"],
        -2j*np.pi,
        rtol=0,
        atol=tolerance
    )

    max_error = max(
        row["error"] for row in results
    )

    print("\n" + "-" * 70)
    print("MATHEMATICAL VALIDATION")
    print("-" * 70)

    print("All 12 numerical validation tests passed.")
    print("Cauchy's Integral Theorem verified for selected examples.")
    print("Enclosed singularity effect demonstrated.")
    print("External singularity case verified.")
    print("Contour orientation effect verified.")

    print(f"Maximum absolute error: {max_error:.2e}")


# --------------------------------------------------
# 15. Main Program
# --------------------------------------------------

def main():

    results = verify_theorem()

    validate_results(results)

    plot_theorem_comparison()
    plot_closed_contours()
    plot_singularity_location()
    plot_integral_results(results)
    plot_numerical_errors(results)

    export_results(results)

    print("\n" + "=" * 70)
    print("Analysis completed successfully.")
    print(f"Figures saved in: {OUTPUT_DIR}")
    print("=" * 70)


if __name__ == "__main__":
    main()
