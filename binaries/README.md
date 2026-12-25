# Binary / Octal / Hex: a practice kit

Companion to **Harris & Harris, *Digital Design and Computer Architecture, ARM Edition***.

```
binaries/
├── README.md          ← this guide: concepts, tricks, plan
├── drill.py           ← terminal quiz (python3 drill.py)
└── c/
    ├── bits.h         ← function specs (read these)
    ├── bits.c         ← YOUR code: fill in the TODOs
    ├── test_bits.c    ← tests (don't edit)
    ├── Makefile       ← make test / make solution
    └── solutions/     ← reference answers (look only after trying)
```

---

## 1. The one idea behind every base

A number written in base *b* is a **sum of digits times powers of b**:

```
  1011₂  = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ = 8 + 0 + 2 + 1 = 11
   0x2F  = 2·16¹ + 15·16⁰           = 32 + 15       = 47
   0o755 = 7·8² + 5·8¹ + 5·8⁰       = 448 + 40 + 5  = 493
```

Base 10 works the same way: 347 = 3·100 + 4·10 + 7. Once that clicks, every conversion is one of two moves:

| Direction | Method |
|---|---|
| base *b* → decimal | multiply and add: `value = value*b + digit`, left to right (Horner's method) |
| decimal → base *b* | divide repeatedly by *b*; the **remainders read bottom-up** are the digits |

## 2. Shortcuts between 2, 8 and 16

16 = 2⁴ and 8 = 2³, so you never go through decimal:

- **1 hex digit = 4 bits** (a *nibble*). Group bits in 4s **from the right**.
- **1 octal digit = 3 bits.** Group bits in 3s from the right.

```
 1101 0110 1111  →  D 6 F        → 0xD6F
 110 101 101 111 →  6 5 5 7      → 0o6557
```

**Memorize this table.** It's 80% of the skill:

```
0 0000   4 0100   8 1000   C 1100
1 0001   5 0101   9 1001   D 1101
2 0010   6 0110   A 1010   E 1110
3 0011   7 0111   B 1011   F 1111
```

Patterns that help: `8 = 1000` (only the top bit), `F = 1111` (all bits), `A = 1010` and `5 = 0101` alternate, `C = 1100` and `3 = 0011` are halves.

### Powers of two to know by heart

```
2⁰=1  2¹=2  2²=4  2³=8  2⁴=16  2⁵=32  2⁶=64  2⁷=128
2⁸=256  2⁹=512  2¹⁰=1024  2¹¹=2048  2¹²=4096  2¹⁶=65536
2¹⁰ ≈ 10³ (Kilo)   2²⁰ ≈ 10⁶ (Mega)   2³⁰ ≈ 10⁹ (Giga)
2³² = 2² · 2³⁰ ≈ 4 billion   →  a 32-bit address covers 4 GiB
```

The book uses the "2¹⁰ ≈ 10³" trick a lot (section 1.4.3, *Powers of Two*). For example, 2²⁴ = 2⁴·2²⁰ ≈ 16 million.

**Useful facts:**
- *N* bits give **2ᴺ** distinct values: unsigned range `0 … 2ᴺ−1`.
- To store *k* different values you need **⌈log₂ k⌉** bits.
- `1111…1` (N ones) = 2ᴺ − 1. Example: `0xFF` = 255.

## 3. Signed numbers: two's complement (book §1.4.6)

In N-bit two's complement, the **top bit has weight −2ᴺ⁻¹** and every other bit is positive:

```
 8-bit 1111 1011 = −128 + 64+32+16+8+0+2+1 = −128 + 123 = −5
```

- **Negate:** invert all bits, then add 1. (`5 = 0000 0101` → `1111 1010` → `1111 1011 = −5`)
- **Range:** −2ᴺ⁻¹ … 2ᴺ⁻¹−1 (8-bit: −128 … 127). There's one more negative than positive.
- **Sign extension:** to widen, copy the sign bit leftward. `1011` (4-bit −5) → `1111 1011` (8-bit −5).
  ARM does this for branch offsets (imm24) and the `LDRSB`/`LDRSH` loads.
- **Overflow** happens when two operands with the **same sign** add up to a result with the **other sign**.
  `0x70 + 0x20 = 0x90`: 112 + 32 = 144, which doesn't fit, so in 8 bits it reads as −112.
  ARM records this in the **V flag**.
- The **same bit pattern** means different things depending on how you read it: `0xFB` is 251 unsigned or −5 signed. The hardware adder doesn't care; only your interpretation does.

## 4. Bit manipulation: what you'll use in practice

| Goal | C / ARM idiom | ARM instruction |
|---|---|---|
| test bit k | `(x >> k) & 1` | `TST` |
| set bit k | `x \|= (1u << k)` | `ORR` |
| clear bit k | `x &= ~(1u << k)` | `BIC` |
| toggle bit k | `x ^= (1u << k)` | `EOR` |
| take low n bits | `x & ((1u << n) - 1)` | `AND` |
| field [lsb, lsb+w) | `(x >> lsb) & ((1u << w) - 1)` | `UBFX` |
| multiply / divide by 2ᵏ | `x << k`, `x >> k` | `LSL`, `LSR`/`ASR` |
| is power of 2? | `x && !(x & (x - 1))` | |

`x & (x-1)` clears the lowest set bit. It's a classic trick; work out why on paper.

## 5. Where you'll actually see each base

- **Hex:** memory addresses (`0x20000000`), machine code (`0xE0821003`), colors (`#3FA9C2`), MAC addresses, UUIDs, hexdumps, register values in a debugger.
- **Binary:** hardware registers and flags (GPIO pins, status bits), bitmasks, permissions masks, network subnet masks (`255.255.255.0` = 24 ones).
- **Octal:** Unix permissions. `chmod 754` = `rwx r-x r--` = `111 101 100`. Each octal digit is exactly one `rwx` triple, which is why octal survived.

## 6. Try it in your shell right now

```bash
echo $((2#1011))            # binary → decimal       : 11
echo $((16#FF)) $((0xFF))   # hex → decimal          : 255 255
echo $((8#755))             # octal → decimal        : 493
printf '%x %o\n' 255 255    # decimal → hex, octal   : ff 377
stat -c '%a %A' ~/.bashrc   # file perms in octal AND rwx
echo -n "Hi!" | xxd         # see the bytes of text  : 48 69 21
echo -n "Hi!" | xxd -b      # ...in binary
python3 -c "print(bin(-5 & 0xFF), hex(0b11111011), int('ff', 16))"
```

And straight from the book: assemble ARM and look at the machine code:

```bash
echo 'add r1, r2, r3' | llvm-mc -triple=armv7 -show-encoding
#  encoding: [0x03,0x10,0x82,0xe0]   ← that's 0xE0821003 stored little-endian!
```

---

## 7. The tools in this folder

### `drill.py`: speed and accuracy quiz

```bash
python3 drill.py                  # menu
python3 drill.py -m convert -n 20 # 20 conversion questions
python3 drill.py -m signed        # two's complement, overflow
python3 drill.py -m bits          # masks, shifts, AND/OR/XOR
python3 drill.py -m practical     # chmod, colors, ARM fields
python3 drill.py -m mixed --bits 16
```

It accepts `0x`/`0b`/`0o` prefixes and `_` separators. When you miss one, it **shows the working**. Aim for accuracy first, then speed: 8-bit hex↔binary should get to under 3 seconds.

### `c/`: write the conversions yourself

```bash
cd c
make test        # build YOUR bits.c and run tests (they fail at first, which is expected)
make solution    # run tests against the reference solution
```

Work through `bits.c` top to bottom. The functions get progressively harder, and the last one is a **decoder for real ARM data-processing instructions** (book §6.4, Machine Language): you take `0xE0821003` and print `ADD R1, R2, R3`.

---

## 8. A 4-week plan (about 30–45 min/day)

| Week | Book | Practice |
|---|---|---|
| **1** | §1.4 Number Systems (1.4.1–1.4.5) | Memorize the nibble table + powers of two. `drill.py -m convert` daily. Do the conversions **on paper** first. `bits.c` parts 1–2. |
| **2** | §1.4.6 Signed Numbers, §5.2.1 Addition | `drill.py -m signed`. Add 8-bit numbers by hand with carries and spot overflow. `bits.c` part 3. |
| **3** | §5.2.5–5.2.7 Shifters, Multiplication, §6.3 (logical/shift instructions) | `drill.py -m bits`. `bits.c` part 4. Write a tiny `hexdump` clone in C (see challenges). |
| **4** | §6.4 Machine Language, §5.3 Fixed/Floating-point | `bits.c` part 5 (ARM decoder). Assemble your own instructions with `llvm-mc` and decode them by hand. |

Also do the **end-of-chapter exercises in Chapter 1** on number systems: they're excellent, and the odd-numbered solutions are on the book's companion site.

### Extra challenges (once `bits.c` passes)

1. **`hexdump.c`**: read a file and print `offset | 16 hex bytes | ASCII`, like `xxd`. Compare your output with `xxd`.
2. **`perm.c`**: convert `rwxr-x---` ↔ `750` in both directions.
3. **Float inspector**: use a `union { float f; uint32_t u; }` to print sign, exponent and mantissa of a float (book §5.3.2). Explain why `0.1f` isn't exact.
4. **Extend the ARM decoder**: support register shifts (`ADD R0, R1, R2, LSL #2`), the S bit (`ADDS`), and condition codes (`ADDEQ`).

---

## 9. Will OpenStax *Algebra & Trigonometry* / *Calculus 1* help?

**Algebra & Trig: yes, a few chapters directly support this:**
- **Exponents and logarithms** (exponential & logarithmic functions chapter): `log₂` is everywhere: how many bits for *k* values, why binary search is O(log n), why 2¹⁰ ≈ 10³.
- **Polynomials**: a number in base *b* *is* a polynomial evaluated at *x = b*. Horner's method (used in `parse_base`) is how you evaluate polynomials efficiently.
- **Sequences and series** (geometric series): 1 + 2 + 4 + … + 2ᴺ⁻¹ = 2ᴺ − 1. That's *why* `0xFF` = 255 and why the two's complement range looks the way it does.

**Calculus 1: not needed for number systems or this book.** Keep it for later: algorithm analysis (growth rates, limits), numerical methods, graphics and machine learning. If time is limited, prioritize discrete math over calculus for CS: logic, sets, proofs, combinatorics and modular arithmetic connect directly to Chapter 1–2 of Harris & Harris (Boolean algebra).
