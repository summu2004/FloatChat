INTENTS = {'query', 'search_floats', 'compare', 'profile', 'clarify', 'explain'}

def validate_intent(value):
    if value not in INTENTS:
        raise ValueError('Unsupported intent')
    return value
