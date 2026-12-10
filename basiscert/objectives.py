"""Build an alternate objective over an unchanged feasible region."""
from .model import Model


def objective(model, c):
    c = tuple(c)
    if len(c) != len(model.c):
        raise ValueError('objective width changed')
    return Model(model.a, model.b, c)
