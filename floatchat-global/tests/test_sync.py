def test_rsync_command(monkeypatch, tmp_path):
    from ingestion.config import config
    from ingestion.downloader import ArgoDownloader
    monkeypatch.setattr(type(config), 'raw_dir', property(lambda self: tmp_path))
    cmd = ArgoDownloader().build_command(dry_run=True)
    assert '--dry-run' in cmd
    assert '--delete' not in cmd
    assert any(x.startswith('--partial-dir=') for x in cmd)
