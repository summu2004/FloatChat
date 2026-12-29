"""Export an atomic inventory of active Parquet generations for diagnostics."""
import json
import os
import tempfile
from pathlib import Path
from database.catalog import active_files
from ingestion.config import config

def main():
    files = active_files()
    root = config.data_root / 'catalog'
    root.mkdir(parents=True, exist_ok=True)
    target = root / 'active_files.json'
    with tempfile.NamedTemporaryFile(mode='w', dir=root, delete=False) as f:
        temp = Path(f.name)
        try:
            json.dump(files, f)
            f.flush()
            os.fsync(f.fileno())
            os.replace(temp, target)
        finally:
            temp.unlink(missing_ok=True)
    print(json.dumps({k: len(v) for k, v in files.items()}))

if __name__ == '__main__':
    main()
