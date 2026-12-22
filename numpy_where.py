import numpy as np

values = np.array([3, 12, 7, 20])
print(np.where(values > 10, "high", "low"))
