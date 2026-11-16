#!/usr/bin/env python3
"""Verify imports and one numerical invariant for the training environment."""

from __future__ import annotations

import platform

import h5py
import matplotlib
import nbclient
import nbformat
import numpy as np
import scipy
import sympy


def main() -> None:
    packages = {
        "Python": platform.python_version(),
        "NumPy": np.__version__,
        "SciPy": scipy.__version__,
        "Matplotlib": matplotlib.__version__,
        "SymPy": sympy.__version__,
        "h5py": h5py.__version__,
        "nbformat": nbformat.__version__,
        "nbclient": nbclient.__version__,
    }
    for name, version in packages.items():
        print(f"{name}: {version}")

    beta = 0.6
    gamma = 1.0 / np.sqrt((1.0 - beta) * (1.0 + beta))
    if not np.isclose(gamma, 1.25, rtol=0.0, atol=1.0e-14):
        raise RuntimeError("the Lorentz-factor verification failed")

    print("setup verification passed")


if __name__ == "__main__":
    main()
