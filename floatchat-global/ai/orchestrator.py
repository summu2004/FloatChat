from .qwen_client import QwenClient
from .context_manager import ContextManager
from .query_planner import plan
from .response_generator import respond
from .visualization_selector import select_visualization
from .tools.query_ocean_data import query_ocean_data
from .tools.search_floats import search_floats
from .tools.analyze_profiles import analyze_profiles
from .tools.compare_regions import compare_regions

class Orchestrator:
    """Instantiate separately for each user session."""
    def __init__(self, client=None, retriever=None):
        self.client = client or QwenClient()
        self.context = ContextManager()
        self.retriever = retriever
    def chat(self, question):
        if not isinstance(question,str) or not question.strip() or len(question)>8000:
            raise ValueError('Invalid question')
        p = plan(self.client, question, self.context.messages())
        intent = p['intent']
        if intent == 'clarify':
            answer = str(p.get('message') or 'Please specify the desired parameter and region.')
            result = {}
        else:
            handlers = {'query':query_ocean_data,'search_floats':search_floats,'profile':analyze_profiles}
            if intent == 'compare':
                result = compare_regions(p['filters'],p['second_filters'])
            elif intent == 'explain':
                result = {'scope':'No dataset queried'}
            else:
                result = handlers[intent](p['filters'])
            knowledge = self.retriever.search(question) if self.retriever else []
            answer = respond(self.client,question,result,knowledge)
        self.context.add(question,answer)
        return {'answer':answer,'intent':intent,'data':result,'visualization':select_visualization(intent,result.get('rows',[]))}
