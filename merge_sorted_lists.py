first = [1, 4, 8]
second = [2, 3, 9]
merged = []
i = j = 0

while i < len(first) and j < len(second):
    if first[i] <= second[j]:
        merged.append(first[i])
        i += 1
    else:
        merged.append(second[j])
        j += 1

print(merged + first[i:] + second[j:])
