What does @dataclass(frozen=True) give you, and what's its Java equivalent?

Firstly dataclass is an annotation which is similar to records in JAVA which helps us in writing non bloated code ( like constructor initialization, setters, getters gets eliminated meaning there is no need of that but internally it handles )
fronzen=True actually mean that when a variable in a class got assigned with a value there is no way to which we can re-assign another value, compared with java's final keyword. A Java record is closest to @dataclass(frozen=True); a plain @dataclass can still be changed

Why don't type hints stop a wrong type when the code runs?

Typehints are just code validation/code check rules which evaluates type but inorder to make that typecheck work at run time we use mypy, but mypy checks BEFORE the code runs (like tsc), not at runtime. When the code runs, nothing checks the hints

Why does gather finish 3 waits in 1 s instead of 3 s?

gather is an asyncio method, similar to Promise.all in JS. It finishes 3 waits in 1 second because all three start at the same time instead of one after another, so less time is spent waiting. While one task waits, the loop starts the others, so all 3 wait at the same time on one thread

Why is NumPy faster than a Python loop?

Numpy is library for handling large scale mathematical computation on arrays, coming to the reason why numpy is faster than python loop is because first data inconsistency in python iterators like (lists,tuples,dictionary) means these are heterogenous can be mixture of types which is again complicated while handling math operations,where as numpy arrays are single data type elements which are stored in continous memory locations so that it evaluates faster also the objects in python were scattered across memory with pointer refernces so it usually takes time in python loop, in simple terms it is the difference between vectorization and python loop: the loop runs in C over the whole array instead of one Python step per number