bases = range(2, 37)

def from_base(s: str, base: int) -> int:
    if s == "":
        raise ValueError

    if base not in bases:
        raise ValueError

    digits_map = get_digits_map()
    value = 0
    for c in s:
        value = value * base + digits_map[c]
    return value


def get_digits_map() -> dict:
    alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"
    digits = {}
    for i, ch in enumerate(alphabet):
        digits[ch] = i
    return digits

# tests

def test_from_base_basic():
    assert from_base("0", 10) == 0
    assert from_base("1234", 10) == 1234
    assert from_base("4d2", 16) == 1234
    assert from_base("ff", 16) == 255
    assert from_base("101", 2) == 5
    assert from_base("z", 36) == 35


def test_from_base_roundtrip():
    # bin/oct/hex/str turn n into a string; from_base must turn it back into n
    for n in range(1000):
        for s, base in [(bin(n)[2:], 2), (oct(n)[2:], 8), (str(n), 10), (hex(n)[2:], 16)]:
            got = from_base(s, base)
            assert got == n, f"s={s!r} base={base}: expected {n}, got {got}"


def expect_value_error(s, base):
    try:
        from_base(s, base)
    except ValueError:
        return
    raise AssertionError(f"from_base({s!r}, {base}) should raise ValueError")


def test_from_base_invalid():
    expect_value_error("", 10)      # empty string
    expect_value_error("1", 1)      # base too small
    expect_value_error("1", 37)     # base too big
    expect_value_error("2", 2)      # digit too big for base
    expect_value_error("g", 16)     # digit too big for base
    expect_value_error("!", 10)     # not a digit at all


if __name__ == "__main__":
    test_from_base_basic()
    test_from_base_roundtrip()
    test_from_base_invalid()
    print("all tests passed")
