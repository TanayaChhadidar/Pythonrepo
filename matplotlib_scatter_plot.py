import matplotlib.pyplot as plt

plt.scatter([1, 2, 3], [3, 1, 4])
plt.xlabel("Hours")
plt.ylabel("Score")
print(plt.gca().get_xlabel(), plt.gca().get_ylabel())
plt.close()
