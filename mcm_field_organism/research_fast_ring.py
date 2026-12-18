"""Isolated Windows research kernel. Load only the locally built project DLL."""

import ctypes
from pathlib import Path
from types import FunctionType

import numpy as np

from . import research_detail_loop as loop
from .research_detail_contact import _detail_system, _commit
from .research_directed_detail import _with_resources
from .research_directed_flow import FlowStep


def fast_loop():
    path = Path(__file__).resolve().parents[1]/"data/generated/ring08/ring.dll"
    kernel = ctypes.CDLL(str(path)).ring
    array = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    kernel.argtypes = [array]*4 + [ctypes.c_double]
    kernel.restype = None

    def advance(state,base,step,config,details):
        field = state.field
        measured = dict(details)
        m,u,duration = _detail_system(field,base,step,config,measured)
        if m.shape != (4,4) or u.shape != (4,) or len(state.edges)!=4:
            raise ValueError("Four-node ring required")
        nodes = field.layer.neurons
        ids = {n.neuron_id:i for i,n in enumerate(nodes)}
        q = np.zeros((4,4))
        rate = 1/config.response_time_seconds
        for edge in state.edges:
            i,j = ids[edge.first],ids[edge.second]
            q[i,j],q[j,i] = rate*edge.forward,rate*edge.reverse
        h = duration/256
        if h*max(q.sum(axis=1)-m.diagonal()) > .25:
            raise ValueError("Contact too long")
        y = np.zeros(20)
        y[:4] = initial = np.array([n.activation for n in nodes])
        kernel(y,m,u,q,h)
        if not np.isfinite(y).all():
            raise ArithmeticError("Nonfinite ring output")
        residual = y[:4]-initial-y[4:8]
        result = _with_resources(state,step,measured,_commit(field,base,step,y[:4]))
        return FlowStep(result,y[12:16],y[16:],y[8:12],
                        float(max(abs(residual-y[8:12]))),float(abs(sum(residual))))

    # Bind the original functions to a private namespace without monkeypatching.
    scope = dict(vars(loop),advance_directed=advance)
    def bind(fn):
        copy = FunctionType(fn.__code__,scope,fn.__name__,fn.__defaults__)
        copy.__kwdefaults__ = fn.__kwdefaults__
        return copy
    return bind(loop.prepare),bind(loop.receive)
