"""Stress testing: compare a fast solution against a brute-force one on random inputs."""

import copy
import random
from collections.abc import Callable
from typing import Any


def stress(
    fast: Callable[..., Any],
    brute: Callable[..., Any],
    gen: Callable[[random.Random], tuple],
    trials: int = 1000,
    seed: int | None = None,
) -> None:
    """Run `fast` and `brute` on `trials` random inputs and fail on the first mismatch.

    `gen` takes an RNG and returns a tuple of positional arguments.
    Each function gets its own deep copy, so in-place mutation can't leak between them.
    Pass the printed seed back in to reproduce a failure.
    """
    if seed is None:
        seed = random.randrange(2**32)
    rng = random.Random(seed)

    for trial in range(trials):
        args = gen(rng)
        expected = brute(*copy.deepcopy(args))
        got = fast(*copy.deepcopy(args))
        if got != expected:
            raise AssertionError(
                f"mismatch on trial {trial} (seed={seed})\n"
                f"  input:    {args!r}\n"
                f"  expected: {expected!r}\n"
                f"  got:      {got!r}"
            )


def random_list(rng: random.Random, max_len: int = 8, lo: int = -5, hi: int = 5) -> list[int]:
    """Small list of small ints: short lengths and a narrow range hit edge cases often."""
    return [rng.randint(lo, hi) for _ in range(rng.randint(0, max_len))]
