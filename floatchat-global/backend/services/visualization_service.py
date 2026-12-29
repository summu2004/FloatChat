from ai.tools.generate_chart import generate_chart
from .data_service import query

def visualize(q,kind):
    result=query(q)
    return {**generate_chart(result['rows'],kind),'query_possibly_truncated':result['possibly_truncated']}
