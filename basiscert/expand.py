"""Expand a vector supported on basic coordinates."""
from fractions import Fraction


def expand(width, indices, values):
    vector = [Fraction(0)] * width
    for i, value in zip(indices, values, strict=True):
        vector[i] = value
    return tuple(vector)
