"""Detect whether the running interpreter is inside a virtual env.

Authorized imports: sys, os, site, plus print().
"""
import os
import site
import sys


def _in_virtual_env() -> bool:
    """Return True when sys.prefix differs from the base interpreter."""
    if hasattr(sys, "real_prefix"):
        return True
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix)


def _site_packages_path() -> str:
    """Return the first site-packages path reported by ``site``."""
    try:
        paths: list[str] = site.getsitepackages()
    except AttributeError:
        # Some restricted environments lack getsitepackages().
        paths = []
    for path in paths:
        if "site-packages" in path:
            return path
    if paths:
        return paths[0]
    return os.path.join(sys.prefix, "lib", "site-packages")


def construct() -> None:
    """Print a Matrix-flavoured report about the current Python env."""
    python_path: str = sys.executable
    if _in_virtual_env():
        env_path: str = sys.prefix
        env_name: str = os.path.basename(env_path.rstrip(os.sep))
        print("MATRIX STATUS: Welcome to the construct")
        print()
        print(f"Current Python: {python_path}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {env_path}")
        print()
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")
        print()
        print("Package installation path:")
        print(_site_packages_path())
    else:
        print("MATRIX STATUS: You're still plugged in")
        print()
        print(f"Current Python: {python_path}")
        print("Virtual Environment: None detected")
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print()
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate  # On Unix")
        print(r"matrix_env\Scripts\activate     # On Windows")
        print()
        print("Then run this program again.")


if __name__ == "__main__":
    try:
        construct()
    except OSError as exc:
        print(f"construct.py error: {exc}")
