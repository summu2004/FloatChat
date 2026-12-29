"""Resolve only published Parquet generations; never glob historical generations."""
import json
from pathlib import Path
from ingestion.config import config

TABLES = ('profiles', 'core', 'bgc')

def active_files(root=None):
    root = Path(root or config.data_root / 'processed' / 'sources')
    result = {name: [] for name in TABLES}
    for pointer in sorted(root.glob('*/*/current.json')):
        manifest = json.loads(pointer.read_text())
        generation = manifest['generation']
        if not isinstance(generation, str) or not generation.isalnum():
            raise ValueError(f'Invalid generation: {pointer}')
        for name in TABLES:
            path = pointer.parent / generation / f'{name}.parquet'
            if not path.is_file():
                raise FileNotFoundError(path)
            result[name].append(str(path.resolve()))
    return result
