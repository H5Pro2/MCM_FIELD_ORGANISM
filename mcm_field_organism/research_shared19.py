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


from .neutral_local_field_substrate import _step_duration, _neighbor_matrix
import math


from .dynamic_substrate_dts1_step import (
    DTS1EdgeParticipation, compute_dts1_closed_prestate_step,
)

from .research_directed_detail import DirectedEdge, DetailState, RATES

def _delta_resources(state, step, measured, next_field, delta):
    field = state.field
    anatomy = state.anatomy()
    z = {n.neuron_id: abs(delta[n.neuron_id]) for n in field.layer.neurons}
    neighbors = {key: [] for key in z}
    for e in state.edges:
        neighbors[e.first].append(e.second)
        neighbors[e.second].append(e.first)
    means = {j: math.fsum(z[i] for i in ns) / len(ns)
             for j, ns in neighbors.items() if ns}

    def weight(i, j):
        return max(0.0, z[i] - means[j]) * abs(measured.get(j, 0.0))

    weights = {(e.first, e.second): (weight(e.first, e.second), weight(e.second, e.first))
               for e in state.edges}
    # DTS-1 doubles participation and charges half to each endpoint.
    shares = tuple(DTS1EdgeParticipation(*e.edge, sum(weights[e.edge]) / 2)
                   for e in anatomy.edge_resources)
    result = compute_dts1_closed_prestate_step(anatomy, shares, step.elapsed_seconds, RATES)
    survive = math.exp(-RATES.turnover_rate * step.elapsed_seconds)
    old = {(e.first, e.second): e for e in state.edges}
    updated = []
    for edge, transfer in zip(result.next_anatomy.edge_resources,
                              result.edge_transfers, strict=True):
        e = old[edge.edge]
        a, b = weights[edge.edge]
        scale = transfer.engagement / (a + b) if a + b else 0.0
        updated.append(DirectedEdge(*edge.edge, survive * e.forward + scale * a,
                                    survive * e.reverse + scale * b, edge.refractory))
    return DetailState(next_field, tuple(updated))



def measured_loop(times, improved, shared):
    lean_passive = lean_detail = improved
    pending = []
    mapped = []

    def contacts(docks,base):
        values = timed("matrix",loop._mapped_receptor_contacts,docks,base)
        if shared:
            if mapped:
                raise ValueError("Unconsumed contact")
            mapped.append((docks,base,values))
        return values

    def system(field,base,step,config,measured):
        if not shared:
            return _detail_system(field,base,step,config,measured)
        docks,distribution,values = mapped.pop()
        if docks is not field.docks or distribution is not base or len(values)!=4:
            raise ValueError("Contact changed")
        duration = _step_duration(base,step)
        a = _neighbor_matrix(field)
        rate = 1/config.response_time_seconds
        mat = rate*a
        u = np.zeros(4)
        for k,node in enumerate(field.layer.neurons):
            key = node.neuron_id
            mat[k,k] -= rate*float(np.sum(a[k]))
            mat[k,k] -= rate
            u[k] += rate*values[key]
            if key in measured:
                mat[k,k] -= rate
                u[k] += rate*measured[key]
        return mat,u,duration

    def timed(key, fn, *args):
        t = clock()
        value = fn(*args)
        times[key] += clock()-t
        return value

    def resources(state,step,measured,field):
        return timed("resources",_with_resources,state,step,measured,field)

    acquire = FunctionType(change.acquire.__code__,
                           dict(vars(change),_with_resources=resources))
    if improved and shared:
        def acquire(plan,delta,result,values,step):
            actual = timed("resources",_delta_resources,plan.cue.state,step,
                           {plan.selected:sum(values)},result.state.field,delta)
            return replace(result,state=actual)
    path = Path(__file__).resolve().parents[1]/"data/generated/ring08/ring.dll"
    kernel = ctypes.CDLL(str(path)).ring
    array = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    kernel.argtypes = [array]*4 + [ctypes.c_double]
    kernel.restype = None

    def advance(state,base,step,config,details,passive=False):
        field = state.field
        measured = dict(details)
        m,u,duration = timed("matrix",system,field,base,step,config,measured)
        t = clock()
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
        if improved and shared and not measured:
            if pending:
                raise ValueError("Prior hint still open")
            pending.append((state,m,q,h,initial))
        times['arrays'] += clock()-t
        return integrate(state,base,step,measured,passive,nodes,y,m,u,q,h,initial)

    def integrate(state,base,step,measured,passive,nodes,y,m,u,q,h,initial):
        field = state.field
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
    scope = dict(vars(loop),advance_directed=advance,_mapped_receptor_contacts=contacts)
    def bind(fn):
        copy = FunctionType(fn.__code__,scope,fn.__name__,fn.__defaults__)
        copy.__kwdefaults__ = fn.__kwdefaults__
        return copy
    def passive_response(state,plan,*args):
        if shared:
            t = clock()
            prior,m,q,h,initial = pending.pop()
            if state is not prior or args:
                raise ValueError("Passive twin requires the same hint")
            y = np.zeros(20)
            y[:4] = initial
            u = np.zeros(4)
            times['arrays'] += clock()-t
            p = integrate(state,None,None,{},True,state.field.layer.neurons,y,m,u,q,h,initial)
        else:
            p = advance(state,*args,{},True)
        if lean_passive:
            old,local,glob = p
            t = clock()
            delta = {n.neuron_id:n.activation-old[n.neuron_id]
                     for n in plan.cue.state.field.layer.neurons}
            times["arrays"] += clock()-t
            return delta,old,local,glob
        old = {n.neuron_id:n.activation for n in p.state.field.layer.neurons}
        return change.response(plan,p),old,p.local_error,p.global_error

    return bind(loop.prepare),bind(loop.receive),passive_response,acquire
