CC      ?= gcc
CFLAGS  ?= -std=c11 -Wall -Wextra -g -fsanitize=undefined,address

.PHONY: test solution clean

# Test YOUR code
test: test_bits
	./test_bits

test_bits: bits.c bits.h test_bits.c
	$(CC) $(CFLAGS) -o $@ bits.c test_bits.c

# Test the reference solution
solution: test_solution
	./test_solution

test_solution: solutions/bits.c bits.h test_bits.c
	$(CC) $(CFLAGS) -I. -o $@ solutions/bits.c test_bits.c

clean:
	rm -f test_bits test_solution
