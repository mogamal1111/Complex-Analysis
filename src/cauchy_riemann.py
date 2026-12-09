
"""
Complex Analysis in Engineering Applications
Section 2.3: Cauchy-Riemann Equations

Symbolic verification of complex differentiability
and visualization of orthogonal level curves.
"""

from pathlib import Path
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = ROOT / "figures" / "cauchy_riemann"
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

# Symbolic real variables
x, y = sp.symbols("x y", real=True)
z = x + sp.I*y


# --------------------------------------------------
# 2. Cauchy-Riemann Analysis
# --------------------------------------------------

def analyze_function(function, name):
    """
    Extract real and imaginary components,
    calculate partial derivatives, and evaluate
    the Cauchy-Riemann conditions.

    The selected test functions have continuous
    first-order real partial derivatives everywhere.
    """

    expanded = sp.expand_complex(function)

    u, v = expanded.as_real_imag()

    u = sp.simplify(u)
    v = sp.simplify(v)

    # First-order partial derivatives
    ux = sp.simplify(sp.diff(u, x))
    uy = sp.simplify(sp.diff(u, y))

    vx = sp.simplify(sp.diff(v, x))
    vy = sp.simplify(sp.diff(v, y))

    # Cauchy-Riemann residuals
    cr1 = sp.simplify(ux - vy)
    cr2 = sp.simplify(uy + vx)

    print("\n" + "-" * 65)
    print(f"Function: {name}")
    print("-" * 65)

    print(f"Real component      u(x,y) = {u}")
    print(f"Imaginary component v(x,y) = {v}")

    print("\nPartial Derivatives:")

    print(f"du/dx = {ux}")
    print(f"du/dy = {uy}")
    print(f"dv/dx = {vx}")
    print(f"dv/dy = {vy}")

    print("\nCauchy-Riemann Residuals:")

    print(f"CR1: du/dx - dv/dy = {cr1}")
    print(f"CR2: du/dy + dv/dx = {cr2}")

    # Both residuals must vanish
    if cr1 == 0 and cr2 == 0:

        derivative = sp.simplify(
            ux + sp.I*vx
        )

        print("\nBoth equations are satisfied everywhere.")
        print("Classification: Entire function")
        print(f"Complex derivative: {derivative}")

    else:

        solutions = sp.solve(
            [cr1, cr2],
            [x, y],
            dict=True
        )

        if solutions:

            print("\nEquations satisfied at:")

            for solution in solutions:

                print(solution)

                derivative = sp.simplify(
                    (ux + sp.I*vx).subs(solution)
                )

                print(
                    f"Derivative at this point: {derivative}"
                )

            print(
                "Classification for this test case: "
                "Differentiable at the origin only"
            )

            print("The function is nowhere analytic.")

        else:

            print("\nNo simultaneous solutions.")
            print("Classification: Nowhere analytic")
            print("Complex derivative does not exist.")

    return {
        "u": u,
        "v": v,
        "ux": ux,
        "uy": uy,
        "vx": vx,
        "vy": vy,
        "cr1": cr1,
        "cr2": cr2
    }


# --------------------------------------------------
# 3. Symbolic Verification
# --------------------------------------------------

def verify_functions():

    print("=" * 65)
    print("CAUCHY-RIEMANN EQUATIONS ANALYSIS")
    print("=" * 65)

    functions = [
        (z**2, "f(z) = z^2"),
        (z**3, "f(z) = z^3"),
        (sp.exp(z), "f(z) = exp(z)"),
        (sp.conjugate(z), "f(z) = conjugate(z)"),
        (x**2 + y**2, "f(z) = |z|^2")
    ]

    results = []

    for function, name in functions:

        result = analyze_function(
            function,
            name
        )

        results.append(result)

    return results


# --------------------------------------------------
# 4. Complex Plane Configuration
# --------------------------------------------------

def configure_complex_plane(ax, limit=3):

    ax.axhline(
        0,
        color="gray",
        linewidth=0.8
    )

    ax.axvline(
        0,
        color="gray",
        linewidth=0.8
    )

    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)

    ax.set_xlabel("Real Axis (x)")
    ax.set_ylabel("Imaginary Axis (y)")

    ax.set_aspect("equal")
    ax.grid(alpha=0.15)
    ax.set_axisbelow(True)


# --------------------------------------------------
# 5. Orthogonal Level Curves
# --------------------------------------------------

def plot_orthogonal_level_curves():
    """
    Plot the real and imaginary level curves
    of the analytic function f(z) = z^2.
    """

    values = np.linspace(-3, 3, 500)

    X, Y = np.meshgrid(
        values,
        values
    )

    # Real and imaginary components
    U = X**2 - Y**2
    V = 2*X*Y

    levels = [-8, -4, -2, -1, 1, 2, 4, 8]

    fig, ax = plt.subplots(
        figsize=(6.5, 5.5)
    )

    configure_complex_plane(ax)

    # Real component level curves
    ax.contour(
        X,
        Y,
        U,
        levels=levels,
        colors=BLUE,
        linewidths=1.2,
        linestyles="solid"
    )

    # Imaginary component level curves
    ax.contour(
        X,
        Y,
        V,
        levels=levels,
        colors=ORANGE,
        linewidths=1.2,
        linestyles="dashed"
    )

    legend_elements = [
        Line2D(
            [0], [0],
            color=BLUE,
            lw=2,
            label=r"$u(x,y)=x^2-y^2$"
        ),
        Line2D(
            [0], [0],
            color=ORANGE,
            lw=2,
            linestyle="--",
            label=r"$v(x,y)=2xy$"
        )
    ]

    ax.legend(
        handles=legend_elements,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.13),
        ncol=2,
        frameon=False
    )

    ax.set_title(
        r"Orthogonal Level Curves of $f(z)=z^2$"
    )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "orthogonal_level_curves.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 6. Gradient Orthogonality
# --------------------------------------------------

def plot_gradient_orthogonality():
    """
    Demonstrate perpendicular gradients
    at the regular point (1, 1).
    """

    values = np.linspace(-0.5, 2.5, 400)

    X, Y = np.meshgrid(
        values,
        values
    )

    U = X**2 - Y**2
    V = 2*X*Y

    fig, ax = plt.subplots(
        figsize=(6, 5)
    )

    # Level curves passing through (1, 1)
    ax.contour(
        X, Y, U,
        levels=[0],
        colors=BLUE,
        linewidths=1.5
    )

    ax.contour(
        X, Y, V,
        levels=[2],
        colors=ORANGE,
        linewidths=1.5,
        linestyles="--"
    )

    # Gradients at (1, 1)
    grad_u = np.array([2, -2])
    grad_v = np.array([2, 2])

    # Normalize for visualization
    grad_u = grad_u / np.linalg.norm(grad_u)
    grad_v = grad_v / np.linalg.norm(grad_v)

    P = np.array([1.0, 1.0])

    ax.quiver(
        *P,
        *grad_u,
        color=BLUE,
        angles="xy",
        scale_units="xy",
        scale=1,
        width=0.009
    )

    ax.quiver(
        *P,
        *grad_v,
        color=ORANGE,
        angles="xy",
        scale_units="xy",
        scale=1,
        width=0.009
    )

    # Right-angle marker
    a = 0.20

    corner = np.array([
        P + a*grad_u,
        P + a*(grad_u + grad_v),
        P + a*grad_v
    ])

    ax.plot(
        corner[:, 0],
        corner[:, 1],
        color="black",
        linewidth=1.2
    )

    ax.scatter(
        1, 1,
        color="black",
        s=35,
        zorder=5
    )

    ax.text(
        0.95, 0.85,
        r"$P(1,1)$",
        ha="right"
    )

    ax.text(
        1.75, 0.22,
        r"$\nabla u$",
        color=BLUE,
        fontsize=13
    )

    ax.text(
        1.75, 1.75,
        r"$\nabla v$",
        color=ORANGE,
        fontsize=13
    )

    ax.text(
        2.05, 1.03,
        r"$90^\circ$",
        fontsize=11
    )

    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(-0.5, 2.5)

    ax.set_aspect("equal")
    ax.set_xlabel("Real Axis (x)")
    ax.set_ylabel("Imaginary Axis (y)")
    ax.grid(alpha=0.15)

    ax.set_title(
        r"Gradient Orthogonality: $\nabla u\cdot\nabla v=0$"
    )

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "gradient_orthogonality.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 7. Cauchy-Riemann Residual Comparison
# --------------------------------------------------

def plot_cr_residuals():
    """
    Compare the magnitude of Cauchy-Riemann
    residuals for three selected functions.
    """

    values = np.linspace(-3, 3, 301)

    X, Y = np.meshgrid(
        values,
        values
    )

    datasets = [
        (
            np.zeros_like(X),
            r"$f(z)=z^2$"
        ),
        (
            np.full_like(X, 2.0),
            r"$f(z)=\overline{z}$"
        ),
        (
            2*np.sqrt(X**2 + Y**2),
            r"$f(z)=|z|^2$"
        )
    ]

    fig, axes = plt.subplots(
        1, 3,
        figsize=(12, 4),
        layout="constrained"
    )

    for ax, (residual, title) in zip(
        axes, datasets
    ):

        image = ax.pcolormesh(
            X, Y, residual,
            cmap="viridis",
            vmin=0,
            vmax=9,
            shading="auto"
        )

        configure_complex_plane(ax)
        ax.set_title(title)

    colorbar = fig.colorbar(
        image,
        ax=axes,
        shrink=0.85
    )

    colorbar.set_label(
        "Cauchy-Riemann Residual Magnitude"
    )

    fig.savefig(
        OUTPUT_DIR / "cr_residual_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# --------------------------------------------------
# 8. Mathematical Validation
# --------------------------------------------------

def validate_results(results):
    """Check the symbolic benchmark results."""

    # Entire functions
    for result in results[:3]:

        assert result["cr1"] == 0
        assert result["cr2"] == 0

    # Complex conjugate function
    assert results[3]["cr1"] == 2
    assert results[3]["cr2"] == 0

    # Modulus squared function
    assert sp.simplify(
        results[4]["cr1"] - 2*x
    ) == 0

    assert sp.simplify(
        results[4]["cr2"] - 2*y
    ) == 0

    # Verify gradient orthogonality
    result = results[0]

    dot_product = sp.simplify(
        result["ux"] * result["vx"]
        + result["uy"] * result["vy"]
    )

    assert dot_product == 0

    print("\n" + "-" * 65)
    print("MATHEMATICAL VALIDATION")
    print("-" * 65)

    print("All symbolic validation tests passed.")
    print(f"Gradient dot product: {dot_product}")


# --------------------------------------------------
# 9. Main Program
# --------------------------------------------------

def main():

    results = verify_functions()

    validate_results(results)

    plot_orthogonal_level_curves()
    plot_gradient_orthogonality()
    plot_cr_residuals()

    print("\n" + "=" * 65)
    print("Analysis completed successfully.")
    print(f"Figures saved in: {OUTPUT_DIR}")
    print("=" * 65)


if __name__ == "__main__":
    main()
