from collections import deque

class ContextManager:
    def __init__(self, max_turns=6):
        self.history = deque(maxlen=max_turns*2)
    def messages(self):
        return list(self.history)
    def add(self, question, answer):
        self.history.extend([{'role':'user','content':question[:8000]}, {'role':'assistant','content':answer[:8000]}])
