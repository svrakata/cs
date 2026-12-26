# Basics: types and sizes

- [x] `hello.c`: first program
- [ ] `ex01.c`: how big is a machine word? (book §1.4)

Run with `make run-ex01`.

## Exercise 1: how big is a machine word?

You need these headers:

```c
#include <stdio.h>
#include <limits.h>   // INT_MAX, INT_MIN, UINT_MAX ...
#include <stdint.h>   // int8_t, uint32_t, INT8_MAX, UINT8_MAX ...
```

### Task A: size table

Print the bytes and bits of `char`, `short`, `int`, `long`, `long long`, `float`,
`double` and `void*`:

```
type        bytes  bits
char            1     8
short           2    16
...
```

Hint: `sizeof` works directly on a type name, and bits = bytes * 8.

### Task B: ranges

Print the minimum and maximum of `int8_t`, `uint8_t`, `int16_t`, `int` and `unsigned int`,
using the constants from the headers.

### Task C: the same limits as bits

- Print `UINT_MAX`, `INT_MAX`, `INT_MIN` and `UINT8_MAX` with `%X`.
- Print `INT8_MAX` and `UINT8_MAX` with `%08b`.

### Task D: break it on purpose

Print `UINT_MAX` with `%d` instead of `%u`. Read the output and any warning.

### Questions

Answer in comments at the bottom of `ex01.c`:

1. Why is the unsigned 32-bit maximum 4294967295? Write it using a power of 2.
2. Why does `INT_MAX` in hex start with `7`, and `INT_MIN` with `8`?
3. Why is `INT_MIN` one bigger in magnitude than `INT_MAX`? (book §1.4.6)
4. Why does Task D print `-1`?
5. How much memory can a 32-bit address reach?
6. `long` is 8 bytes on Linux but 4 on Windows. What problem does `<stdint.h>` solve?
