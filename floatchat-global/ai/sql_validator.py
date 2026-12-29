"""Validate structured input, never accept model-authored SQL."""
from datetime import date
import math
import re

FIELDS = {'parameter', 'start', 'end', 'south', 'north', 'west', 'east', 'min_pressure', 'max_pressure', 'limit'}

def validate_filters(filters):
    if not isinstance(filters, dict) or set(filters) - FIELDS:
        raise ValueError('Unexpected query fields')
    result = dict(filters)
    if not isinstance(result.get('parameter'), str) or not re.fullmatch(r'[A-Z][A-Z0-9_]{0,63}', result['parameter']):
        raise ValueError('Invalid parameter')
    for key in ('start', 'end'):
        if result.get(key) is not None:
            result[key] = date.fromisoformat(result[key])
    for key in FIELDS - {'parameter','start','end','limit'}:
        if key in result and (type(result[key]) not in (int,float) or not math.isfinite(result[key])):
            raise ValueError('Invalid numeric filter')
    limit = result.get('limit', 1000)
    if type(limit) is not int or not 1 <= limit <= 10000:
        raise ValueError('Limit must be 1–10000')
    result['limit'] = limit
    return result
