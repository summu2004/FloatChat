from ai.tools.query_ocean_data import query_ocean_data
from ai.tools.search_floats import search_floats
from ai.tools.analyze_profiles import analyze_profiles
from ai.tools.compare_regions import summarize

def query(q):
    return query_ocean_data(q.model_dump(mode='json',exclude_none=True))
def floats(q):
    return search_floats(q.model_dump(mode='json',exclude_none=True))
def profiles(q):
    return analyze_profiles(q.model_dump(mode='json',exclude_none=True))
def analytics(q):
    return summarize(query(q))
