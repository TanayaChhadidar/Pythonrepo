count = 8
sequence = [0, 1]

while len(sequence) < count:
    sequence.append(sequence[-1] + sequence[-2])

print(sequence[:count])
