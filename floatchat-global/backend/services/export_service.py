import csv, io
from fastapi.responses import StreamingResponse
from .data_service import query

def export(q):
    result=query(q)
    rows=result['rows']
    def generate():
        if not rows: return
        buffer=io.StringIO()
        writer=csv.DictWriter(buffer,fieldnames=list(rows[0]))
        writer.writeheader()
        yield buffer.getvalue(); buffer.seek(0); buffer.truncate(0)
        for row in rows:
            writer.writerow({k:("'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v) for k,v in row.items()})
            yield buffer.getvalue(); buffer.seek(0); buffer.truncate(0)
    return StreamingResponse(generate(),media_type='text/csv',headers={'Content-Disposition':'attachment; filename=argo.csv','X-Possibly-Truncated':str(result['possibly_truncated']).lower()})
