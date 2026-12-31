import numpy as np
marks = np.array([
     [80, 70, 90],
      [60, 75, 65],
    [90, 85, 95],
    [45, 55, 60],
    [70, 80, 75]
])
print(marks)
total = np.sum(marks, axis=1)
print("Total Marks",total)

average = np.mean(marks, axis=1)
print("Average:",average)

subject_avg = np.mean(marks, axis=0)
print(subject_avg)

print("Highest marks", np.max(marks))
print("Lowest marks", np.min(marks))

result = average > 75

print(result)
print(average[result])

