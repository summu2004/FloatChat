import numpy as np

def dbar_to_pascal(pressure):
    return np.asarray(pressure, dtype=float) * 10000

def pascal_to_dbar(pressure):
    return np.asarray(pressure, dtype=float) / 10000
