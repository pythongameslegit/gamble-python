import random
import time

def print_divider():
    print("\n" + "="*40 + "\n")

def get_valid_bet(balance):
    """Prompts the user for a bet and ensures it is valid."""
    while True:
        try:
            bet_input = input(f"Your current balance: £{balance:.2f}. Enter your bet: £")
            bet = float(bet_input)
            if bet <= 0:
                print("❌ Bet must be greater than zero.")
            elif bet > balance:
                print("❌ You cannot bet more than your current balance.")
            else:
                return bet
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.")

def play_slots(balance):
    """Simulates a 3-reel slot machine game."""
    print_divider()
    print("🎰 WELCOME TO PYTHON SLOTS 🎰")
   
    bet = get_valid_bet(balance)
    balance -= bet
   
    # Define symbols and payout multipliers
    symbols = ["🍒", "🍋", "🔔", "⭐", "💎"]
    multipliers = {"🍒": 2, "🍋": 3, "🔔": 5, "⭐": 10, "💎": 25}
   
    print("\nSpinning the reels...")
    time.sleep(1)
   
    # Generate random outcome for 3 reels
    reels = [random.choice(symbols) for _ in range(3)]
    print(f"│ {reels[0]} │ {reels[1]} │ {reels[2]} │")
   
    # Check winning logic
    if reels[0] == reels[1] == reels[2]:
        winning_symbol = reels[0]
        payout = bet * multipliers[winning_symbol]
        balance += payout
        print(f"🎉 JACKPOT! 3-in-a-row! You won £{payout:.2f}!")
    elif reels[0] == reels[1] or reels[1] == reels[2] or reels[0] == reels[2]:
        payout = bet * 1.5
        balance += payout
        print(f"✨ Double! You matched 2 symbols! You won £{payout:.2f}!")
    else:
        print("😭 No match. Better luck next time!")
       
    return balance

def play_roulette(balance):
    """Simulates a simplified European Roulette game (Red, Black, or Green)."""
    print_divider()
    print("🎡 WELCOME TO ROULETTE 🎡")
   
    bet = get_valid_bet(balance)
   
    print("\nChoose your bet type:")
    print("1. Red (Pays 2x)")
    print("2. Black (Pays 2x)")
    print("3. Green / Zero (Pays 35x)")
   
    choice = input("Select an option (1-3): ").strip()
    while choice not in ["1", "2", "3"]:
        choice = input("Invalid choice. Select 1, 2, or 3: ").strip()
       
    balance -= bet
   
    # Simulate a European wheel (0 to 36)
    # 0 is Green. 1-18 are Red, 19-36 are Black.
    spin_result = random.randint(0, 36)
   
    if spin_result == 0:
        winning_color = "Green"
    elif 1 <= spin_result <= 18:
        winning_color = "Red"
    else:
        winning_color = "Black"
       
    print(f"\nSpinning the wheel...")
    time.sleep(1.5)
    print(f"📌 The ball landed on: {spin_result} ({winning_color})")
   
    # Evaluate winning conditions
    won = False
    if choice == "1" and winning_color == "Red":
        payout = bet * 2
        won = True
    elif choice == "2" and winning_color == "Black":
        payout = bet * 2
        won = True
    elif choice == "3" and winning_color == "Green":
        payout = bet * 35
        won = True
       
    if won:
        balance += payout
        print(f"🎉 Congratulations! You guessed correctly and won £{payout:.2f}!")
    else:
        print("😭 Loose streak! The house wins this round.")
       
    return balance

def main():
    """Main program execution loop."""
    player_balance = 100.00  # Starting cash injection
   
    print("🎲 Welcome to the Python Terminal Casino 🎲")
   
    while player_balance > 0:
        print_divider()
        print(f"Main Menu | Current Balance: £{player_balance:.2f}")
        print("1. Play Slot Machine 🎰")
        print("2. Play Roulette 🎡")
        print("3. Walk Away (Cash Out) 💰")
       
        game_choice = input("What would you like to do? (1-3): ").strip()
       
        if game_choice == "1":
            player_balance = play_slots(player_balance)
        elif game_choice == "2":
            player_balance = play_roulette(player_balance)
        elif game_choice == "3":
            print_divider()
            print(f"💰 Cashing out... You leave with £{player_balance:.2f}!")
            print("Thanks for playing!")
            break
        else:
            print("❌ Invalid choice. Please pick 1, 2, or 3.")
           
        if player_balance <= 0:
            print_divider()
            print("❌ You've run out of money! The house always wins.")
            print("Game Over!")

if __name__ == "__main__":
    main()
