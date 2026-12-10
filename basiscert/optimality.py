"""Check weak-duality equality and both feasibility conditions."""
from .feasible import feasible
from .price import prices
from .vector import dot


def optimal(model, result):
    return (feasible(model, result.primal) and prices(model, result.dual, model.c) and
            dot(model.c,result.primal) == result.objective == dot(model.b,result.dual))
