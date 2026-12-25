/* YOUR implementations. Read the spec for each function in bits.h.
 * Run `make test` after each function; the tests for that part should turn green.
 * Work on paper first: draw the bits, then write the code. */
#include "bits.h"
#include <stdio.h>

/* ---------------- PART 1 ---------------- */

int digit_value(char c, int base) {
    /* TODO */
    (void)c; (void)base;
    return -1;
}

uint32_t parse_base(const char *s, int base, int *ok) {
    /* TODO: Horner's method. Use digit_value(). */
    (void)s; (void)base;
    *ok = 0;
    return 0;
}

void to_base(uint32_t n, int base, char *out) {
    /* TODO: repeated division; collect remainders, then reverse */
    (void)n; (void)base;
    out[0] = '\0';
}

void to_bin_grouped(uint32_t n, int width, char *out) {
    /* TODO */
    (void)n; (void)width;
    out[0] = '\0';
}

/* ---------------- PART 2 ---------------- */

int get_bit(uint32_t x, int k)          { (void)x; (void)k; return 0; /* TODO */ }
uint32_t set_bit(uint32_t x, int k)     { (void)k; return x; /* TODO */ }
uint32_t clear_bit(uint32_t x, int k)   { (void)k; return x; /* TODO */ }
uint32_t toggle_bit(uint32_t x, int k)  { (void)k; return x; /* TODO */ }

int popcount(uint32_t x) {
    /* TODO */
    (void)x;
    return 0;
}

int is_power_of_two(uint32_t x) {
    /* TODO */
    (void)x;
    return 0;
}

/* ---------------- PART 3 ---------------- */

int32_t sign_extend(uint32_t x, int width) {
    /* TODO: hint: check bit (width-1). If set, fill everything above it with 1s. */
    (void)x; (void)width;
    return 0;
}

uint32_t twos_negate(uint32_t x) {
    /* TODO: invert, add one */
    return x;
}

int add8_overflows(int8_t a, int8_t b) {
    /* TODO: compute the 8-bit result, then compare sign bits */
    (void)a; (void)b;
    return 0;
}

/* ---------------- PART 4 ---------------- */

uint32_t extract_bits(uint32_t x, int lsb, int width) {
    /* TODO: careful with width == 32 (1u << 32 is undefined behaviour in C!) */
    (void)x; (void)lsb; (void)width;
    return 0;
}

uint32_t rotate_right(uint32_t x, int n) {
    /* TODO: careful with n == 0 (x << 32 is undefined behaviour) */
    (void)n;
    return x;
}

uint32_t swap_endian(uint32_t x) {
    /* TODO: pull out each byte with shifts and masks, put it back in mirrored position */
    return x;
}

/* ---------------- PART 5 ---------------- */

int decode_arm_dp(uint32_t instr, char *out) {
    /* TODO: use extract_bits() for each field and rotate_right() for immediates */
    (void)instr;
    out[0] = '\0';
    return 0;
}
