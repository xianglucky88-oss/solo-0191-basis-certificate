"""Remove auxiliary columns and restore the caller's objective."""
from .model import Model


def restore(model, objective):
    return Model(tuple(row[:len(objective)] for row in model.a), model.b, objective)
