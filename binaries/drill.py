#!/usr/bin/env python3
"""Number-systems drill: binary / octal / hex / two's complement / bit ops.

    python3 drill.py                    interactive menu
    python3 drill.py -m convert -n 20   20 conversion questions
    python3 drill.py -m mixed --bits 16 16-bit numbers

Answers accept prefixes (0x, 0b, 0o), underscores and spaces: 0b1010_0101, 0xA5, a5.
Type 'q' to quit early, '?' to skip and see the solution.
"""
import argparse
import random
import time

# ---------------------------------------------------------------- helpers

def bin_str(n, bits):
    """1011 0010 style, grouped by nibbles."""
    s = format(n, f"0{bits}b")
    return " ".join(s[i:i + 4] for i in range(0, len(s), 4))


def hex_str(n, bits):
    return "0x" + format(n, f"0{(bits + 3) // 4}X")


def parse_answer(text, base):
    s = text.strip().lower().replace("_", "").replace(" ", "")
    neg = s.startswith("-")
    if neg:
        s = s[1:]
    for p, b in (("0x", 16), ("0b", 2), ("0o", 8)):
        if s.startswith(p):
            s, base = s[2:], b
            break
    if s.startswith("#"):
        s, base = s[1:], 16
    v = int(s, base)
    return -v if neg else v


def place_values_expl(n, bits):
    terms = [str(1 << i) for i in range(bits - 1, -1, -1) if (n >> i) & 1]
    return f"{bin_str(n, bits)} = " + (" + ".join(terms) if terms else "0") + f" = {n}"


def division_expl(n, base):
    if n == 0:
        return "0"
    digits = "0123456789ABCDEF"
    lines, x = [], n
    while x:
        lines.append(f"  {x:>6} / {base} = {x // base:<6} remainder {x % base} ({digits[x % base]})")
        x //= base
    return "Repeated division, remainders read bottom-up:\n" + "\n".join(lines)


def nibble_expl(n, bits):
    s = format(n, f"0{bits}b")
    groups = [s[i:i + 4] for i in range(0, len(s), 4)]
    return "Group by 4 bits:  " + "  ".join(f"{g}={int(g, 2):X}" for g in groups)


def triple_expl(n):
    s = format(n, "b")
    s = s.zfill((len(s) + 2) // 3 * 3)
    groups = [s[i:i + 3] for i in range(0, len(s), 3)]
    return "Group by 3 bits (from the right):  " + "  ".join(f"{g}={int(g, 2)}" for g in groups)


def to_signed(n, bits):
    return n - (1 << bits) if n & (1 << (bits - 1)) else n


# ---------------------------------------------------------------- question generators
# each returns (question, answer_int, input_base, explanation)

def q_bin_to_dec(bits):
    n = random.randrange(1 << bits)
    return f"{bin_str(n, bits)}₂ → decimal", n, 10, place_values_expl(n, bits)


def q_dec_to_bin(bits):
    n = random.randrange(1 << bits)
    return f"{n} → binary", n, 2, division_expl(n, 2)


def q_bin_to_hex(bits):
    n = random.randrange(1 << bits)
    return f"{bin_str(n, bits)}₂ → hex", n, 16, nibble_expl(n, bits)


def q_hex_to_bin(bits):
    n = random.randrange(1 << bits)
    return f"{hex_str(n, bits)} → binary", n, 2, nibble_expl(n, bits)


def q_hex_to_dec(bits):
    n = random.randrange(1 << bits)
    h = format(n, "X")
    terms = [f"{int(d, 16)}·16^{len(h) - 1 - i}" for i, d in enumerate(h)]
    return f"{hex_str(n, bits)} → decimal", n, 10, " + ".join(terms) + f" = {n}"


def q_dec_to_hex(bits):
    n = random.randrange(1 << bits)
    return f"{n} → hex", n, 16, division_expl(n, 16)


def q_oct_bin(bits):
    n = random.randrange(1 << min(bits, 12))
    if random.random() < 0.5:
        return f"0o{n:o} → binary", n, 2, triple_expl(n)
    return f"{format(n, 'b')}₂ → octal", n, 8, triple_expl(n)


def q_power(_bits):
    k = random.choice(list(range(0, 17)) + [20, 24, 32])
    if random.random() < 0.6 or k > 16:
        if k > 16:
            return (f"2^{k} = ?  (exact)", 1 << k, 10,
                    f"2^{k} = 2^{k % 10}·(2^10)^{k // 10} = {1 << k:,}")
        return f"2^{k} = ?", 1 << k, 10, f"2^{k} = {1 << k}"
    values = random.randint(3, 5000)
    need = (values - 1).bit_length()
    return (f"Minimum bits to represent {values} different values?", need, 10,
            f"2^{need - 1} = {1 << (need - 1)} < {values} ≤ 2^{need} = {1 << need}, so {need} bits")


def q_signed_to_dec(bits):
    n = random.randrange(1 << (bits - 1), 1 << bits)  # MSB set: negative
    if random.random() < 0.25:
        n = random.randrange(1 << bits)
    v = to_signed(n, bits)
    msb = 1 << (bits - 1)
    expl = (f"MSB weight is -{msb}.  {bin_str(n, bits)} = -{msb} + {n & (msb - 1)} = {v}"
            if n & msb else f"MSB is 0, so it's positive: {n}")
    return f"{bits}-bit two's complement {hex_str(n, bits)} ({bin_str(n, bits)}) → signed decimal", v, 10, expl


def q_dec_to_signed(bits):
    v = random.randint(-(1 << (bits - 1)), -1)
    pattern = v & ((1 << bits) - 1)
    pos = -v
    inv = ~pos & ((1 << bits) - 1)
    expl = (f"|{v}| = {bin_str(pos, bits)}\n"
            f"invert  = {bin_str(inv, bits)}\n"
            f"add 1   = {bin_str(pattern, bits)} = {hex_str(pattern, bits)}")
    return f"{v} as {bits}-bit two's complement → hex", pattern, 16, expl


def q_overflow(bits):
    mask = (1 << bits) - 1
    a, b = random.randrange(1 << bits), random.randrange(1 << bits)
    sa, sb = to_signed(a, bits), to_signed(b, bits)
    r = (a + b) & mask
    real = sa + sb
    ovf = not (-(1 << (bits - 1)) <= real < (1 << (bits - 1)))
    expl = (f"{hex_str(a, bits)} = {sa}, {hex_str(b, bits)} = {sb}, true sum = {real}\n"
            f"{bits}-bit result = {hex_str(r, bits)} = {to_signed(r, bits)}  →  "
            + ("OVERFLOW (same-sign inputs, different-sign result)" if ovf else "no overflow"))
    return f"{bits}-bit signed: {hex_str(a, bits)} + {hex_str(b, bits)}. Overflow? (y/n)", int(ovf), "yn", expl


def q_bitop(bits):
    mask = (1 << bits) - 1
    x = random.randrange(1 << bits)
    m = random.randrange(1 << bits)
    k = random.randrange(1, min(bits, 8))
    op = random.choice(["&", "|", "^", "<<", ">>", "~", "set", "clear", "test"])
    if op in "&|^":
        r = {"&": x & m, "|": x | m, "^": x ^ m}[op]
        q = f"{hex_str(x, bits)} {op} {hex_str(m, bits)}  → hex"
        expl = f"  {bin_str(x, bits)}\n{op} {bin_str(m, bits)}\n= {bin_str(r, bits)} = {hex_str(r, bits)}"
    elif op == "<<":
        r = (x << k) & mask
        q = f"({hex_str(x, bits)} << {k}) & {hex_str(mask, bits)}  → hex"
        expl = f"{bin_str(x, bits)} shifted left {k} (bits falling off the top are lost) = {bin_str(r, bits)}"
    elif op == ">>":
        r = x >> k
        q = f"{hex_str(x, bits)} >> {k}  (logical)  → hex"
        expl = f"{bin_str(x, bits)} shifted right {k} = {bin_str(r, bits)}  (= {x} // {1 << k})"
    elif op == "~":
        r = ~x & mask
        q = f"~{hex_str(x, bits)}  ({bits}-bit)  → hex"
        expl = f"flip every bit: {bin_str(x, bits)} → {bin_str(r, bits)}.  Tip: each hex digit d becomes F-d"
    else:
        k = random.randrange(bits)
        if op == "set":
            r = x | (1 << k)
            q = f"x = {hex_str(x, bits)}.  x | (1 << {k})  → hex"
        elif op == "clear":
            r = x & ~(1 << k) & mask
            q = f"x = {hex_str(x, bits)}.  x & ~(1 << {k})  → hex"
        else:
            r = (x >> k) & 1
            q = f"x = {hex_str(x, bits)}.  (x >> {k}) & 1  → ?"
            expl = f"{bin_str(x, bits)}: bit {k} (counting from 0 on the right) is {r}"
            return q, r, 2, expl
        expl = f"1 << {k} = {bin_str(1 << k, bits)}\nx      = {bin_str(x, bits)}\nresult = {bin_str(r, bits)} = {hex_str(r, bits)}"
    return q, r, 16, expl


def q_chmod(_bits):
    n = random.randrange(0o1000)
    rwx = "".join(("r" if d & 4 else "-") + ("w" if d & 2 else "-") + ("x" if d & 1 else "-")
                  for d in ((n >> 6) & 7, (n >> 3) & 7, n & 7))
    expl = f"{rwx[0:3]} {rwx[3:6]} {rwx[6:9]} → r=4 w=2 x=1 per group → {n:03o}"
    if random.random() < 0.5:
        return f"Permissions {rwx} → octal (chmod number)", n, 8, expl
    return f"chmod {n:03o}: how many of the 9 permission bits are set?", bin(n).count("1"), 10, expl


def q_color(_bits):
    rgb = random.randrange(1 << 24)
    ch = random.randrange(3)
    name = ["red", "green", "blue"][ch]
    val = (rgb >> (16 - 8 * ch)) & 0xFF
    h = f"#{rgb:06X}"
    return (f"CSS color {h}: {name} channel in decimal (0-255)?", val, 10,
            f"{h} = RR GG BB = {h[1:3]} {h[3:5]} {h[5:7]};  {name} = 0x{val:02X} = {val}")


def q_arm_field(_bits):
    # Real ARM data-processing encodings (book §6.4)
    samples = [
        (0xE0821003, "ADD R1, R2, R3"), (0xE241002A, "SUB R0, R1, #42"),
        (0xE3A000FF, "MOV R0, #255"), (0xE0054006, "AND R4, R5, R6"),
        (0xE3832010, "ORR R2, R3, #16"), (0xE04A900B, "SUB R9, R10, R11"),
    ]
    instr, asm = random.choice(samples)
    field, lo, w = random.choice([("Rn (bits 19:16)", 16, 4), ("Rd (bits 15:12)", 12, 4),
                                  ("cmd (bits 24:21)", 21, 4), ("I (bit 25)", 25, 1),
                                  ("cond (bits 31:28)", 28, 4)])
    v = (instr >> lo) & ((1 << w) - 1)
    b = format(instr, "032b")
    pretty = " ".join(b[i:i + 4] for i in range(0, 32, 4))
    return (f"ARM instr 0x{instr:08X} ({asm}). Value of field {field} in decimal?", v, 10,
            f"{pretty}\n(0x{instr:08X} >> {lo}) & 0x{(1 << w) - 1:X} = {v}")


CATEGORIES = {
    "convert": [q_bin_to_dec, q_dec_to_bin, q_bin_to_hex, q_hex_to_bin,
                q_hex_to_dec, q_dec_to_hex, q_oct_bin, q_power],
    "signed": [q_signed_to_dec, q_dec_to_signed, q_overflow],
    "bits": [q_bitop],
    "practical": [q_chmod, q_color, q_arm_field],
}
CATEGORIES["mixed"] = [g for gs in CATEGORIES.values() for g in gs]


# ---------------------------------------------------------------- main loop

def run(mode, n, bits):
    gens = CATEGORIES[mode]
    score, streak, best, times = 0, 0, 0, []
    misses = {}
    print(f"\n=== {mode} drill: {n} questions, {bits}-bit.  'q' quits, '?' shows the answer ===\n")
    for i in range(1, n + 1):
        gen = random.choice(gens)
        q, ans, base, expl = gen(bits)
        print(f"[{i}/{n}] {q}")
        t0 = time.time()
        while True:
            raw = input("  > ").strip()
            if raw.lower() == "q":
                return summarize(score, i - 1, best, times, misses)
            if raw == "?":
                ok = False
                break
            try:
                if base == "yn":
                    if raw.lower() not in ("y", "n", "yes", "no"):
                        raise ValueError
                    ok = (raw.lower().startswith("y")) == bool(ans)
                else:
                    ok = parse_answer(raw, base) == ans
                break
            except ValueError:
                print("  (couldn't parse that, try again)")
        dt = time.time() - t0
        times.append(dt)
        if ok:
            score += 1
            streak += 1
            best = max(best, streak)
            print(f"  ✔ correct  ({dt:.1f}s)  streak {streak}\n")
        else:
            streak = 0
            misses[gen.__name__] = misses.get(gen.__name__, 0) + 1
            shown = {2: lambda v: "0b" + format(v, "b"), 8: lambda v: "0o" + format(v, "o"),
                     16: lambda v: "0x" + format(v, "X"), 10: str,
                     "yn": lambda v: "y" if v else "n"}[base](ans)
            print(f"  ✘ answer: {shown}")
            print("    " + expl.replace("\n", "\n    ") + "\n")
    summarize(score, n, best, times, misses)


def summarize(score, n, best, times, misses):
    if n == 0:
        print("bye")
        return
    avg = sum(times) / len(times) if times else 0
    print("=" * 50)
    print(f"Score {score}/{n} ({100 * score // n}%)   best streak {best}   avg {avg:.1f}s/question")
    if misses:
        weak = ", ".join(f"{k[2:]}×{v}" for k, v in sorted(misses.items(), key=lambda kv: -kv[1]))
        print(f"Practice more: {weak}")
    print("=" * 50)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-m", "--mode", choices=list(CATEGORIES))
    ap.add_argument("-n", type=int, default=15, help="number of questions (default 15)")
    ap.add_argument("--bits", type=int, default=8, choices=[4, 8, 12, 16], help="word size (default 8)")
    args = ap.parse_args()
    mode = args.mode
    if not mode:
        names = list(CATEGORIES)
        print("Modes:")
        for i, name in enumerate(names, 1):
            print(f"  {i}. {name}")
        choice = input("Pick a mode [1-5]: ").strip()
        mode = names[int(choice) - 1] if choice.isdigit() and 1 <= int(choice) <= len(names) else "mixed"
    try:
        run(mode, args.n, args.bits)
    except (KeyboardInterrupt, EOFError):
        print("\nbye")


if __name__ == "__main__":
    main()
