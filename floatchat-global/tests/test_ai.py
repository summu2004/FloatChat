import pytest
from ai.sql_validator import validate_filters
from ai.sql_generator import build_query

def test_valid_plan():
    assert build_query({'parameter':'TEMP','limit':20}).limit == 20

@pytest.mark.parametrize('filters',[{'parameter':'TEMP','sql':'SELECT 1'},{'parameter':'TEMP','limit':True},{'parameter':'TEMP','south':float('nan')}])
def test_reject_unsafe_plan(filters):
    with pytest.raises(ValueError):
        validate_filters(filters)
