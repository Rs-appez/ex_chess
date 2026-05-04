import uuid
from . import Player, Tournament, Result


class MatchTournament:
    def __init__(
        self,
        white_player: "Player",
        black_player: "Player",
        tournament: "Tournament",
        round: int,
    ):
        self.__id = str(uuid.uuid4())
        self.__tournament: "Tournament" = tournament
        self.__white_player = white_player
        self.__balck_player = black_player
        self.__round = round
        self.__result = Result.NOT_PLAYED

    @property
    def id(self):
        return self.__id

    @property
    def tounament_id(self):
        return self.__tournament.id

    @property
    def round(self):
        return self.__round

    @property
    def result(self):
        return self.__result

    @property
    def white_player(self):
        return self.__white_player

    @property
    def black_player(self):
        return self.__balck_player

    def set_result(self, result: Result):
        if self.__tournament.current_round != self.__round:
            raise ValueError(
                "Cannot set result for a match that is not in the current round."
            )
        if self.__result != Result.NOT_PLAYED:
            raise ValueError("Result has already been set.")
        if result not in [Result.WHITE_WIN, Result.BLACK_WIN, Result.DRAW]:
            raise ValueError("Invalid result.")
        self.__result = result
