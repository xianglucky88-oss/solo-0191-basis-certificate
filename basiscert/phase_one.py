"""Add one artificial variable per row with the feasible identity basis."""
from .model import Model


def artificial(model):
    n, m = len(model.c), len(model.b)
    a = tuple(row + tuple(int(i == j) for j in range(m)) for i, row in enumerate(model.a))
    return Model(a, model.b, (0,)*n + (-1,)*m), tuple(range(n, n+m))
