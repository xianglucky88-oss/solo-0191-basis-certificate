"""Run the two phases and emit a certificate in the original coordinates."""
from .allowance import Allowance, Exhausted
from .cleanup import cleanup
from .expand import expand
from .lift_dual import lift
from .normalized import normalize
from .phase_one import artificial
from .restore import restore
from .result import Result
from .simplex import optimize
from .vector import dot


def solve(model, budget=1000):
    allowance = Allowance(budget)
    normal, signs = normalize(model)
    auxiliary, identity = artificial(normal)
    try:
        first, _ = optimize(auxiliary, identity, allowance)
        if dot(first.dual, normal.b) < 0:
            return Result('infeasible', allowance.used, dual=lift(first.dual, range(len(signs)), signs))
        reduced, indices, rows = cleanup(auxiliary, first.indices, len(model.c), allowance)
        second, ray = optimize(restore(reduced, model.c), indices, allowance)
    except Exhausted:
        return Result('budget', allowance.used)
    x = expand(len(model.c), second.indices, second.primal)
    if ray is not None:
        return Result('unbounded', allowance.used, primal=x, ray=ray, basis=second.indices)
    return Result('optimal', allowance.used, primal=x, dual=lift(second.dual, rows, signs),
                  basis=second.indices, objective=dot(model.c, x))
