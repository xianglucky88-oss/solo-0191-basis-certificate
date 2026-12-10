"""Flip negative right hand sides, recording the dual mapping."""
from .model import Model


def normalize(model):
    signs = tuple(-1 if value < 0 else 1 for value in model.b)
    return Model(tuple(tuple(sign*x for x in row) for row, sign in zip(model.a, signs)),
                 tuple(sign*x for x, sign in zip(model.b, signs)), model.c), signs
