def encode(s: str) -> str:
    if s == "":
        return ""

    res = []
    count = 0
    prev = s[0]
    for c in s:
        if c != prev:
            res.append(f"{count}{prev}")
            count = 1
            prev = c
        else:
            count += 1
    res.append(f"{count}{prev}")
    return "".join(res)


def decode(s: str) -> str:
    res = []
    last_digit = ""
    for c in s:
        if is_digit(c):
            last_digit = last_digit + c
        else:
            res.append(c * int(last_digit))
            last_digit = ""
    return "".join(res)

def is_digit(s: str) -> bool:
    return "0" <= s <= "9"


def test_encode_basic():
    print(encode("aaabccdddd"))
    assert encode("aaabccdddd") == "3a1b2c4d"
    print(encode("aaba"))
    assert encode("aaba") == "2a1b1a"
    assert encode("zzzzzzzzzzzzzzzzzzzzz") == "21z"


def test_encode_empty():
    assert encode("") == ""


def test_decode_basic():
    print(decode("3a1b2c4d"))
    assert decode("3a1b2c4d") == "aaabccdddd"


if __name__ == "__main__":
    test_encode_basic()
    test_encode_empty()
    test_decode_basic()
    print("All tests passed")
