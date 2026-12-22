import pandas as pd

data = pd.DataFrame({"item": ["pear", "apple"], "price": [3, 2]})
print(data.sort_values("price"))
