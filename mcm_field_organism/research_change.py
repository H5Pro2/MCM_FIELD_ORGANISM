"""Isolated hint response relative to passive evolution with identical rates."""
from dataclasses import replace
from .research_directed_detail import _with_resources


def response(plan, passive):
    old = {n.neuron_id: n.activation for n in passive.state.field.layer.neurons}
    return {n.neuron_id: n.activation-old[n.neuron_id]
            for n in plan.cue.state.field.layer.neurons}


def focus(state, plan, delta, config):
    score = dict.fromkeys(plan.neighbors, 0.)
    for e in state.edges:
        for i,j,q in ((e.first,e.second,e.forward),(e.second,e.first,e.reverse)):
            if j in score:
                for s in (1,-1):
                    score[j] += q/config.response_time_seconds * max(
                        0., max(s*delta[i],0.)-max(s*delta[j],0.))
    pair = tuple(score[j] for j in plan.neighbors)
    if not plan.phase%2:
        plan = replace(plan,selected=plan.neighbors[int(pair[1]>pair[0])])
    return plan,pair


def acquire(plan, delta, result, values, step):
    # Only the participation calculation sees this ephemeral activation vector.
    state = plan.cue.state
    layer = state.field.layer
    nodes = tuple(replace(n,activation=delta[n.neuron_id]) for n in layer.neurons)
    proxy = replace(state,field=replace(state.field,layer=replace(layer,neurons=nodes)))
    actual = _with_resources(proxy,step,{plan.selected:sum(values)},result.state.field)
    return replace(result,state=actual)
