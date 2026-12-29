import numpy as np

def conservative_temperature(sa, temperature, pressure):
    import gsw
    return gsw.CT_from_t(sa, temperature, pressure)

def potential_temperature(sa, temperature, pressure, reference_pressure=0):
    import gsw
    return gsw.pt_from_t(sa, temperature, pressure, reference_pressure)

def anomaly(temperature, reference):
    return np.asarray(temperature, dtype=float) - np.asarray(reference, dtype=float)
