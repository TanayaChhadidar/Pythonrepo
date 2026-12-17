first, second = 84, 30

while second:
    first, second = second, first % second

print("GCD:", first)
