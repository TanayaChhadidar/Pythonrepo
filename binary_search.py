numbers = [3, 7, 11, 18, 24, 31]
target = 18
low, high = 0, len(numbers) - 1

while low <= high:
    middle = (low + high) // 2
    if numbers[middle] == target:
        print("Index:", middle)
        break
    if numbers[middle] < target:
        low = middle + 1
    else:
        high = middle - 1
else:
    print("Not found")
