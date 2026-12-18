size = 5

for row in range(1, size + 1):
    print(" ".join(str(row * column) for column in range(1, size + 1)))
