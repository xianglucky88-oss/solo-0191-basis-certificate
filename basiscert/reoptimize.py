from .allowance import Allowance, Exhausted
from .basis_snapshot import snapshot
from .expand import expand
from .nonbasic import nonbasic
from .replace import replace
from .result import Result
from .simplex import optimize
from .solve import solve
from .vector import dot


def _optimal(model, basis, pivots):
    primal = expand(len(model.c), basis.indices, basis.primal)
    return Result('optimal', pivots, primal=primal, dual=basis.dual,
                  basis=basis.indices, objective=dot(model.c, primal))


def _dual_pivot(model, basis):
    infeasible = (i for i, value in enumerate(basis.primal) if value < 0)
    row = min(infeasible, key=basis.indices.__getitem__)
    coefficients = basis.canonical[row]
    options = ((basis.reduced[j] / coefficients[j], j)
               for j in nonbasic(len(model.c), basis.indices) if coefficients[j] < 0)
    return row, min(options, default=(0, None))[1]


def reoptimize(model, indices, budget=1000):
    """Use primal or dual simplex from the supplied basis, else run phase one."""
    allowance = Allowance(budget)
    try:
        basis = snapshot(model, indices)
    except ArithmeticError:
        return solve(model, budget)
    if not basis.primal_feasible and not basis.dual_feasible:
        return solve(model, budget)
    try:
        if basis.primal_feasible and not basis.dual_feasible:
            primal_basis, ray = optimize(model, basis.indices, allowance)
            if ray is not None:
                return Result('unbounded', allowance.used, ray=ray, basis=primal_basis.indices,
                              primal=expand(len(model.c), primal_basis.indices, primal_basis.primal))
            return _optimal(model, primal_basis, allowance.used)
        while not basis.primal_feasible:
            row, column = _dual_pivot(model, basis)
            if column is None:
                return Result('infeasible', allowance.used, dual=basis.inverse[row])
            allowance.pivot()
            basis = snapshot(model, replace(basis.indices, row, column))
        return _optimal(model, basis, allowance.used)
    except Exhausted:
        return Result('budget', allowance.used)
