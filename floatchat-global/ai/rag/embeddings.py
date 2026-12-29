"""Dependency-free sparse lexical vectors, not neural embeddings."""
from collections import Counter
import re

def embed(text):
    return Counter(re.findall(r'[a-z0-9_]+', text.lower()))
