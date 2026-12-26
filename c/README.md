# C exercises

One folder per topic. Each has a `README.md` with the tasks.

| Topic | What's in it |
|---|---|
| [basics](basics/README.md) | hello world, types, sizes and ranges |
| [printf](printf/README.md) | formatted output, variables, calculations, first loop |

## Running a program

Go into the topic folder and use the file name without `.c`:

```bash
cd c/printf
make run-p1     # compile p1.c if it changed, then run it
make clean      # delete the compiled programs in bin/
```

## Adding a topic

Create a folder with a `Makefile` containing this one line:

```make
include ../common.mk
```

The build rules themselves live in `common.mk`, so there is only one copy to change.
