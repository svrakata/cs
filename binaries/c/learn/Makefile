.PRECIOUS: bin/%

CC = gcc
CFLAGS = -std=c23 -Wall -Wextra -g -fsanitize=undefined,address

bin/%: %.c
	@mkdir -p bin
	$(CC) $(CFLAGS) $< -o $@

run-%: bin/%
	./$<

clean: 
	rm -rf bin