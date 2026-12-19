import time

start = time.perf_counter()
sum(range(100000))
elapsed = time.perf_counter() - start
print("Elapsed:", round(elapsed, 6), "seconds")
