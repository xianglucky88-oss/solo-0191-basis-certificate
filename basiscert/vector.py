"""Exact linear products."""
from fractions import Fraction


def dot(a, b):
    return sum((x*y for x, y in zip(a, b, strict=True)), Fraction(0))


def matvec(a, x):
    return tuple(dot(row, x) for row in a)
