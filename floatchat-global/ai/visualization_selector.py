from .tools.generate_chart import generate_chart

def select_visualization(intent, rows):
    if not rows:
        return None
    return generate_chart(rows, {'profile':'profile','search_floats':'map'}.get(intent,'scatter'))
