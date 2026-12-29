from .query_ocean_data import query_ocean_data
from statistics import mean

def summarize(result):
    values = [r['value'] for r in result['rows'] if r.get('value') is not None]
    return {'count':len(values), 'mean':mean(values) if values else None, 'min':min(values) if values else None, 'max':max(values) if values else None, 'possibly_truncated':result['possibly_truncated'], 'scope':'returned observations only'}

def compare_regions(first, second):
    if first['parameter'] != second['parameter']:
        raise ValueError('Comparison requires matching parameters')
    return {'first':summarize(query_ocean_data(first)), 'second':summarize(query_ocean_data(second))}
