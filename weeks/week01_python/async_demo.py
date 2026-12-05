import asyncio
import time


async def cook(order: str) -> str:
    # time.sleep(1)  noqa: ASYNC251
    await asyncio.sleep(1)
    return order


async def one_at_a_time():
    await cook("a")
    await cook("b")
    await cook("c")


async def all_at_a_time():
    await asyncio.gather(cook("a"), cook("b"), cook("c"))


# Only runs with `python async_demo.py`, not when tests import this file
if __name__ == "__main__":
    start = time.perf_counter()
    asyncio.run(one_at_a_time())
    print("one at a time:", round(time.perf_counter() - start, 1), "s")

    start = time.perf_counter()
    asyncio.run(all_at_a_time())
    print("all at once:", round(time.perf_counter() - start, 1), "s")

# 1. await asyncio.sleep(1) tells the event loop: "pause me, wake me in 1 second."
# 2. While it waits, the loop runs the other coroutines (cook("b"), cook("c")).
# 3. When the second is up, the loop resumes it.
