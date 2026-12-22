import pandas as pd

data = pd.DataFrame({"name": ["Ana", "Ben"], "score": [88, 72]})
print(data[data["score"] >= 80])
