# Shared build rules. Each topic folder's Makefile includes this file.
.PRECIOUS: bin/%

CC = gcc
CFLAGS = -std=c23 -Wall -Wextra -g -fsanitize=undefined,address

bin/%: %.c
	@mkdir -p bin
	$(CC) $(CFLAGS) $< -o $@ $(LDLIBS)

run-%: bin/%
	./$<

.PHONY: clean
clean:
	rm -rf bin
