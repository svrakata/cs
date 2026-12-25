/* Reference solution. Try the exercises yourself before reading this! */
#include "bits.h"
#include <stdio.h>

/* ---------------- PART 1 ---------------- */

int digit_value(char c, int base) {
    int v;
    if (c >= '0' && c <= '9')      v = c - '0';
    else if (c >= 'a' && c <= 'f') v = c - 'a' + 10;
    else if (c >= 'A' && c <= 'F') v = c - 'A' + 10;
    else return -1;
    return v < base ? v : -1;
}

uint32_t parse_base(const char *s, int base, int *ok) {
    uint32_t value = 0;
    *ok = (*s != '\0');
    for (; *s; s++) {
        int d = digit_value(*s, base);
        if (d < 0) { *ok = 0; return 0; }
        value = value * (uint32_t)base + (uint32_t)d;   /* Horner: shift left one "digit", add */
    }
    return value;
}

void to_base(uint32_t n, int base, char *out) {
    const char *digits = "0123456789ABCDEF";
    char tmp[33];
    int len = 0;
    do {                                  /* do/while so that n == 0 still emits "0" */
        tmp[len++] = digits[n % (uint32_t)base];
        n /= (uint32_t)base;
    } while (n);
    for (int i = 0; i < len; i++)         /* remainders come out least-significant first */
        out[i] = tmp[len - 1 - i];
    out[len] = '\0';
}

void to_bin_grouped(uint32_t n, int width, char *out) {
    int pos = 0;
    for (int k = width - 1; k >= 0; k--) {
        out[pos++] = ((n >> k) & 1) ? '1' : '0';
        if (k % 4 == 0 && k != 0) out[pos++] = ' ';   /* space after bit 4, 8, 12, ... */
    }
    out[pos] = '\0';
}

/* ---------------- PART 2 ---------------- */

int get_bit(uint32_t x, int k)          { return (x >> k) & 1u; }
uint32_t set_bit(uint32_t x, int k)     { return x | (1u << k); }
uint32_t clear_bit(uint32_t x, int k)   { return x & ~(1u << k); }
uint32_t toggle_bit(uint32_t x, int k)  { return x ^ (1u << k); }

int popcount(uint32_t x) {
    int n = 0;
    while (x) {
        x &= x - 1;   /* clears the lowest set bit: loops once per 1 bit */
        n++;
    }
    return n;
}

int is_power_of_two(uint32_t x) {
    /* A power of two has exactly one 1 bit; x-1 flips it and sets all the bits below. */
    return x != 0 && (x & (x - 1)) == 0;
}

/* ---------------- PART 3 ---------------- */

int32_t sign_extend(uint32_t x, int width) {
    if (width >= 32) return (int32_t)x;
    uint32_t mask = (1u << width) - 1;
    x &= mask;
    if (x & (1u << (width - 1)))   /* sign bit set: fill the upper bits with 1s */
        x |= ~mask;
    return (int32_t)x;
}

uint32_t twos_negate(uint32_t x) {
    return ~x + 1u;
}

int add8_overflows(int8_t a, int8_t b) {
    uint8_t ua = (uint8_t)a, ub = (uint8_t)b;
    uint8_t r = (uint8_t)(ua + ub);
    /* overflow iff a and b have the same sign and r has a different sign:
     * (a ^ r) & (b ^ r) has bit 7 set exactly in that case */
    return ((ua ^ r) & (ub ^ r) & 0x80) != 0;
}

/* ---------------- PART 4 ---------------- */

uint32_t extract_bits(uint32_t x, int lsb, int width) {
    uint32_t mask = (width >= 32) ? 0xFFFFFFFFu : ((1u << width) - 1);
    return (x >> lsb) & mask;
}

uint32_t rotate_right(uint32_t x, int n) {
    n &= 31;
    if (n == 0) return x;
    return (x >> n) | (x << (32 - n));
}

uint32_t swap_endian(uint32_t x) {
    return ((x & 0x000000FFu) << 24) |
           ((x & 0x0000FF00u) << 8)  |
           ((x & 0x00FF0000u) >> 8)  |
           ((x & 0xFF000000u) >> 24);
}

/* ---------------- PART 5 ---------------- */

int decode_arm_dp(uint32_t instr, char *out) {
    if (extract_bits(instr, 26, 2) != 0) return 0;   /* op must be 00 */

    uint32_t I   = extract_bits(instr, 25, 1);
    uint32_t cmd = extract_bits(instr, 21, 4);
    uint32_t rn  = extract_bits(instr, 16, 4);
    uint32_t rd  = extract_bits(instr, 12, 4);

    const char *name;
    switch (cmd) {
        case 0x0: name = "AND"; break;
        case 0x1: name = "EOR"; break;
        case 0x2: name = "SUB"; break;
        case 0x4: name = "ADD"; break;
        case 0xA: name = "CMP"; break;
        case 0xC: name = "ORR"; break;
        case 0xD: name = "MOV"; break;
        default:  return 0;
    }

    char src2[24];
    if (I) {
        uint32_t rot  = extract_bits(instr, 8, 4);
        uint32_t imm8 = extract_bits(instr, 0, 8);
        snprintf(src2, sizeof src2, "#0x%X", rotate_right(imm8, 2 * (int)rot));
    } else {
        snprintf(src2, sizeof src2, "R%u", extract_bits(instr, 0, 4));
    }

    if (cmd == 0xD)        /* MOV Rd, Src2 */
        snprintf(out, 64, "%s R%u, %s", name, rd, src2);
    else if (cmd == 0xA)   /* CMP Rn, Src2 */
        snprintf(out, 64, "%s R%u, %s", name, rn, src2);
    else                   /* OP Rd, Rn, Src2 */
        snprintf(out, 64, "%s R%u, R%u, %s", name, rd, rn, src2);
    return 1;
}
