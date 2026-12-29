import os
import json
import urllib.request

class QwenClient:
    def __init__(self, base_url=None, model=None, api_key=None):
        self.url = (base_url or os.environ['QWEN_BASE_URL']).rstrip('/') + '/chat/completions'
        self.model = model or os.environ['QWEN_MODEL']
        self.key = api_key or os.getenv('QWEN_API_KEY', '')

    def complete(self, messages, json_mode=False):
        payload = dict(model=self.model, messages=messages, temperature=0, max_tokens=1800)
        if json_mode:
            payload['response_format'] = {'type': 'json_object'}
        headers = {'Content-Type': 'application/json'}
        if self.key:
            headers['Authorization'] = 'Bearer ' + self.key
        request = urllib.request.Request(self.url, json.dumps(payload).encode(), headers)
        with urllib.request.urlopen(request, timeout=90) as response:
            result = json.load(response)
        return result['choices'][0]['message']['content']
