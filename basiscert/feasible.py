"""Check a primal point against the original rows."""
from .vector import matvec


def feasible(model, x):
    return len(x) == len(model.c) and all(value >= 0 for value in x) and matvec(model.a, x) == model.b
