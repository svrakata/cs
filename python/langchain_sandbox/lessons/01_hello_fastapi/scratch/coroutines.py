"""The single biggest difference from JavaScript. Stdlib only -- no deps needed.

Run: uv run python lessons/01_hello_fastapi/scratch/coroutines.py
"""

import asyncio
import time


async def greet(name):
    print(f"  -> greet({name}) actually started")
    await asyncio.sleep(1)
    print(f"  -> greet({name}) finished")
    return f"hello {name}"


def part_one():
    print("\n[1] Calling a coroutine function does NOT run it.")
    print("    In JS, `greet('a')` would run immediately up to the first await.")
    coro = greet("a")
    print(f"    We got back: {coro!r}")
    print("    Nothing above this line printed from inside greet(). It is INERT.")
    coro.close()  # avoid the "never awaited" warning


async def part_two():
    print("\n[2] Awaiting one at a time: sequential.")
    t = time.perf_counter()
    await greet("b")
    await greet("c")
    print(f"    took {time.perf_counter() - t:.1f}s")


async def part_three():
    print("\n[3] Handing BOTH to the loop first: concurrent.")
    t = time.perf_counter()
    await asyncio.gather(greet("d"), greet("e"))
    print(f"    took {time.perf_counter() - t:.1f}s")
    print("    Same total work. Concurrency came from gather(), not from `async`.")


async def part_four():
    print("\n[4] A blocking call inside async code freezes the WHOLE loop.")
    t = time.perf_counter()

    async def tick():
        for i in range(3):
            await asyncio.sleep(0.3)
            print(f"    tick {i} at {time.perf_counter() - t:.1f}s")

    async def rude():
        time.sleep(1.0)  # <-- NOT awaited. Blocks the thread.
        print(f"    rude() done at {time.perf_counter() - t:.1f}s")

    await asyncio.gather(tick(), rude())
    print("    Notice: no ticks happened during rude(). One thread, one loop.")


async def main():
    part_one()
    await part_two()
    await part_three()
    await part_four()


# asyncio.run() STARTS the event loop. In Python it is not running by default --
# unlike Node, where the loop is the runtime itself and always there.
asyncio.run(main())
