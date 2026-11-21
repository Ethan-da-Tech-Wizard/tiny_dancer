# ==============================================================================
# Program: __init__.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 19, 2026
# Purpose: Package initialization marker establishing the namespace and exports for
#          the tests module. Automated regression and functional assertion test suite
#          verifying system stability, edge-case resilience, and contract invariants.
#          Exercises mathematical boundary conditions, state graph branch coverage,
#          and mock failure modes within isolated execution fixtures. Enforces
#          deterministic test assertions and hermetic runtime lifecycle management.
# ==============================================================================

# SPDX-License-Identifier: Apache-2.0
"""Tiny Dancer behavioral regressions."""

from pathlib import Path

# Ensure scratch execution run directory exists for isolated test fixtures
ROOT = Path(__file__).resolve().parent.parent
(ROOT / "run").mkdir(parents=True, exist_ok=True)

