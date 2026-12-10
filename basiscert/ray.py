"""Construct a nonnegative null-space direction."""
from fractions import Fraction
from .expand import expand


def ray(width, indices, entering, direction):
    return expand(width, indices + (entering,), tuple(-value for value in direction) + (Fraction(1),))
