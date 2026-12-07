import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    gr = np.array(gradient)
    magnitude = np.sqrt(sum(gr**2))
    direction = (gr / magnitude).tolist()
    descent_direction = (-1 * gr / magnitude).tolist()
    return {"magnitude": magnitude, "direction": direction, "descent_direction": descent_direction} if magnitude != 0 else {"magnitude": 0, "direction": (gr * 0).tolist(), "descent_direction": (gr * 0).tolist()}