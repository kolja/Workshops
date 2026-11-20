```python
import random

def play_game(player):
    choices = ["Stein", "Schere", "Papier"]

    computer = random.choice(choices)

    print("Du: ", player)
    print("Computer: ", computer)

    if player == computer:
        print("Unentschieden!")
    elif player == "Stein" and computer == "Schere":
        print("You win!")
    elif player == "Schere" and computer == "Papier":
        print("You win!")
    elif player == "Papier" and computer == "Stein":
        print("You win!")
    else:
        print("Der Computer hat gewonnen!")


player = input("Stein, Schere oder Papier? ")
play_game(player)
```
