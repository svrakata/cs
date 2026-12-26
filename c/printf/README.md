# printf: formatting, variables, calculations

- [ ] Task 1: receipt (`p1.c`)
- [ ] Task 2: time splitter (`p2.c`)
- [ ] Task 3: temperature table (`p3.c`)
- [ ] Task 4: number card (`p4.c`)

Create each file yourself, then run it with `make run-p1`, `make run-p2`, ...

## Cheat sheet

Every placeholder has this shape: `%[flags][width][.precision][length]type`

| Placeholder | Prints |
|---|---|
| `%d` / `%u` | signed / unsigned decimal |
| `%X` / `%o` / `%b` | hex / octal / binary |
| `%.2f` | decimal number with 2 digits after the point |
| `%s` / `%c` | text / one character |
| `%zu` | result of `sizeof` |
| `%5d` / `%-10s` | width 5, right-aligned / width 10, left-aligned |
| `%02d` | width 2, padded with zeros |
| `%%` | a literal `%` |

Full reference: `man 3 printf`

Syntax reminders:

- every statement ends with `;`
- text uses `"double quotes"`, a single character uses `'single quotes'`
- declare a variable before you use it

## Task 1: receipt (`p1.c`)

**Practice:** variables, `int` and `double`, `%s`, `%d`, `%.2f`, column widths

Create variables for the quantity and price of 3 products, calculate the totals, and print:

```
Item         Qty    Price     Total
Coffee         2     3.50      7.00
Bread          1     2.20      2.20
Apples         6     0.45      2.70
-----------------------------------
Subtotal                      11.90
VAT 20%                        2.38
TOTAL                         14.28
```

Hint: text goes in a variable like this: `const char *name = "Coffee";`

## Task 2: time splitter (`p2.c`)

**Practice:** integer division `/`, remainder `%`, zero padding

Start with `int total = 98765;` seconds and print:

```
98765 seconds = 1 day(s), 03:26:05
```

Hint: `total / 60` gives the whole minutes, `total % 60` the seconds left over.
It is the same divide-and-take-the-remainder method used to convert between bases.

## Task 3: temperature table (`p3.c`)

**Practice:** your first `for` loop, `double` math

Print Celsius to Fahrenheit from -10 to 40 in steps of 10, using F = C * 9/5 + 32:

```
    C       F
  -10    14.0
    0    32.0
   10    50.0
   20    68.0
   30    86.0
   40   104.0
```

Loop syntax:

```c
for (int c = -10; c <= 40; c += 10) {
    // runs once for each value of c
}
```

Trap: first write the formula as `9 / 5 * c + 32` and look at the wrong results.
Work out why, then fix it.

## Task 4: number card (`p4.c`)

**Practice:** one value in many formats

Start with `unsigned int n = 202;` and print:

```
Decimal : 202
Hex     : 0xCA
Octal   : 0312
Binary  : 0b11001010
Double  : 404
Half    : 101
Last bit: 0
```

- Change `n` to 203, 255 and 256. Predict the binary line before you run it.
- For the last bit, use `n % 2` first, then try `n & 1`.

Hint: `%#X` prints `0XCA` with a capital X, so write the prefix yourself: `0x%X`.
