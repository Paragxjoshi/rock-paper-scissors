import random

class RPSGame:
    def __init__(self):
        self.player_name = "Player"
        self.player_wins = self.computer_wins = self.ties = 0
        self.current_streak = self.best_streak = 0
        self.streaks = set()

    def get_player_choice(self):
        while True:
            choice = input("Enter R (Rock), P (Paper), S (Scissors), or Q (Quit): ").upper()
            if choice in ['R', 'P', 'S', 'Q']:
                return choice
            print("Invalid input. Try again.")

    def get_computer_choice(self):
        return random.choice(['R', 'P', 'S'])

    def determine_winner(self, player, computer):
        if player == computer:
            return "tie"
        wins = {('R', 'S'), ('S', 'P'), ('P', 'R')}
        return "player" if (player, computer) in wins else "computer"

    def update_streak(self, result):
        if result == "player":
            self.current_streak += 1
            self.best_streak = max(self.best_streak, self.current_streak)
        elif result == "computer":
            self.current_streak = min(self.current_streak - 1, 0)
        else:
            self.current_streak = 0
        self.streaks.add(self.current_streak)

    def display_score(self):
        print(f"Score - You: {self.player_wins}, Computer: {self.computer_wins}, Ties: {self.ties}")
        print(f"Current streak: {self.current_streak}, Best streak: {self.best_streak}")
        print(f"All streaks this session: {sorted(self.streaks)}")

    def run_game(self):
        print("Welcome to Rock, Paper, Scissors!")
        self.player_name = input("What's your name? ").strip() or "Player"
        while True:
            player = self.get_player_choice()
            if player == 'Q':
                break
            computer = self.get_computer_choice()
            print(f"You chose: {player}, Computer chose: {computer}")
            result = self.determine_winner(player, computer)
            if result == "player":
                print("You win!")
                self.player_wins += 1
            elif result == "computer":
                print("Computer wins!")
                self.computer_wins += 1
            else:
                print("It's a tie!")
                self.ties += 1
            self.update_streak(result)
            self.display_score()
        print("Thanks for playing!")

if __name__ == "__main__":
    game = RPSGame()
