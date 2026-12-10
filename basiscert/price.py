"""Check the column inequalities of a dual vector."""
from .columns import column
from .vector import dot


def prices(model, y, bounds):
    return len(y) == len(model.b) and all(dot(column(model.a,j), y) >= value for j, value in enumerate(bounds))
