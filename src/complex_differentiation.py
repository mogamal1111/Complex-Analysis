
"""
Complex Analysis in Engineering Applications
Section 2.1: Complex Differentiation
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Project directories
ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "figures" / "differentiation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Visualization settings
plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 11,
    "axes.titlesize": 12,
    "figure.facecolor": "white",
    "savefig.dpi": 300
})

BLUE = "#24578A"
ORANGE = "#B65D32"


def analytic_function(z):
    """Complex differentiable function."""
    return z**2


def conjugate_function(z):
    """Non-complex-differentiable function."""
    return np.conj(z)


def numerical_derivative(function, z0, h, theta):
    """Calculate the directional difference quotient."""
    dz = h * np.exp(1j * theta)
    return (function(z0 + dz) - function(z0)) / dz


def verify_differentiation():
    """Compare difference quotients at different angles."""

    z0 = 1 + 1j
    h = 1e-6
    angles = [0, 45, 90, 135, 180, 270]

    print("=" * 65)
    print("COMPLEX DIFFERENTIATION ANALYSIS")
    print("=" * 65)
    print(f"Evaluation point: {z0}")
    print(f"Step size: {h}")

    print("\nCase 1: f(z) = z^2")
    print(f"Exact derivative: {2 * z0}")

    for angle in angles:
        result = numerical_derivative(
            analytic_function,
            z0,
            h,
            np.deg2rad(angle)
        )

        error = abs(result - 2 * z0)

        print(
            f"Angle: {angle:3} degrees | "
            f"Derivative: {result:.6f} | "
            f"Error: {error:.2e}"
        )

    print("\nCase 2: f(z) = conjugate(z)")

    for angle in angles:
        result = numerical_derivative(
            conjugate_function,
            z0,
            h,
            np.deg2rad(angle)
        )

        print(
            f"Angle: {angle:3} degrees | "
            f"Difference quotient: {result:.6f}"
        )


def plot_approach_directions():
    """Compare real and complex approach directions."""

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))

    # Real differentiation
    ax = axes[0]

    ax.axhline(0, color="gray", linewidth=1)
    ax.scatter(0, 0, color=BLUE, zorder=3)

    for direction in [-1, 1]:
        ax.annotate(
            "",
            xy=(0.08 * direction, 0),
            xytext=(direction, 0),
            arrowprops=dict(
                arrowstyle="->",
                color=BLUE,
                lw=2
            )
        )

    ax.text(0, -0.15, r"$x_0$", ha="center")
    ax.set_title("(a) Real Differentiation")
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.2, 1.2)
    ax.axis("off")

    # Complex differentiation
    ax = axes[1]

    ax.axhline(0, color="gray", linewidth=0.8)
    ax.axvline(0, color="gray", linewidth=0.8)

    center = 0.35 + 0.35j

    angles = np.linspace(
        0, 2 * np.pi, 8, endpoint=False
    )

    for theta in angles:

        direction = np.exp(1j * theta)
        start = center + 0.85 * direction
        end = center + 0.09 * direction

        ax.annotate(
            "",
            xy=(end.real, end.imag),
            xytext=(start.real, start.imag),
            arrowprops=dict(
                arrowstyle="->",
                color=BLUE,
                lw=1.5
            )
        )

    ax.scatter(
        center.real,
        center.imag,
        color=BLUE,
        zorder=3
    )

    ax.annotate(
        r"$z_0$",
        (center.real, center.imag),
        xytext=(8, -15),
        textcoords="offset points"
    )

    ax.set_title("(b) Complex Differentiation")
    ax.set_xlabel("Real Axis")
    ax.set_ylabel("Imaginary Axis")
    ax.set_xlim(-0.75, 1.45)
    ax.set_ylim(-0.75, 1.45)
    ax.set_aspect("equal")

    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(False)

    plt.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "approach_directions.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def plot_directional_derivatives():
    """Visualize the influence of approach direction."""

    z0 = 1 + 1j
    h = 1e-6

    theta = np.linspace(0, 2 * np.pi, 361)

    datasets = [
        (
            numerical_derivative(
                analytic_function, z0, h, theta
            ),
            r"$f(z)=z^2$"
        ),
        (
            numerical_derivative(
                conjugate_function, z0, h, theta
            ),
            r"$f(z)=\overline{z}$"
        )
    ]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    for ax, (results, title) in zip(axes, datasets):

        ax.plot(
            np.rad2deg(theta),
            results.real,
            color=BLUE,
            label="Real Component"
        )

        ax.plot(
            np.rad2deg(theta),
            results.imag,
            color=ORANGE,
            linestyle="--",
            label="Imaginary Component"
        )

        ax.set_title(title)
        ax.set_xlabel("Approach Angle (Degrees)")
        ax.set_ylabel("Difference Quotient")

        ax.set_xticks([0, 90, 180, 270, 360])
        ax.set_ylim(-1.3, 2.5)
        ax.grid(alpha=0.2)
        ax.legend(fontsize=9)

    plt.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "directional_derivatives.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def main():
    verify_differentiation()
    plot_approach_directions()
    plot_directional_derivatives()

    print("\n" + "=" * 65)
    print("Analysis completed successfully.")
    print(f"Figures saved in: {OUTPUT_DIR}")
    print("=" * 65)


if __name__ == "__main__":
    main()

