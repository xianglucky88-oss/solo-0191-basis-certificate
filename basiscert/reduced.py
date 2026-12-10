"""Price an entering column against the current row multipliers."""
from .columns import column
from .vector import dot


def reduced(model, dual, j):
    return model.c[j] - dot(dual, column(model.a, j))
