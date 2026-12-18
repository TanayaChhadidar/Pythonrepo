scores = {"Riya": 82, "Aarav": 91, "Meera": 76}
ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
print(ranked)
