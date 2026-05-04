from datetime import datetime
from models import Player, Category, Tournament, Status

if __name__ == "__main__":
    player1 = Player("Alice", "alice@chess.com", "1990-01-01", False)
    player2 = Player("Bob", "bob@chess.com", "1992-02-02", True, 1500)
    player3 = Player("Charlie", "charlie@chess.com", "1991-03-03", True)
    player4 = Player("Diana", "diana@chess.com", "1993-04-04", False, 1100)

    tournament = Tournament(
        "Spring Chess Open", "in my backyard", 4, 4, 1000, 2000, Category.SENIOR
    )

    tournament.add_player(player1)
    tournament.add_player(player2)
    tournament.add_player(player3)
    tournament.add_player(player4)

    tournament.register_deadline = datetime(2024, 7, 1)

    print(f"Starting tournament '{tournament.name}'...")
    tournament.start()
    while tournament.status != Status.COMPLETED:
        tournament.bulk_results()
        # print(f"Round {tournament.current_round} completed.")
        # tournament.leaderboard()
        tournament.next_round()
