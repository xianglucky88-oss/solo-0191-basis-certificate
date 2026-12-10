"""Count basis changes across both solve phases and artificial cleanup."""
from dataclasses import dataclass


class Exhausted(RuntimeError):
    pass


@dataclass
class Allowance:
    maximum: int
    used: int = 0

    def __post_init__(self):
        if type(self.maximum) is not int or self.maximum < 0:
            raise ValueError('pivot budget must be a nonnegative integer')

    def pivot(self):
        if self.used == self.maximum:
            raise Exhausted
        self.used += 1
