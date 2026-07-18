"""Small statistics helpers — no scipy dependency."""
from __future__ import annotations

import math


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for a binomial proportion."""
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    margin = (z / denom) * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return (max(0.0, center - margin), min(1.0, center + margin))


def significant_above_half(successes: int, n: int) -> bool:
    """True if the 95% interval excludes 0.5 on the high side."""
    lo, _ = wilson_interval(successes, n)
    return lo > 0.5
