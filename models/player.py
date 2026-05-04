from datetime import datetime


class Player:
    def __init__(
        self,
        username: str,
        email: str,
        birthdate: str,
        has_Y_chromosome: bool | None,
        elo: int = 1200,
    ):

        self.__username: str = ""
        self.username = username
        self.__email: str = ""
        self.email = email
        self.__gender: bool | None = has_Y_chromosome
        self.__elo: int = -1
        self.elo = elo
        self.__birthdate: str = ""
        self.birthdate = birthdate

    @property
    def username(self) -> str:
        return self.__username

    @username.setter
    def username(self, value):
        if not value:
            raise ValueError("Username cannot be empty.")
        self.__username = value

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if not value:
            raise ValueError("Email cannot be empty.")
        self.__email = value

    @property
    def is_male(self):
        return self.__gender

    @property
    def is_female(self):
        return self.__gender is False

    @property
    def elo(self):
        return self.__elo

    @elo.setter
    def elo(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Elo must be a non-negative integer.")
        if value > 3000:
            raise ValueError("Elo cannot exceed 3000.")
        self.__elo = value

    @property
    def birthdate(self):
        return self.__birthdate

    @birthdate.setter
    def birthdate(self, value):
        if not value:
            raise ValueError("Birthdate cannot be empty.")
        self.__birthdate = value

    @property
    def age(self):

        today = datetime.today()
        birthdate = datetime.strptime(self.birthdate, "%Y-%m-%d")
        age = (
            today.year
            - birthdate.year
            - ((today.month, today.day) < (birthdate.month, birthdate.day))
        )
        return age
