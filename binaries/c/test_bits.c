/* Tests for bits.c. Don't edit; make your code pass these. */
#include "bits.h"
#include <stdio.h>
#include <string.h>

static int pass = 0, fail = 0;

#define CHECK_INT(expr, want) do {                                            \
    long long _g = (long long)(expr), _w = (long long)(want);                 \
    if (_g == _w) pass++;                                                     \
    else { fail++; printf("  FAIL %-40s got %lld (0x%llX), want %lld (0x%llX)\n", \
                          #expr, _g, (unsigned long long)_g & 0xFFFFFFFFull,  \
                          _w, (unsigned long long)_w & 0xFFFFFFFFull); }      \
} while (0)

#define CHECK_STR(got, want, label) do {                                      \
    if (strcmp((got), (want)) == 0) pass++;                                   \
    else { fail++; printf("  FAIL %-40s got \"%s\", want \"%s\"\n", label, got, want); } \
} while (0)

static void part(const char *name) { printf("%s\n", name); }

int main(void) {
    char buf[80];
    int ok;

    part("PART 1: base conversion");
    CHECK_INT(digit_value('0', 2), 0);
    CHECK_INT(digit_value('1', 2), 1);
    CHECK_INT(digit_value('2', 2), -1);
    CHECK_INT(digit_value('7', 8), 7);
    CHECK_INT(digit_value('8', 8), -1);
    CHECK_INT(digit_value('9', 10), 9);
    CHECK_INT(digit_value('a', 16), 10);
    CHECK_INT(digit_value('F', 16), 15);
    CHECK_INT(digit_value('g', 16), -1);
    CHECK_INT(digit_value('a', 10), -1);

    CHECK_INT(parse_base("1011", 2, &ok), 11);          CHECK_INT(ok, 1);
    CHECK_INT(parse_base("11111111", 2, &ok), 255);     CHECK_INT(ok, 1);
    CHECK_INT(parse_base("755", 8, &ok), 493);          CHECK_INT(ok, 1);
    CHECK_INT(parse_base("ff", 16, &ok), 255);          CHECK_INT(ok, 1);
    CHECK_INT(parse_base("E0821003", 16, &ok), 0xE0821003u); CHECK_INT(ok, 1);
    CHECK_INT(parse_base("FFFFFFFF", 16, &ok), 0xFFFFFFFFu); CHECK_INT(ok, 1);
    CHECK_INT(parse_base("347", 10, &ok), 347);         CHECK_INT(ok, 1);
    parse_base("102", 2, &ok);                          CHECK_INT(ok, 0);
    parse_base("", 16, &ok);                            CHECK_INT(ok, 0);

    to_base(0, 2, buf);           CHECK_STR(buf, "0", "to_base(0, 2)");
    to_base(11, 2, buf);          CHECK_STR(buf, "1011", "to_base(11, 2)");
    to_base(255, 16, buf);        CHECK_STR(buf, "FF", "to_base(255, 16)");
    to_base(493, 8, buf);         CHECK_STR(buf, "755", "to_base(493, 8)");
    to_base(0xE0821003u, 16, buf); CHECK_STR(buf, "E0821003", "to_base(0xE0821003, 16)");
    to_base(0xFFFFFFFFu, 2, buf); CHECK_STR(buf, "11111111111111111111111111111111", "to_base(0xFFFFFFFF, 2)");
    to_base(2026, 10, buf);       CHECK_STR(buf, "2026", "to_base(2026, 10)");

    to_bin_grouped(0xB2, 8, buf);  CHECK_STR(buf, "1011 0010", "to_bin_grouped(0xB2, 8)");
    to_bin_grouped(5, 4, buf);     CHECK_STR(buf, "0101", "to_bin_grouped(5, 4)");
    to_bin_grouped(5, 6, buf);     CHECK_STR(buf, "00 0101", "to_bin_grouped(5, 6)");
    to_bin_grouped(0xE0821003u, 32, buf);
    CHECK_STR(buf, "1110 0000 1000 0010 0001 0000 0000 0011", "to_bin_grouped(0xE0821003, 32)");

    part("PART 2: single bits");
    CHECK_INT(get_bit(0xA5, 0), 1);
    CHECK_INT(get_bit(0xA5, 1), 0);
    CHECK_INT(get_bit(0xA5, 7), 1);
    CHECK_INT(get_bit(0x80000000u, 31), 1);
    CHECK_INT(set_bit(0x00, 3), 0x08);
    CHECK_INT(set_bit(0x08, 3), 0x08);
    CHECK_INT(set_bit(0, 31), 0x80000000u);
    CHECK_INT(clear_bit(0xFF, 0), 0xFE);
    CHECK_INT(clear_bit(0xFF, 7), 0x7F);
    CHECK_INT(clear_bit(0x0F, 7), 0x0F);
    CHECK_INT(toggle_bit(0xA5, 0), 0xA4);
    CHECK_INT(toggle_bit(0xA5, 1), 0xA7);
    CHECK_INT(popcount(0), 0);
    CHECK_INT(popcount(0xFF), 8);
    CHECK_INT(popcount(0xA5), 4);
    CHECK_INT(popcount(0xFFFFFFFFu), 32);
    CHECK_INT(is_power_of_two(0), 0);
    CHECK_INT(is_power_of_two(1), 1);
    CHECK_INT(is_power_of_two(64), 1);
    CHECK_INT(is_power_of_two(96), 0);
    CHECK_INT(is_power_of_two(0x80000000u), 1);
    CHECK_INT(is_power_of_two(0xFFFFFFFFu), 0);

    part("PART 3: two's complement");
    CHECK_INT(sign_extend(0xF, 4), -1);
    CHECK_INT(sign_extend(0x7, 4), 7);
    CHECK_INT(sign_extend(0x8, 4), -8);
    CHECK_INT(sign_extend(0xFB, 8), -5);
    CHECK_INT(sign_extend(0x7F, 8), 127);
    CHECK_INT(sign_extend(0x80, 8), -128);
    CHECK_INT(sign_extend(0x1FB, 8), -5);           /* ignores bits above width */
    CHECK_INT(sign_extend(0xFFFFFE, 24), -2);
    CHECK_INT(sign_extend(0x000010, 24), 16);
    CHECK_INT(sign_extend(0xFFFFFFFFu, 32), -1);
    CHECK_INT(twos_negate(5), 0xFFFFFFFBu);
    CHECK_INT(twos_negate(0xFFFFFFFBu), 5);
    CHECK_INT(twos_negate(0), 0);
    CHECK_INT(twos_negate(0x80000000u), 0x80000000u); /* the weird one: -(-2^31) */
    CHECK_INT(add8_overflows(100, 50), 1);
    CHECK_INT(add8_overflows(-100, 50), 0);
    CHECK_INT(add8_overflows(-100, -50), 1);
    CHECK_INT(add8_overflows(127, 0), 0);
    CHECK_INT(add8_overflows(127, 1), 1);
    CHECK_INT(add8_overflows(-128, -1), 1);
    CHECK_INT(add8_overflows(-64, -64), 0);
    CHECK_INT(add8_overflows(64, 64), 1);

    part("PART 4: fields, rotation, byte order");
    CHECK_INT(extract_bits(0xE0821003u, 28, 4), 0xE);   /* cond */
    CHECK_INT(extract_bits(0xE0821003u, 21, 4), 0x4);   /* cmd = ADD */
    CHECK_INT(extract_bits(0xE0821003u, 16, 4), 2);     /* Rn */
    CHECK_INT(extract_bits(0xE0821003u, 12, 4), 1);     /* Rd */
    CHECK_INT(extract_bits(0xE0821003u, 0, 4), 3);      /* Rm */
    CHECK_INT(extract_bits(0xE0821003u, 0, 32), 0xE0821003u);
    CHECK_INT(extract_bits(0xABCD, 4, 8), 0xBC);
    CHECK_INT(rotate_right(0x000000FFu, 8), 0xFF000000u);
    CHECK_INT(rotate_right(0x12345678u, 4), 0x81234567u);
    CHECK_INT(rotate_right(0x12345678u, 0), 0x12345678u);
    CHECK_INT(rotate_right(0x00000001u, 1), 0x80000000u);
    CHECK_INT(swap_endian(0xE0821003u), 0x031082E0u);
    CHECK_INT(swap_endian(0x11223344u), 0x44332211u);
    CHECK_INT(swap_endian(swap_endian(0xDEADBEEFu)), 0xDEADBEEFu);

    part("PART 5: ARM decoder");
    /* Every encoding below was checked with: echo '<asm>' | llvm-mc -triple=armv7 -show-encoding */
    struct { uint32_t instr; const char *want; } cases[] = {
        { 0xE0821003u, "ADD R1, R2, R3" },
        { 0xE241002Au, "SUB R0, R1, #0x2A" },
        { 0xE3A000FFu, "MOV R0, #0xFF" },
        { 0xE3A014FFu, "MOV R1, #0xFF000000" },   /* imm8=0xFF, rot=4 -> ROR 8 */
        { 0xE3510000u, "CMP R1, #0x0" },
        { 0xE0054006u, "AND R4, R5, R6" },
        { 0xE3832010u, "ORR R2, R3, #0x10" },
        { 0xE0277007u, "EOR R7, R7, R7" },
        { 0xE1A03004u, "MOV R3, R4" },
        { 0xE04A900Bu, "SUB R9, R10, R11" },
        { 0xE28DCE3Fu, "ADD R12, R13, #0x3F0" },  /* imm8=0x3F, rot=14 -> ROR 28 */
    };
    for (size_t i = 0; i < sizeof cases / sizeof cases[0]; i++) {
        char label[48];
        snprintf(label, sizeof label, "decode_arm_dp(0x%08X)", cases[i].instr);
        buf[0] = '\0';
        int r = decode_arm_dp(cases[i].instr, buf);
        if (!r) { fail++; printf("  FAIL %-40s returned 0, want \"%s\"\n", label, cases[i].want); }
        else CHECK_STR(buf, cases[i].want, label);
    }
    CHECK_INT(decode_arm_dp(0xE5912004u, buf), 0);  /* LDR R2, [R1, #4]: op = 01, not data-processing */
    CHECK_INT(decode_arm_dp(0xE0A21003u, buf), 0);  /* ADC: cmd 0101, not in our table */

    printf("\n%d passed, %d failed\n", pass, fail);
    return fail != 0;
}
