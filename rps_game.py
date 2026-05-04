import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_user_choice():
    while True:
        print("\nChoose: (r)ock, (p)aper, (s)cissors, (q)uit")
        choice = input("Your choice: ").lower().strip()
        if choice in ['r', 'p', 's', 'q']:
            return choice
        print("Invalid input. Try r, p, s, or q.")

def get_computer_choice():
    return random.choice(['r', 'p', 's'])

def determine_winner(user, computer):
    if user == computer:
        return 'draw'
    elif (user == 'r' and computer == 's') or \
         (user == 's' and computer == 'p') or \
         (user == 'p' and computer == 'r'):
        return 'user'
    else:
        return 'computer'

def rps_game():
    clear_screen()
    print("=== Rock Paper Scissors ===")
    user_score = 0
    computer_score = 0
    
    while True:
        user = get_user_choice()
        if user == 'q':
            print(f"\nFinal Score - You: {user_score}, Computer: {computer_score}")
            print("Thanks for playing!")
            break
        
        computer = get_computer_choice()
        
        print(f"\nYou chose: { {'r':'Rock', 'p':'Paper', 's':'Scissors'}[user] }")
        print(f"Computer chose: { {'r':'Rock', 'p':'Paper', 's':'Scissors'}[computer] }")
        
        winner = determine_winner(user, computer)
        if winner == 'user':
            user_score += 1
            print("You win this round!")
        elif winner == 'computer':
            computer_score += 1
            print("Computer wins this round!")
        else:
            print("It's a draw!")
        
        input("\nPress Enter for next round...")
        clear_screen()

if __name__ == "__main__":
    rps_game()

