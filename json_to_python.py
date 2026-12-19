import json

data = '{"name": "Tanaya", "score": 95}'
python_data = json.loads(data)
print(python_data["name"])
print(python_data["score"])
