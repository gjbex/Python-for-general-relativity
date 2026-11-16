#!/usr/bin/env python3
"""Compatibility entry point for the training-site renderer."""

from __future__ import annotations

import sys

from render_training_site import main


if __name__ == "__main__":
    print(
        "warning: render_training_page.py is deprecated; use "
        "render_training_site.py",
        file=sys.stderr,
    )
    raise SystemExit(main())
