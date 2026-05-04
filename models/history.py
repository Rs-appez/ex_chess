from . import Status, Tournament


class History:
    def __init__(self):
        self.__tournaments: list[Tournament] = []

    @property
    def tournaments(self):
        return self.__tournaments

    def add_tournament(self, tournament: Tournament):
        self.__tournaments.append(tournament)

    def display_current_tournaments(self, nb: int = 10):
        for tournament in self.__get_current_tournaments(nb):
            tournament.display()

    def __get_current_tournaments(self, nb: int = 10):
        tournaments = [t for t in self.__tournaments if t.status != Status.COMPLETED]
        tournaments.sort(key=lambda t: t.last_updated, reverse=True)
        for i in range(nb):
            if i < len(tournaments):
                yield tournaments[i]
