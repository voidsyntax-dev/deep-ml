import math

def compute_partial_derivatives(func_name, point):
    if func_name == 'poly2d':
        x, y = point
        return (2 * x * y + y ** 2, x ** 2 + 2 * x * y)
    if func_name == 'exp_sum':
        x, y = point
        e = math.exp(x + y)
        return (e, e)
    if func_name == 'product_sin':
        x, y = point
        return (math.sin(y), x * math.cos(y))
    if func_name == 'poly3d':
        x, y, z = point
        return (2 * x * y, x ** 2 + z ** 2, 2 * y * z)
    if func_name == 'squared_error':
        x, y = point
        d = x - y
        return (2 * d, -2 * d)
    raise ValueError(f"Unknown function: {func_name}")