# convert non-negative integer to a hext string


hex_m = {10: "a", 11: "b", 12: "c", 13: "d", 14: "e", 15: "f"}
hexstr = "0123456789abcdef"


def to_hex_ltr(n: int) -> str:
    positions = len(str(n))  # or n floor divisions by 10 until zero
    hex_n = ""

    if n < 16:
        if n < 10:
            return str(n)
        return hex_m[n]

    for i in range(positions):
        pwr = pow(16, positions - i - 1)
        z = n // pwr
        n = n % pwr
        if z == 0:
            if hex_n != "":
                hex_n += "0"
            continue
        if z > 9:
            hex_n += str(hex_m[z])
        else:
            hex_n += str(z)
    return hex_n


def to_hex_rtl(n: int) -> str:
    hex_d = ""
    while True:
        r = n % 16
        hex_d = hexstr[r] + hex_d
        n = n // 16
        if n == 0:
            break
    return hex_d


digits_map = "0123456789abcdefghijklmnopqrstuvwxyz"


def to_base(n, base):
    n_str = []
    while True:
        r = n % base
        n_str.append(digits_map[r])
        n = n // base
        if n == 0:
            break
    return "".join(reversed(n_str))


def to_hex(n: int) -> str:
    return to_hex_rtl(n)


# tests


def to_hex_basic_test():
    for i in range(20000):
        assert f"0x{to_hex(i)}" == hex(i), f"n={i}, got {to_hex(i)} expected {hex(i)}"
        assert f"0x{to_base(i, 16)}" == hex(
            i
        ), f"n={i}, got {to_base(i, 16)} expected {hex(i)}"
        assert f"0b{to_base(i, 2)}" == bin(
            i
        ), f"n={i}, got {to_base(i, 2)} expected {bin(i)}"


if __name__ == "__main__":
    to_hex_basic_test()
