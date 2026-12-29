def test_profile_reader(argo_profile):
    from processing.netcdf_reader import NetCDFReader
    assert NetCDFReader.is_profile(argo_profile)
    assert NetCDFReader.get_profile_count(argo_profile) == 1
    assert NetCDFReader.numeric_levels(argo_profile, 'PRES', 0).tolist() == [0,100,200]
