answers = {"capital of France": "paris", "2 + 3": "5", "first letter": "a"}
responses = {"capital of France": "Paris", "2 + 3": "5", "first letter": "b"}
score = sum(responses[question].lower() == answer for question, answer in answers.items())
print("Score:", score, "/", len(answers))
