import csv
import io

def export_data(rows):
    if not rows:
        return ''
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0]))
    writer.writeheader()
    def safe(v):
        return "'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v
    writer.writerows({k:safe(v) for k,v in row.items()} for row in rows)
    return output.getvalue()
