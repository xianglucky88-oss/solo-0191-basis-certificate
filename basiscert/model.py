"""Standard form: maximize c·x subject to Ax=b and x≥0."""
from dataclasses import dataclass
from .rational import rational


@dataclass(frozen=True)
class Model:
    a: tuple
    b: tuple
    c: tuple

    def __post_init__(self):
        a = tuple(tuple(map(rational, row)) for row in self.a)
        b, c = tuple(map(rational, self.b)), tuple(map(rational, self.c))
        if len(a) != len(b) or any(len(row) != len(c) for row in a):
            raise ValueError('inconsistent model dimensions')
        object.__setattr__(self, 'a', a)
        object.__setattr__(self, 'b', b)
        object.__setattr__(self, 'c', c)
