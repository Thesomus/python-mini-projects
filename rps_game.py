import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"

def main():
    print("Welcome to Rock-Paper-Scissors!")
    player_score = 0
    computer_score = 0

    while True:
        player = input("\nChoose rock, paper, or scissors (or type quit): ").lower()
        if player == "quit":
            print("Thanks for playing!")
            break
        if player not in ["rock", "paper", "scissors"]:
            print("Invalid choice, try again.")
            continue

        computer = get_computer_choice()
        print(f"Computer chose: {computer}")

        result = get_winner(player, computer)

        if result == "draw":
            print("It's a draw!")
        elif result == "player":
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"Score - You: {player_score} | Computer: {computer_score}")

if __name__ == "__main__":
    main()
