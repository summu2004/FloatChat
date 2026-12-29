import json
from pathlib import Path
from .tools.compare_regions import summarize

def respond(client, question, result, knowledge=()):
    evidence = dict(result)
    if 'rows' in evidence:
        rows = evidence.pop('rows')
        evidence['summary'] = summarize(result)
        evidence['sample'] = rows[:5]
    prompt = Path(__file__).with_name('prompts').joinpath('scientific_response.txt').read_text()
    return client.complete([{'role':'system','content':prompt},{'role':'user','content':json.dumps({'question':question,'evidence':evidence,'reference_excerpts':list(knowledge)},default=str)}])
