# Week 1 · Recall quiz

Sat 5 Dec 2026 · answered from memory, no notes · **score: 3/4**

## 1. What does `@dataclass(frozen=True)` give you, and what's its Java equivalent?

Firstly, `@dataclass` is a decorator, similar to records in Java, which helps us write less bloated code (constructor initialization, setters and getters are no longer needed because it handles them internally).

`frozen=True` means that once a variable in a class is assigned a value, there is no way to reassign another value. Compared with Java, it is like the `final` keyword.

> **Correction:** a Java record is closest to `@dataclass(frozen=True)`; a plain `@dataclass` can still be changed.

## 2. Why don't type hints stop a wrong type when the code runs?

Type hints are just code validation/check rules that describe types. In order to check them, we use `mypy`.

> **Correction:** ❌ `mypy` checks **before** the code runs (like `tsc`), not at runtime. When the code runs, nothing checks the hints. Same mistake as Day 2.

## 3. Why does `gather` finish 3 waits in 1 s instead of 3 s?

`gather` is an asyncio method, similar to `Promise.all` in JS. It finishes 3 waits in 1 second because all three start at the same time instead of one after another, so less time is spent waiting.

> **Correction:** while one task waits, the loop starts the others, so all 3 wait at the same time on one thread.

## 4. Why is NumPy faster than a Python loop?

NumPy is a library for handling large-scale mathematical computation on arrays. NumPy is faster than a Python loop because:

- Python collections (lists, tuples, dictionaries) are heterogeneous: they can be a mixture of types, which makes math operations complicated.
- NumPy arrays hold elements of a single data type, stored in contiguous memory locations, so they evaluate faster.
- Python objects are scattered across memory with pointer references, so a Python loop usually takes more time.

In simple terms, it is the difference between vectorization and a Python loop: the loop runs in C over the whole array instead of one Python step per number.
