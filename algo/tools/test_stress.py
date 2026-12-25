import pytest

from tools.stress import random_list, stress


def brute_max(xs):
    return max(xs, default=None)


def good_max(xs):
    if not xs:
        return None
    best = xs[0]
    for x in xs[1:]:
        if x > best:
            best = x
    return best


def broken_max(xs):
    # Bug: starting from 0 is wrong for all-negative lists.
    if not xs:
        return None
    best = 0
    for x in xs:
        if x > best:
            best = x
    return best


def gen_list(rng):
    return (random_list(rng),)


def test_correct_solution_passes():
    stress(good_max, brute_max, gen_list)


def test_broken_solution_is_caught():
    with pytest.raises(AssertionError, match="input"):
        stress(broken_max, brute_max, gen_list, seed=0)


def test_mutation_does_not_leak():
    def sorts_in_place(xs):
        xs.sort()
        return xs[0] if xs else None

    def first(xs):
        return xs[0] if xs else None

    # If brute's sort leaked into fast's input, this would wrongly pass.
    with pytest.raises(AssertionError):
        stress(first, sorts_in_place, gen_list, seed=0)
