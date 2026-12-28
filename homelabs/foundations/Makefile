CC ?= cc
CFLAGS ?= -std=c17 -O0 -g -Wall -Wextra -Wpedantic -Wconversion -Wshadow
.PHONY: all test
all: bin/count bin/check bin/worker bin/pressure bin/tcp
bin/%: src/%.c
	mkdir -p bin
	$(CC) $(CFLAGS) $< -o $@
test: all
	python3 tests/verify.py
