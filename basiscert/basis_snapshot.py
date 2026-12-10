from dataclasses import dataclass
from fractions import Fraction

from .columns import select
from .eliminate import linear
from .transpose import transpose
from .vector import dot, matvec


@dataclass(frozen=True)
class Snapshot:
    """Exact inverse and canonical columns for a full-row-rank basis."""

    indices: tuple
    inverse: tuple
    canonical: tuple
    primal: tuple
    dual: tuple
    reduced: tuple

    @property
    def primal_feasible(self):
        return all(value >= 0 for value in self.primal)

    @property
    def dual_feasible(self):
        return all(value <= 0 for value in self.reduced)


def snapshot(model, indices):
    indices = tuple(indices)
    height = len(model.b)
    if (len(indices) != height or len(set(indices)) != height
            or any(type(j) is not int or not 0 <= j < len(model.c) for j in indices)):
        raise ValueError('basis must designate one distinct column for every row')
    matrix = select(model.a, indices)
    inverse = tuple(linear(transpose(matrix), tuple(Fraction(i == j) for j in range(height)))
                    for i in range(height))
    canonical = tuple(tuple(dot(row, column) for column in transpose(model.a)) for row in inverse)
    dual = tuple(dot(tuple(model.c[j] for j in indices), col) for col in transpose(inverse))
    reduced = tuple(c - dot(dual, col) for c, col in zip(model.c, zip(*model.a) if height else [()] * len(model.c)))
    return Snapshot(indices, inverse, canonical, matvec(inverse, model.b), dual, reduced)
