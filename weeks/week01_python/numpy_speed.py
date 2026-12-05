# Numpy is a general purpose array processing package which provides a high-performance multi-dimensional array object
# and tools to work on these arrays
#
# arrays in numpys are collection of similar data type elements stored in a multidimensional structure
# Number of dimensions in an array is called its rank, Number of dimensions in an array is called its rank,
# np.array([list]),np.array((tuple)),np.array([],dtype={can be np.int64, np.float64}),np.add(arr1,arr2),np.sum(arr),np.sqrt(arr) and there is much more regarding methods which can be found online
#
# Validating the difference between speeds from nrml python loops to numpy computation

import time

import numpy as np

SIZE = 1_000_000
# Just a basic list of 1 million numbers
numbers = list(range(SIZE))
# np.arange() gives even sized array from start based on the given number
array = np.arange(SIZE)

# NOTE : numbers is a list which means heterogenous can be of combination of types so it will be scattered in the memory Because of this, the list actually stores pointers (memory addresses) meaning here we have 1 million numbers where each number is nothing but an object where each object is gotten pointed out by python and these will be stored in memory along with the objects so considering sizes it is 80MB(8 bytes) for pointers and 280MB(one integer object is 28 bytes) for 10million whereas
# numpy array will have contigous block of memory for all 10 million numbers so 8 bytes for each integer which is 80mb that's it also critical difference i got to know is A Python integer object typically takes around 28 bytes (on a common 64-bit Python build).

start = time.perf_counter()
result = []
for number in numbers:
    result.append(number * number)
loop_in_seconds = time.perf_counter() - start

# Approach 2:
start = time.perf_counter()
result_numpy = array * array
numpy_time = time.perf_counter() - start

assert result == result_numpy.tolist()  # same answer, only speed differs

print(f"Python Loop: {loop_in_seconds * 1000:.1f} ms")
print(f"NumPy: {numpy_time * 1000:.1f} ms")

print(f"Speedup: {loop_in_seconds / numpy_time:.2f}x")
