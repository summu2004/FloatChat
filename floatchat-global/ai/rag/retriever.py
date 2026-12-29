from .embeddings import embed
from .knowledge_loader import load_knowledge
import math

class Retriever:
    def __init__(self, root):
        self.documents = [(d,embed(d['text'])) for d in load_knowledge(root)]
    def search(self, question, limit=4):
        q = embed(question)
        def score(v):
            return sum(q[k]*v[k] for k in q)/max(1,math.sqrt(sum(x*x for x in q.values())*sum(x*x for x in v.values())))
        ranked = sorted(((score(v),i,d) for i,(d,v) in enumerate(self.documents)),key=lambda x:-x[0])
        return [d for s,i,d in ranked[:limit] if s>0]
