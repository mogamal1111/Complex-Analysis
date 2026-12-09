
"""
Complex Analysis in Engineering Applications
Section 2.2: Analytic Functions

Visualization of complex neighborhoods,
analytic regions, and isolated singularities.
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = ROOT / "figures" / "analytic_functions"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 11,
    "axes.titlesize": 12,
    "figure.facecolor": "white",
    "savefig.dpi": 300
})

BLUE = "#24578A"
ORANGE = "#B65D32"
RED = "#C0392B"


# --------------------------------------------------
# 2. Mathematical Functions
# --------------------------------------------------

def entire_function(z):
    """Polynomial function analytic everywhere."""
    return z**2 + 3*z + 1


def entire_derivative(z):
    """Exact derivative of the polynomial function."""
    return 2*z + 3


def reciprocal_function(z):
    """Function with a singularity at the origin."""
    return 1 / z


def reciprocal_derivative(z):
    """Exact derivative of the reciprocal function."""
    return -1 / z**2


def modulus_squared(z):
    """Function differentiable only at the origin."""
    return np.abs(z)**2


# --------------------------------------------------
# 3. Numerical Analysis
# --------------------------------------------------

def difference_quotient(function, z0, h, theta):
    """Calculate the directional difference quotient."""

    dz = h * np.exp(1j * theta)

    return (function(z0 + dz) - function(z0)) / dz


def verify_analytic_functions():
    """Compare analyticity and differentiability examples."""

    print("=" * 65)
    print("ANALYTIC FUNCTIONS ANALYSIS")
    print("=" * 65)

    z0 = 1 + 1j
    h = 1e-6

    # Case 1: Entire function
    print("\nCase 1: f(z) = z^2 + 3z + 1")
    print(f"Evaluation point: {z0}")
    print(f"Function value: {entire_function(z0)}")
    print(f"Exact derivative: {entire_derivative(z0)}")
    print("Classification: Entire function")

    # Case 2: Reciprocal function
    print("\nCase 2: f(z) = 1/z")
    print(f"Evaluation point: {z0}")
    print(f"Function value: {reciprocal_function(z0)}")
    print(f"Exact derivative: {reciprocal_derivative(z0)}")
    print("Analytic region: Complex plane excluding zero")
    print("Singularity: z = 0")
    print("Classification: Analytic but not entire")

    # Case 3: Differentiability without analyticity
    print("\nCase 3: f(z) = |z|^2")

    for point in [0j, 1 + 1j]:

        print(f"\nEvaluation point: {point}")

        for angle in [0, 45, 90, 180]:

            result = difference_quotient(
                modulus_squared,
                point,
                h,
                np.deg2rad(angle)
            )

            print(
                f"Angle: {angle:3} degrees | "
                f"Difference quotient: {result:.6f}"
            )

    print("\nClassification: Nowhere analytic")
    print("Complex differentiable only at z = 0")


# --------------------------------------------------
# 4. Complex Plane Configuration
# --------------------------------------------------

def configure_complex_plane(ax, limit=3):

    ax.axhline(
        0, color="gray", linewidth=0.9
    )

    ax.axvline(
        0, color="gray", linewidth=0.9
    )

    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)

    ax.set_xlabel(r"Real Axis $\mathrm{Re}(z)$")
    ax.set_ylabel(r"Imaginary Axis $\mathrm{Im}(z)$")

    ax.set_aspect("equal")
    ax.grid(alpha=0.15)

    ax.set_axisbelow(True)


# --------------------------------------------------
# 5. Open Neighborhood Visualization
# --------------------------------------------------

def plot_open_neighborhood():
    """Illustrate an open neighborhood in the complex plane."""

    fig, ax = plt.subplots(figsize=(6, 4.5))

    configure_complex_plane(ax, limit=2.5)

    z0 = 1 + 1j
    r = 1.0

    # Open circular neighborhood
    neighborhood = Circle(
        (z0.real, z0.imag),
        r,
        facecolor=BLUE,
        edgecolor=BLUE,
        alpha=0.10
    )

    ax.add_patch(neighborhood)

    # Excluded boundary
    boundary = Circle(
        (z0.real, z0.imag),
        r,
        fill=False,
        edgecolor=BLUE,
        linestyle="--",
        linewidth=1.8
    )

    ax.add_patch(boundary)

    # Center point
    ax.scatter(
        z0.real,
        z0.imag,
        color=BLUE,
        s=45,
        zorder=5
    )

    ax.annotate(
        r"$z_0$",
        (z0.real, z0.imag),
        xytext=(6, -16),
        textcoords="offset points"
    )

    # Radius
    theta = np.deg2rad(45)

    endpoint = z0 + r * np.exp(1j * theta)

    ax.plot(
        [z0.real, endpoint.real],
        [z0.imag, endpoint.imag],
        color=BLUE,
        linewidth=1.5
    )

    midpoint = (z0 + endpoint) / 2

    ax.annotate(
        r"$r$",
        (midpoint.real, midpoint.imag),
        xytext=(7, 0),
        textcoords="offset points",
        color=BLUE
    )

    # Interior point
    z = z0 - 0.45 + 0.30j

    ax.scatter(
        z.real,
        z.imag,
        color=ORANGE,
        s=30,
        zorder=5
    )

    ax.annotate(
        r"$z$",
        (z.real, z.imag),
        xytext=(-12, 8),
        textcoords="offset points"
    )

    ax.text(
        1, 0.4,
        r"$|z-z_0|<r$",
        color=BLUE,
        ha="center"
    )

    ax.annotate(
        "Excluded boundary",
        xy=(0.2, 1.6),
        xytext=(-2.2, 2.1),
        arrowprops=dict(
            arrowstyle="->",
            color="gray"
        ),
        fontsize=9
    )

    ax.set_title("Open Neighborhood of a Complex Point")

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "complex_neighborhood.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 6. Entire and Non-Entire Functions
# --------------------------------------------------

def plot_analytic_regions():
    """Compare analyticity in two complex domains."""

    fig, axes = plt.subplots(
        1, 2,
        figsize=(9, 4.2)
    )

    # Entire function
    ax = axes[0]

    configure_complex_plane(ax)

    ax.set_facecolor("#EAF1F8")

    ax.set_title(
        r"(a) $f(z)=z^2+3z+1$"
    )

    ax.text(
        0, -2.4,
        "Analytic everywhere",
        color=BLUE,
        ha="center",
        fontsize=11
    )

    # Non-entire function
    ax = axes[1]

    configure_complex_plane(ax)

    ax.set_facecolor("#EAF1F8")

    ax.set_title(
        r"(b) $f(z)=1/z$"
    )

    # Mark the excluded singular point
    ax.scatter(
        0, 0,
        s=85,
        facecolors="white",
        edgecolors=RED,
        linewidths=2,
        zorder=5
    )

    ax.annotate(
        "Singularity at z = 0",
        xy=(0, 0),
        xytext=(0.55, 1.65),
        arrowprops=dict(
            arrowstyle="->",
            color=RED
        ),
        color=RED,
        fontsize=9
    )

    ax.text(
        0, -2.4,
        "Analytic except at zero",
        color=BLUE,
        ha="center",
        fontsize=11
    )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "entire_function_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 7. Differentiability vs. Analyticity
# --------------------------------------------------

def plot_differentiability():
    """Illustrate differentiability at an isolated point."""

    fig, ax = plt.subplots(figsize=(5, 4.5))

    configure_complex_plane(ax)

    ax.set_facecolor("#F7F7F7")

    ax.scatter(
        0, 0,
        color=BLUE,
        s=65,
        zorder=5
    )

    ax.annotate(
        "Differentiable only at z = 0",
        xy=(0, 0),
        xytext=(-2.7, 1.8),
        arrowprops=dict(
            arrowstyle="->",
            color=BLUE
        ),
        color=BLUE,
        fontsize=9
    )

    ax.text(
        0, -2,
        "No open region of analyticity",
        color=RED,
        ha="center",
        fontsize=10
    )

    ax.set_title(r"$f(z)=|z|^2$")

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "differentiability_vs_analyticity.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 8. Main Program
# --------------------------------------------------

def main():

    verify_analytic_functions()

    plot_open_neighborhood()
    plot_analytic_regions()
    plot_differentiability()

    print("\n" + "=" * 65)
    print("Analysis completed successfully.")
    print(f"Figures saved in: {OUTPUT_DIR}")
    print("=" * 65)


if __name__ == "__main__":
    main()
