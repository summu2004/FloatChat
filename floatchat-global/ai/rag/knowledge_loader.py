from pathlib import Path

def load_knowledge(root):
    for path in sorted(Path(root).rglob('*')):
        if path.is_file() and not path.is_symlink() and path.suffix in {'.md','.txt'} and path.stat().st_size <= 1000000:
            text = path.read_text(encoding='utf-8', errors='replace')
            for i in range(0,len(text),2000):
                yield {'source':str(path.relative_to(root)), 'text':text[i:i+2000]}
