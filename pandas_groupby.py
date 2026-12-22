import pandas as pd

data = pd.DataFrame({"team": ["A", "B", "A"], "points": [4, 7, 6]})
print(data.groupby("team")["points"].sum())
