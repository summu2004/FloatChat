from collections import OrderedDict
from threading import Lock
from uuid import uuid4
from fastapi import HTTPException
from ai.orchestrator import Orchestrator
_sessions = OrderedDict()
_lock = Lock()

def chat(request):
    with _lock:
        if request.session_id:
            entry = _sessions.get(request.session_id)
            if entry is None:
                raise HTTPException(404,'Unknown or expired session')
            sid = request.session_id
        else:
            sid = uuid4().hex
            entry = (Orchestrator(), Lock())
            _sessions[sid] = entry
        _sessions.move_to_end(sid)
        while len(_sessions)>128:
            _sessions.popitem(last=False)
    engine, lock = entry
    with lock:
        return {'session_id':sid, **engine.chat(request.question)}
