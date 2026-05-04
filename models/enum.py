from enum import Enum


class Category(Enum):
    JUNIOR = 0
    SENIOR = 1
    VETERAN = 2


class Status(Enum):
    WAITING_FOR_PLAYER = 0
    IN_PROGRESS = 1
    COMPLETED = 2


class Result(Enum):
    NOT_PLAYED = -1
    WHITE_WIN = 0
    BLACK_WIN = 1
    DRAW = 2
