"""Matrix data analysis demo.

Authorized imports: pandas, requests, matplotlib, numpy, sys, importlib.
The exercise tolerates flake8/mypy import errors, but we still try to
avoid them by gating imports behind ``importlib.util.find_spec``.
"""
import importlib
import importlib.util
import sys
from typing import Any

# Required dependencies and a short human description for each.
_REQUIRED: list[tuple[str, str]] = [
    ("pandas", "Data manipulation ready"),
    ("numpy", "Numerical computation ready"),
    ("matplotlib", "Visualization ready"),
]


def _check_dependencies() -> dict[str, Any]:
    """Inspect each required package; report version when present.

    Returns a mapping ``package -> module`` for successfully imported
    packages. Missing packages produce installation instructions on
    stdout and an empty entry in the mapping.
    """
    modules: dict[str, Any] = {}
    missing: list[str] = []
    print("Checking dependencies:")
    for name, label in _REQUIRED:
        if importlib.util.find_spec(name) is None:
            print(f"[MISSING] {name} - {label} (NOT installed)")
            missing.append(name)
            continue
        try:
            module = importlib.import_module(name)
        except ImportError as exc:
            print(f"[MISSING] {name} - import failed: {exc}")
            missing.append(name)
            continue
        version = getattr(module, "__version__", "unknown")
        print(f"[OK] {name} ({version}) - {label}")
        modules[name] = module
    if missing:
        print()
        print("Missing dependencies detected. Install with pip:")
        print("    pip install -r requirements.txt")
        print("Or with Poetry:")
        print("    poetry install")
    return modules


def _analyze_matrix_data(modules: dict[str, Any]) -> None:
    """Generate Matrix-like data with numpy, summarise via pandas and
    write a PNG plot using matplotlib.
    """
    np = modules["numpy"]
    pd = modules["pandas"]
    mpl = modules["matplotlib"]
    mpl.use("Agg")  # headless backend - no display required
    plt = importlib.import_module("matplotlib.pyplot")

    print()
    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")

    rng = np.random.default_rng(seed=42)
    n_points: int = 1000
    timestamps = np.arange(n_points)
    signal = np.sin(timestamps / 30.0) * 10.0 + rng.normal(0, 1.5, n_points)
    frame = pd.DataFrame({"time": timestamps, "signal": signal})
    rolling = frame["signal"].rolling(window=20).mean()

    print("Generating visualization...")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(frame["time"], frame["signal"], color="#33cc66",
            alpha=0.35, label="raw signal")
    ax.plot(frame["time"], rolling, color="#003311",
            label="rolling mean (window=20)")
    ax.set_title("Matrix Data Analysis (1000 points)")
    ax.set_xlabel("time step")
    ax.set_ylabel("signal")
    ax.legend(loc="upper right")
    fig.tight_layout()
    output_path: str = "matrix_analysis.png"
    fig.savefig(output_path)
    plt.close(fig)

    print()
    print("Analysis complete!")
    print(f"Results saved to: {output_path}")


def loading() -> None:
    """Entry point used by ``python loading.py``."""
    print("LOADING STATUS: Loading programs...")
    modules = _check_dependencies()
    needed = {name for name, _ in _REQUIRED}
    if not needed.issubset(modules.keys()):
        print()
        print("Cannot proceed without all dependencies. Aborting.")
        sys.exit(1)
    _analyze_matrix_data(modules)


if __name__ == "__main__":
    try:
        loading()
    except Exception as exc:  # noqa: BLE001 - last line of defence
        print(f"loading.py fatal error: {exc}")
        sys.exit(1)
