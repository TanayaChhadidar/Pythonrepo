number = 28
divisor_sum = sum(divisor for divisor in range(1, number) if number % divisor == 0)
print("Perfect number" if divisor_sum == number else "Not a perfect number")
