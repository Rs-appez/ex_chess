import uuid
from datetime import datetime, timedelta
from random import shuffle, choice
from itertools import chain

from . import Category, Player, Result, Status
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .matchTournament import MatchTournament


def update_tournament(func):
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        self.__last_updated = datetime.now()
        return result

    return wrapper


class Tournament:
    def __init__(
        self,
        name: str,
        location: str,
        min_players: int,
        max_players: int,
        min_elo: int,
        max_elo: int,
        category: Category,
        femal_only: bool = False,
    ):
        self.__id: str = str(uuid.uuid4())
        self.__name: str = ""
        self.name = name
        self.__location: str = ""
        self.location = location
        self.__max_players: int = 0
        self.max_players = max_players
        self.__min_players: int = 0
        self.min_players = min_players
        self.__max_elo: int = 0
        self.max_elo = max_elo
        self.__min_elo: int = 0
        self.min_elo = min_elo
        self.__category: Category = Category.JUNIOR
        self.category = category
        self.__femal_only: bool = False
        self.femal_only = femal_only

        self.__status: Status = Status.WAITING_FOR_PLAYER
        self.__current_round: int = 0
        self.__last_updated: datetime = datetime.now()
        self.__players: list["Player"] = []
        self.__register_deadline: datetime = datetime.now() + timedelta(days=7)
        self.__matches: list[list["MatchTournament"]] = []

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string")
        self.__name = value

    @property
    def location(self):
        return self.__location

    @location.setter
    def location(self, value):
        if not isinstance(value, str):
            raise TypeError("Location must be a string")
        self.__location = value

    @property
    def max_players(self):
        return self.__max_players

    @max_players.setter
    def max_players(self, value):
        if not isinstance(value, int):
            raise TypeError("Max players must be an integer")
        if not 0 <= value <= 32:
            raise ValueError("Max players must be between 0 and 32")
        self.__max_players = value

    @property
    def min_players(self):
        return self.__min_players

    @min_players.setter
    def min_players(self, value):
        if not isinstance(value, int):
            raise TypeError("Min players must be an integer")
        if not self.max_players:
            raise ValueError("Max players must be set before min players")
        if not 0 <= value <= self.max_players:
            raise ValueError("Min players must be between 0 and max players")
        self.__min_players = value

    @property
    def max_elo(self):
        return self.__max_elo

    @max_elo.setter
    def max_elo(self, value):
        if not isinstance(value, int):
            raise TypeError("Max elo must be an integer")
        if not 0 <= value <= 3000:
            raise ValueError("Max elo must be between 0 and 3000")
        self.__max_elo = value

    @property
    def min_elo(self):
        return self.__min_elo

    @min_elo.setter
    def min_elo(self, value):
        if not isinstance(value, int):
            raise TypeError("Min elo must be an integer")
        if not self.max_elo:
            raise ValueError("Max elo must be set before min elo")
        if not 0 <= value <= self.max_elo:
            raise ValueError("Min elo must be between 0 and max elo")
        self.__min_elo = value

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self, value):
        if not isinstance(value, Category):
            raise TypeError("Category must be an instance of Category enum")
        self.__category = value

    @property
    def status(self):
        return self.__status

    @property
    def femal_only(self):
        return self.__femal_only

    @femal_only.setter
    def femal_only(self, value):
        if not isinstance(value, bool):
            raise TypeError("Femal only must be a boolean")
        self.__femal_only = value

    @property
    def current_round(self):
        return self.__current_round

    @property
    def register_deadline(self):
        return self.__register_deadline

    @register_deadline.setter
    def register_deadline(self, value):
        if not isinstance(value, datetime):
            raise TypeError("Register deadline must be a datetime object")
        self.__register_deadline = value

    @property
    def last_updated(self):
        return self.__last_updated

    @property
    def players(self):
        return self.__players

    def delete(self):
        if self.status == Status.WAITING_FOR_PLAYER:
            del self
        raise ValueError("Tournament cannot be deleted if it has already started")

    def display(self, player_detailed: bool = False):
        print("-" * 40)
        print(f"Tournament: {self.name}")
        print(f"Location: {self.location}")
        print(f"Number of Players: {len(self.players)}/{self.max_players}")
        print(f"Category: {self.category.name}")
        print(f"Elo Range: {self.min_elo} - {self.max_elo}")
        print(f"Status: {self.status.name}")
        print(
            f"Register Deadline: {self.register_deadline.strftime('%Y-%m-%d %H:%M:%S')}"
        )
        print(f"Current Round: {self.current_round}")
        if player_detailed:
            print("Players:")
            for player in self.players:
                print(f"  - {player.username} (Elo: {player.elo})")
        print("-" * 40)

    def leaderboard(self):
        if self.status == Status.WAITING_FOR_PLAYER:
            raise ValueError(
                "Cannot display leaderboard for a tournament that has not started"
            )

        current_players: list[tuple["Player", float, int, int, int, int]] = [
            (player, *self.__calculate_player_score(player)) for player in self.players
        ]
        for player, score, matches_played, win, loss, draw in sorted(
            current_players,
            key=lambda item: (item[1], item[2]),
            reverse=True,
        ):
            print(
                f"{player.username}: {score} points, {matches_played} matches played ({win} wins, {loss} losses, {draw} draws)"
            )

    def __calculate_player_score(
        self, player: Player
    ) -> tuple[float, int, int, int, int]:
        score = 0
        match_played = 0
        win = 0
        loss = 0
        draw = 0
        for match in chain.from_iterable(self.__matches):
            if match.round > self.current_round:
                break
            if match.white_player == player:
                match_played += 1
                if match.result == Result.WHITE_WIN:
                    score += 1
                    win += 1
                elif match.result == Result.DRAW:
                    score += 0.5
                    draw += 1
                elif match.result == Result.BLACK_WIN:
                    loss += 1
            elif match.black_player == player:
                match_played += 1
                if match.result == Result.BLACK_WIN:
                    score += 1
                    win += 1
                elif match.result == Result.DRAW:
                    score += 0.5
                    draw += 1
                elif match.result == Result.WHITE_WIN:
                    loss += 1
        return (score, match_played, win, loss, draw)

    @update_tournament
    def add_player(self, player: Player):
        if len(self.players) >= self.max_players:
            raise ValueError("Tournament is already full")
        if player.elo < self.min_elo or player.elo > self.max_elo:
            raise ValueError("Player elo is not within the tournament's elo range")
        if self.femal_only and not player.is_female:
            raise ValueError("Tournament is femal only, player must be female")
        if self.status != Status.WAITING_FOR_PLAYER:
            raise ValueError(
                "Cannot add player to a tournament that has already started"
            )
        if self.register_deadline < datetime.now():
            raise ValueError("Cannot add player after the registration deadline")
        if player in self.players:
            raise ValueError("Player is already registered in the tournament")

        match player.age:
            case age if age < 18 and self.category != Category.JUNIOR:
                raise ValueError("Player is too young for this tournament category")
            case age if 18 <= age < 60 and self.category != Category.SENIOR:
                raise ValueError(
                    "Player is not in the age range for this tournament category"
                )
            case age if age >= 60 and self.category != Category.VETERAN:
                raise ValueError("Player is too old for this tournament category")
            case _:
                ...

        self.__players.append(player)

    @update_tournament
    def unregister_player(self, player: Player):
        if self.status != Status.WAITING_FOR_PLAYER:
            raise ValueError(
                "Cannot unregister player from a tournament that has already started"
            )
        if self.register_deadline < datetime.now():
            raise ValueError("Cannot unregister player after the registration deadline")
        if player not in self.players:
            raise ValueError("Player is not registered in the tournament")
        self.__players.remove(player)

    @update_tournament
    def start(self):
        if self.status != Status.WAITING_FOR_PLAYER:
            raise ValueError("Tournament has already started")
        if len(self.players) < self.min_players:
            raise ValueError("Not enough players to start the tournament")
        if self.register_deadline > datetime.now():
            raise ValueError("Cannot start tournament before the registration deadline")

        self.__status = Status.IN_PROGRESS
        self.__matchup_generation()
        self.next_round()

    def __matchup_generation(self):
        from .matchTournament import MatchTournament

        shuffle(self.__players)
        n = len(self.players)
        if n % 2:
            self.players.append(None)
            n += 1
        for i in range((n - 1) * 2):
            round = []
            for j in range(n // 2):
                white_player = (
                    self.players[j] if i % 2 == 0 else self.players[n - 1 - j]
                )
                black_player = (
                    self.players[n - 1 - j] if i % 2 == 0 else self.players[j]
                )
                if white_player and black_player:
                    match = MatchTournament(white_player, black_player, self, i + 1)
                    round.append(match)

            self.__matches.append(round)
            self.__players = [self.players[0]] + [self.players[-1]] + self.players[1:-1]

    @update_tournament
    def next_round(self):
        if self.status != Status.IN_PROGRESS:
            raise ValueError("Tournament is not in progress")

        self.__current_round += 1
        if self.current_round > len(self.__matches):
            self.__status = Status.COMPLETED
            print("Tournament completed!")
            self.leaderboard()

        else:
            self.display_matches()

    def display_matches(self):
        if self.status == Status.WAITING_FOR_PLAYER:
            raise ValueError(
                "Cannot display matches for a tournament that has not started"
            )
        for match in self.__matches[self.current_round - 1]:
            print(
                f"{match.white_player.username} vs {match.black_player.username} - Result: {match.result.name}"
            )

    @update_tournament
    def set_match_result(self, player1: Player, player2: Player, result: Result):
        if self.status != Status.IN_PROGRESS:
            raise ValueError("Tournament is not in progress")
        for match in self.__matches[self.current_round - 1]:
            if (match.white_player == player1 and match.black_player == player2) or (
                match.white_player == player2 and match.black_player == player1
            ):
                match.set_result(result)
                return
        raise ValueError("Match not found between the specified players")

    @update_tournament
    def bulk_results(self):
        if self.status != Status.IN_PROGRESS:
            raise ValueError("Tournament is not in progress")
        for match in self.__matches[self.current_round - 1]:
            if match.result == Result.NOT_PLAYED:
                match.set_result(
                    choice([Result.WHITE_WIN, Result.BLACK_WIN, Result.DRAW])
                )
