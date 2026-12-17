first, second = 12, 18
a, b = first, second

while b:
    a, b = b, a % b

print("LCM:", first * second // a)
