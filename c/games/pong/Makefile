LDLIBS = -lraylib

# The graphics driver leaks a little memory, so skip the leak check here.
# The other sanitizer checks stay on.
export ASAN_OPTIONS = detect_leaks=0

include ../../common.mk
