import pytest

def test_processing_publication(tmp_path, monkeypatch, argo_profile):
    pytest.importorskip('pyarrow')
    pytest.importorskip('gsw')
    from ingestion.config import config
    from processing.core_argo import CoreArgoProcessor
    from processing.data_cleaner import DataCleaner
    from processing.deep_argo import DeepArgoProcessor
    from processing.parquet_writer import ParquetWriter
    from database.catalog import active_files
    import pandas as pd
    from dataclasses import replace
    import processing.parquet_writer as writer_module
    monkeypatch.setattr(writer_module, 'config', replace(config, data_root=tmp_path))
    profiles, core = CoreArgoProcessor().process(argo_profile,'dac/test/5900001/profiles/D5900001_001.nc')
    core = DataCleaner.clean_measurements(DeepArgoProcessor.add_depth(core))
    profiles = DeepArgoProcessor.summarize_profiles(DataCleaner.clean_profiles(profiles),core)
    writer = ParquetWriter()
    for n in (1,2):
        writer.publish('sample.nc',profiles,core,pd.DataFrame(),{'size':n,'modified_ns':n})
    files = active_files(writer.root)
    assert all(len(paths)==1 for paths in files.values())
