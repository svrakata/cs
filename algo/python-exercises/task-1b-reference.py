# reference solution for task-1b: non-negative integer -> hex string

HEX_DIGITS = "0123456789abcdef"


def to_hex_ltr(n: int) -> str:
    """Left to right: biggest weight first, like converting by hand."""
    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}")
    if n == 0:
        return "0"

    num_digits = (n.bit_length() + 3) // 4   # 4 bits per hex digit, rounded up
    weight = 16 ** (num_digits - 1)
    digits = []
    while weight > 0:
        digit, n = divmod(n, weight)
        digits.append(HEX_DIGITS[digit])
        weight //= 16
    return "".join(digits)

def to_hex(n: int) -> str:
    return to_hex_ltr(n)

# tests

def test_to_hex_basic():
    assert to_hex(0) == "0"
    assert to_hex(9) == "9"
    assert to_hex(10) == "a"
    assert to_hex(255) == "ff"
    assert to_hex(256) == "100"


def test_to_hex_roundtrip():
    for n in range(10_000):
        s = to_hex(n)
        assert s == hex(n)[2:], f"n={n}, got {s!r}"
        assert int(s, 16) == n, f"n={n}, got {s!r}"


def test_to_hex_negative():
    try:
        to_hex(-1)
    except ValueError:
        return
    raise AssertionError("expected ValueError for -1")


if __name__ == "__main__":
    test_to_hex_basic()
    test_to_hex_roundtrip()
    test_to_hex_negative()
    print("all tests passed")
