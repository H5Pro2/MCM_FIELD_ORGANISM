"""Instrumented isolated paths with unchanged RK4."""

from dataclasses import replace
from time import perf_counter as clock
from . import research_change as change
import ctypes
from pathlib import Path
from types import FunctionType

import numpy as np

from . import research_detail_loop as loop
from .research_detail_contact import _detail_system, _commit
from .research_directed_detail import _with_resources
from .research_directed_flow import FlowStep


def measured_loop(times, lean_passive, lean_detail):
    def timed(key, fn, *args):
        t = clock()
        value = fn(*args)
        times[key] += clock()-t
        return value

    def resources(state,step,measured,field):
        return timed("resources",_with_resources,state,step,measured,field)

    acquire = FunctionType(change.acquire.__code__,
                           dict(vars(change),_with_resources=resources))
    path = Path(__file__).resolve().parents[1]/"data/generated/ring08/ring.dll"
    kernel = ctypes.CDLL(str(path)).ring
    array = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    kernel.argtypes = [array]*4 + [ctypes.c_double]
    kernel.restype = None

    def advance(state,base,step,config,details,passive=False):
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
        timed("kernel",kernel,y,m,u,q,h)
        if not np.isfinite(y).all():
            raise ArithmeticError("Nonfinite ring output")
        residual = y[:4]-initial-y[4:8]
        if passive and lean_passive:
            return ({n.neuron_id:float(v) for n,v in zip(nodes,y[:4])},
                    float(max(abs(residual-y[8:12]))),float(abs(sum(residual))))
        committed = timed("commit",_commit,field,base,step,y[:4])
        # Only the committed field is consumed by change.acquire.
        result = (replace(state,field=committed) if lean_detail and measured
                  else resources(state,step,measured,committed))
        return FlowStep(result,y[12:16],y[16:],y[8:12],
                        float(max(abs(residual-y[8:12]))),float(abs(sum(residual))))

    # Bind the original functions to a private namespace without monkeypatching.
    scope = dict(vars(loop),advance_directed=advance)
    def bind(fn):
        copy = FunctionType(fn.__code__,scope,fn.__name__,fn.__defaults__)
        copy.__kwdefaults__ = fn.__kwdefaults__
        return copy
    def passive_response(state,plan,base,step,config):
        p = advance(state,base,step,config,{},True)
        if lean_passive:
            old,local,glob = p
            delta = {n.neuron_id:n.activation-old[n.neuron_id]
                     for n in plan.cue.state.field.layer.neurons}
            return delta,old,local,glob
        old = {n.neuron_id:n.activation for n in p.state.field.layer.neurons}
        return change.response(plan,p),old,p.local_error,p.global_error

    return bind(loop.prepare),bind(loop.receive),passive_response,acquire
