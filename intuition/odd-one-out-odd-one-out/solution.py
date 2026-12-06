import numpy as np

def oddness(value, readings):
    n = len(readings)
    mu = sum(readings) / n
    ss = sum((x - mu) ** 2 for x in readings) / n
    return (value - mu) / (max(readings) - min(readings)) * 20
