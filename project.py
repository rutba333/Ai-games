import random

def play_game():
    choices = ['rock', 'paper', 'scissors']
    
    while True:
        player_choice = input("Enter your choice (rock, paper, scissors) or 'quit' to exit: ").lower()
        
        if player_choice == 'quit':
            print("Thanks for playing! Goodbye.")
            break
            
        if player_choice not in choices:
            print("Invalid choice. Please choose again.")
            continue
            
        ai_choice = random.choice(choices)
        
        print(f"You chose: {player_choice}")
        print(f"AI chose: {ai_choice}")
        
        if player_choice == ai_choice:
            print("It's a tie! 🤝")
            
        elif (player_choice == 'rock' and ai_choice == 'scissors') or \
             (player_choice == 'paper' and ai_choice == 'rock') or \
             (player_choice == 'scissors' and ai_choice == 'paper'):
            print("You win! 🎉")
            
        else:
            print("AI wins! 🤖")

if __name__ == "__main__":
    play_game()