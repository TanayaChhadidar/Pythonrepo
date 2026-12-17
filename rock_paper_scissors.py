import random

choices = ["rock", "paper", "scissors"]
player = "rock"
computer = random.choice(choices)
winning_pairs = {("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")}
result = "Tie" if player == computer else "You win" if (player, computer) in winning_pairs else "Computer wins"
print("You:", player)
print("Computer:", computer)
print(result)
