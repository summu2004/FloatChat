from collections import OrderedDict
from threading import Lock
from time import monotonic
class TTLCache:
    def __init__(self, capacity=128, ttl=60):
        self.capacity, self.ttl = capacity, ttl
        self.items, self.lock = OrderedDict(), Lock()
    def get(self,key):
        with self.lock:
            item = self.items.get(key)
            if item and item[0]>monotonic():
                self.items.move_to_end(key)
                return item[1]
            self.items.pop(key,None)
    def put(self,key,value):
        with self.lock:
            self.items[key]=(monotonic()+self.ttl,value)
            self.items.move_to_end(key)
            while len(self.items)>self.capacity: self.items.popitem(last=False)
