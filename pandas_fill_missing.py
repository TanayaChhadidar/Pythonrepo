import pandas as pd

values = pd.Series([2, None, 8])
print(values.fillna(values.mean()))
