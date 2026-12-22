import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [2, 5, 4], marker="o")
plt.title("Weekly Trend")
print(plt.gca().get_title())
plt.close()
