import numpy as np
from .profiles import prepare_profile, interpolate_profile

def heat_content(depth, conservative_temperature, top=0, bottom=700, reference=0, density=1025, heat_capacity=3991.86795711963, max_gap=100):
    """Approximate heat content relative to reference CT, J/m²; constant density and cp."""
    if not (0 <= top < bottom and density > 0 and heat_capacity > 0 and max_gap > 0):
        raise ValueError('Invalid integration settings')
    z, t = prepare_profile(depth, conservative_temperature)
    if len(z) < 2 or z[0] > top or z[-1] < bottom:
        raise ValueError('Profile does not span requested layer')
    grid = np.r_[top, z[(z > top) & (z < bottom)], bottom]
    values = interpolate_profile(z, t, grid, max_gap)
    if np.any(~np.isfinite(values)) or np.any(np.diff(grid) > max_gap):
        raise ValueError('Insufficient vertical coverage')
    return float(np.sum(np.diff(grid) * ((values[:-1]+values[1:])/2-reference)) * density * heat_capacity)
