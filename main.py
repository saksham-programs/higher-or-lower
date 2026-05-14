import random
from art import logo, vs
from game_data import data


def check_answer(user_guess, a_followers, b_followers):
    """Compares follower counts based on the user's 'a' or 'b' guess."""
    if a_followers > b_followers:
        return user_guess == 'a'
    else:
        return user_guess == 'b'


def game():
    score = 0
    print(logo)

    # Starting accounts
    account_a = random.choice(data)
    account_b = random.choice(data)

    while True:
        # Ensure account_b is different from account_a
        while account_a == account_b:
            account_b = random.choice(data)

        print(f"Compare A: {account_a['name']}, a {account_a['description']}, from {account_a['country']}")
        print(vs)
        print(f"Against B: {account_b['name']}, a {account_b['description']}, from {account_b['country']}")

        user_guess = input("Who has more followers? Type 'a' or 'b': ").lower()

        a_followers = account_a['follower_count']
        b_followers = account_b['follower_count']

        # Fix: Check the answer and update score or end game
        if check_answer(user_guess, a_followers, b_followers):
            score += 1
            print(f"You're right! Current score: {score}")
            # The winner becomes the new A for the next round
            account_a = account_b
            account_b = random.choice(data)
        else:
            print(f"Sorry, you lost. Final score: {score}")

            # Use your specific exit logic
            play_again = input("Do you want to play again? (y/n): ").lower()
            if play_again == 'y':
                exit(game())  # Restarts the game, then exits when that game is over
            else:
                print("Goodbye!")
                exit()  # Standard built-in exit


# Initial call to start the game
game()
