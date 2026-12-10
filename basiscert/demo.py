from .advanced_demo import (
    dual_pivot,
    warm_farkas,
    warm_objective,
    rational_stability,
)
from fractions import Fraction
from .model import Model
from .objectives import objective
from .solve import solve
from .verify import verify


def optimal():
    model = Model(((2, 1, 0), (1, 0, 1)), (5, 3), (1, 0, 0))
    result = solve(model)
    assert result.status == 'optimal' and result.objective == Fraction(5,2) and verify(model,result)


def infeasible():
    model = Model(((1,),(1,)), (1,2), (1,))
    result = solve(model)
    assert result.status == 'infeasible' and verify(model,result)


def unbounded():
    model = Model(((1,-1),),(1,),(1,0))
    result = solve(model)
    assert result.status == 'unbounded' and verify(model,result)


def degenerate():
    model = Model(((-1,-1,0),(2,2,0),(0,0,1)),(-1,2,0),(2,3,0))
    result = solve(model)
    assert result.status == 'optimal' and result.primal == (0,1,0) and verify(model,result)


def costs():
    model = Model(((1,1),),(1,),(2,3))
    assert solve(model, budget=0).status == 'budget'
    for variant, expected in ((model, 3),(objective(model,(4,0)),4)):
        result = solve(variant)
        assert result.objective == expected and verify(variant,result)


def geometry():
    for model in (Model(((),),(0,),()), Model((),(),(0,-1)), Model((),(),())):
        result = solve(model)
        assert result.status == 'optimal' and result.objective == 0 and verify(model,result)
    model = Model(((),), (-2,), ())
    assert solve(model).status == 'infeasible' and verify(model,solve(model))


WORKFLOWS = {
    'dual_pivot': dual_pivot,
    'warm_farkas': warm_farkas,
    'warm_objective': warm_objective,
    'rational_stability': rational_stability,

    'optimal': optimal,
    'infeasible': infeasible,
    'unbounded': unbounded,
    'degenerate': degenerate,
    'costs': costs,
    'geometry': geometry,
}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workflow', choices=tuple(WORKFLOWS) + ('all',))
    args = parser.parse_args()
    selected = WORKFLOWS if args.workflow == 'all' else (args.workflow,)
    for name in selected:
        WORKFLOWS[name]()
        print(f'OK {name}')


if __name__ == '__main__':
    main()
