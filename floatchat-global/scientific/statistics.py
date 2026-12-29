import numpy as np

def summarize(values):
    v = np.asarray(values, float).ravel()
    v = v[np.isfinite(v)]
    if not len(v):
        return dict(count=0, mean=None, median=None, std=None, min=None, max=None)
    return dict(count=len(v), mean=float(v.mean()), median=float(np.median(v)), std=float(v.std(ddof=1)) if len(v)>1 else None, min=float(v.min()), max=float(v.max()))
