import json
from pathlib import Path
from .intent_classifier import validate_intent
from .sql_validator import validate_filters

PROMPTS = Path(__file__).with_name('prompts')

def plan(client, question, history=()):
    messages = [{'role':'system','content':(PROMPTS/'query_planning.txt').read_text()}]
    messages += list(history) + [{'role':'user','content':question}]
    result = json.loads(client.complete(messages, json_mode=True))
    if not isinstance(result, dict) or set(result)-{'intent','filters','second_filters','message'}:
        raise ValueError('Invalid plan')
    intent = validate_intent(result.get('intent'))
    if intent not in {'clarify','explain'}:
        validate_filters(result.get('filters'))
    if intent == 'compare':
        validate_filters(result.get('second_filters'))
    return result
