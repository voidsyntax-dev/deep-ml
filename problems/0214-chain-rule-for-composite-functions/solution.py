import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    value = float(x)
    deriv = 1.0
    for fn in reversed(functions):
        if fn == "square":
            deriv *= 2 * value
            value = value ** 2
        elif fn == "sin":
            deriv *= np.cos(value)
            value = np.sin(value)
        elif fn == "exp":
            deriv *= np.exp(value)
            value = np.exp(value)
        elif fn == "log":
            deriv *= 1 / value
            value = np.log(value)
    return float(deriv)