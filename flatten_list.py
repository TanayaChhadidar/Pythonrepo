nested = [[1, 2], [3, 4], [5]]
flattened = [value for group in nested for value in group]
print(flattened)
