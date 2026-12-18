number = 84
factor = 2

while factor * factor <= number:
    if number % factor == 0:
        print(factor)
        number //= factor
    else:
        factor += 1

if number > 1:
    print(number)
