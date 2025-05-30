import random

def get_computer_choice():
    """Generate random choice for computer"""
    choices = ['snake', 'water', 'gun']
    return random.choice(choices)

def get_user_choice():
    """Get user's choice with input validation"""
    while True:
        choice = input("\nEnter your choice (snake/water/gun): ").lower().strip()
        if choice in ['snake', 'water', 'gun']:
            return choice
        else:
            print("Invalid choice! Please enter 'snake', 'water', or 'gun'")

def determine_winner(user_choice, computer_choice):
    """Determine the winner based on game rules"""
    if user_choice == computer_choice:
        return "tie"
    
    # Define winning conditions
    winning_combinations = {
        'snake': 'water',    # Snake drinks water
        'water': 'gun',      # Water drowns gun
        'gun': 'snake'       # Gun shoots snake
    }
    
    if winning_combinations[user_choice] == computer_choice:
        return "user"
    else:
        return "computer"

def display_choices(user_choice, computer_choice):
    """Display both player choices"""
    print(f"\nYou chose: {user_choice.upper()}")
    print(f"Computer chose: {computer_choice.upper()}")

def display_result(result, user_choice, computer_choice):
    """Display the result with explanation"""
    explanations = {
        ('snake', 'water'): "Snake drinks water",
        ('water', 'gun'): "Water drowns gun", 
        ('gun', 'snake'): "Gun shoots snake"
    }
    
    if result == "tie":
        print("It's a TIE! 🤝")
    elif result == "user":
        explanation = explanations.get((user_choice, computer_choice), "")
        print(f"You WIN! 🎉 ({explanation})")
    else:
        explanation = explanations.get((computer_choice, user_choice), "")
        print(f"Computer WINS! 🤖 ({explanation})")

def display_score(user_score, computer_score, ties):
    """Display current score"""
    print(f"\n--- SCORE ---")
    print(f"You: {user_score}")
    print(f"Computer: {computer_score}")
    print(f"Ties: {ties}")
    print("-" * 13)

def play_again():
    """Ask if user wants to play again"""
    while True:
        choice = input("\nDo you want to play again? (yes/no): ").lower().strip()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'")

def main():
    """Main game function"""
    print("🐍💧🔫 Welcome to Snake, Water, Gun Game! 🔫💧🐍")
    print("\nGame Rules:")
    print("• Snake drinks Water (Snake wins)")
    print("• Water drowns Gun (Water wins)")
    print("• Gun shoots Snake (Gun wins)")
    print("• Same choices result in a tie")
    
    user_score = 0
    computer_score = 0
    ties = 0
    
    while True:
        # Get choices
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        
        # Display choices
        display_choices(user_choice, computer_choice)
        
        # Determine and display result
        result = determine_winner(user_choice, computer_choice)
        display_result(result, user_choice, computer_choice)
        
        # Update scores
        if result == "user":
            user_score += 1
        elif result == "computer":
            computer_score += 1
        else:
            ties += 1
        
        # Display current score
        display_score(user_score, computer_score, ties)
        
        # Ask to play again
        if not play_again():
            break
    
    # Final results
    print(f"\n🎮 Final Results:")
    print(f"Your wins: {user_score}")
    print(f"Computer wins: {computer_score}")
    print(f"Ties: {ties}")
    
    if user_score > computer_score:
        print("🏆 Congratulations! You are the overall winner!")
    elif computer_score > user_score:
        print("🤖 Computer wins overall! Better luck next time!")
    else:
        print("🤝 It's a tie overall! Great game!")
    
    print("\nThanks for playing! 👋")

if __name__ == "__main__":
    main()