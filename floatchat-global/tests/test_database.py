import pytest
from database.query_builder import OceanQuery

def test_dateline():
    sql,args = OceanQuery('TEMP',west=170,east=-170).build()
    assert 'longitude >= ? OR' in sql
    assert args[-3:-1] == [170,-170]

@pytest.mark.parametrize('kwargs',[{'limit':0},{'south':91},{'parameter':'TEMP; DROP TABLE x'}])
def test_invalid_query(kwargs):
    with pytest.raises(ValueError):
        OceanQuery(**({'parameter':'TEMP'} | kwargs)).build()
