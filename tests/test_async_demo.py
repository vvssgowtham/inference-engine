import asyncio
import time

from async_demo import all_at_a_time, one_at_a_time


def test_all_at_once_is_fast():
    start = time.perf_counter()
    asyncio.run(all_at_a_time())
    assert time.perf_counter() - start < 1.5


def test_one_at_a_time_is_slow():
    start = time.perf_counter()
    asyncio.run(one_at_a_time())
    assert time.perf_counter() - start >= 3
