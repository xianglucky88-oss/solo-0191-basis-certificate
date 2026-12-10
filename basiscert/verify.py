"""Route results to independent certificate predicates."""
from .farkas import farkas
from .optimality import optimal
from .unbounded import unbounded


def verify(model, result):
    match result.status:
        case 'optimal':
            return optimal(model, result)
        case 'infeasible':
            return farkas(model, result.dual)
        case 'unbounded':
            return unbounded(model, result.primal, result.ray)
        case _:
            return False
