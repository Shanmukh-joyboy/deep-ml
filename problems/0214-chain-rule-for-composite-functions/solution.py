import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    funcs = {
        'square': (lambda u: u**2,      lambda u: 2*u),
        'sin':    (lambda u: np.sin(u), lambda u: np.cos(u)),
        'exp':    (lambda u: np.exp(u), lambda u: np.exp(u)),
        'log':    (lambda u: np.log(u), lambda u: 1/u),
    }

    value = x
    grad = 1.0

    for name in reversed(functions):
        f, df = funcs[name]
        grad *= df(value)   # derivative at the current input
        value = f(value)    # then move one layer outward

    return float(grad)