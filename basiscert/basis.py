"""Solve for current basic primal and dual values."""
from dataclasses import dataclass
from .columns import select
from .eliminate import linear
from .transpose import transpose


@dataclass(frozen=True)
class Basis:
    indices: tuple
    matrix: tuple
    primal: tuple
    dual: tuple


def inspect(model, indices):
    matrix = select(model.a, indices)
    primal = linear(matrix, model.b)
    dual = linear(transpose(matrix), tuple(model.c[j] for j in indices))
    if any(x < 0 for x in primal):
        raise ArithmeticError('basis is not primal feasible')
    return Basis(indices, matrix, primal, dual)
