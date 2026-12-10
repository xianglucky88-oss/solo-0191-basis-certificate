"""Compute how basic coordinates respond to a unit entering variable."""
from .columns import column
from .eliminate import linear


def direction(model, basis, j):
    return linear(basis.matrix, column(model.a, j))
