#ifndef BITS_H
#define BITS_H

#include <stdint.h>

/* ===================================================================
 * PART 1: Base conversion by hand (book §1.4.1–1.4.4)
 * Don't use strtol / printf("%x") inside these; that's the point.
 * =================================================================== */

/* Value of one digit character in bases up to 16: '0'..'9', 'a'..'f', 'A'..'F'.
 * Return -1 if c is not a valid digit for `base`.
 *   digit_value('7', 8) == 7     digit_value('b', 16) == 11
 *   digit_value('8', 8) == -1    digit_value('g', 16) == -1           */
int digit_value(char c, int base);

/* Parse string s (no prefix, no sign) in `base` (2..16) using Horner's method:
 *   value = value * base + digit
 * Return the value, or set *ok = 0 on an invalid digit or empty string (otherwise *ok = 1).
 *   parse_base("1011", 2, &ok) == 11     parse_base("ff", 16, &ok) == 255   */
uint32_t parse_base(const char *s, int base, int *ok);

/* Write n in `base` (2..16) into out as UPPERCASE digits, no prefix, NUL-terminated.
 * Use repeated division; remember the remainders come out in reverse.
 *   to_base(255, 16, out) -> "FF"   to_base(0, 2, out) -> "0"
 * out has room for at least 33 chars.                                    */
void to_base(uint32_t n, int base, char *out);

/* Like to_base(n, 2, ...) but always exactly `width` bits, zero-padded,
 * with a space between each group of 4 bits (counting from the right).
 *   to_bin_grouped(0xB2, 8, out)  -> "1011 0010"
 *   to_bin_grouped(5, 6, out)     -> "00 0101"                           */
void to_bin_grouped(uint32_t n, int width, char *out);

/* ===================================================================
 * PART 2: Single-bit operations (use shifts and masks, no loops needed)
 * =================================================================== */

int      get_bit(uint32_t x, int k);        /* 0 or 1                   */
uint32_t set_bit(uint32_t x, int k);
uint32_t clear_bit(uint32_t x, int k);
uint32_t toggle_bit(uint32_t x, int k);

/* Number of 1 bits. popcount(0xFF) == 8, popcount(0) == 0               */
int popcount(uint32_t x);

/* 1 if x is a power of two (1, 2, 4, 8, ...), else 0. 0 is NOT a power of two.
 * Bonus: do it without a loop (hint: x & (x - 1)).                       */
int is_power_of_two(uint32_t x);

/* ===================================================================
 * PART 3: Two's complement (book §1.4.6, §5.2)
 * =================================================================== */

/* Interpret the low `width` bits of x as a two's complement number.
 *   sign_extend(0xF, 4) == -1     sign_extend(0x7, 4) == 7
 *   sign_extend(0xFB, 8) == -5    sign_extend(0xFFFFFE, 24) == -2
 * This is exactly what ARM does with the 24-bit branch offset.           */
int32_t sign_extend(uint32_t x, int width);

/* Negate the way the hardware does: invert all bits, add 1.
 * Don't use the unary minus operator.                                    */
uint32_t twos_negate(uint32_t x);

/* 1 if a + b overflows a signed 8-bit result (true sum outside -128..127).
 * Do it by looking at sign bits of a, b and the 8-bit result, like the
 * ARM V flag, not by computing in a wider type.
 *   add8_overflows(100, 50) == 1    add8_overflows(-100, 50) == 0         */
int add8_overflows(int8_t a, int8_t b);

/* ===================================================================
 * PART 4: Fields, rotation, byte order
 * =================================================================== */

/* Extract `width` bits starting at bit `lsb`.  (ARM's UBFX)
 *   extract_bits(0xE0821003, 12, 4) == 1   (Rd field of ADD R1, R2, R3)
 * width may be 1..32.                                                     */
uint32_t extract_bits(uint32_t x, int lsb, int width);

/* Rotate right by n (0..31). Bits that fall off the right come back on the left.
 *   rotate_right(0x000000FF, 8) == 0xFF000000                             */
uint32_t rotate_right(uint32_t x, int n);

/* Reverse the byte order (little-endian <-> big-endian).
 *   swap_endian(0xE0821003) == 0x031082E0                                 */
uint32_t swap_endian(uint32_t x);

/* ===================================================================
 * PART 5: Capstone, an ARM data-processing instruction decoder (book §6.4)
 *
 *   31:28 27:26 25  24:21  20  19:16 15:12 11:0
 *   cond   op   I    cmd    S    Rn    Rd   Src2
 *
 *   I = 1: Src2 = rot(11:8) imm8(7:0);  value = imm8 rotated right by 2*rot
 *   I = 0: Src2 = shamt5(11:7) sh(6:5) 0 Rm(3:0)   (you may assume shamt5 = sh = 0)
 *
 *   cmd: 0000 AND  0001 EOR  0010 SUB  0100 ADD  1100 ORR  1101 MOV  1010 CMP
 *
 * Write into out (room for 64 chars), registers as R0..R15, immediates as
 * "#0x" + uppercase hex with no leading zeros:
 *   0xE0821003 -> "ADD R1, R2, R3"
 *   0xE241002A -> "SUB R0, R1, #0x2A"
 *   0xE3A000FF -> "MOV R0, #0xFF"          (MOV has no Rn)
 *   0xE3510000 -> "CMP R1, #0x0"           (CMP has no Rd)
 * Return 1 on success, 0 if op != 00 or cmd is not in the table above.
 * You may use snprintf here.                                              */
int decode_arm_dp(uint32_t instr, char *out);

#endif
