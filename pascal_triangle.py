rows = 5
triangle = [[1]]

for i in range(1, rows):
    previous = triangle[-1]
    row = [1] + [previous[j] + previous[j + 1] for j in range(len(previous) - 1)] + [1]
    triangle.append(row)

for row in triangle:
    print(row)
