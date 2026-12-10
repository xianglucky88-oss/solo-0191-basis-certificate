"""Remove a certified redundant row from the working problem."""
from .model import Model


def remove(values, index):
    return values[:index] + values[index+1:]


def delete(model, i):
    return Model(remove(model.a, i), remove(model.b, i), model.c)
