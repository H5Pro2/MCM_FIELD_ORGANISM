"""Isolated ring selection using pre-contact conductances and final gradients."""
from dataclasses import replace


def symmetric(state, plan, config):
    z = {n.neuron_id: n.activation for n in plan.cue.state.field.layer.neurons}
    rate = 1 / config.response_time_seconds
    minus = dict.fromkeys(plan.neighbors, 0.)
    for edge in state.edges:
        a, b = edge.first, edge.second
        for i, j, q in ((a, b, edge.forward), (b, a, edge.reverse)):
            if j in minus:
                minus[j] += rate*q*max(0., max(-z[i], 0.)-max(-z[j], 0.))
    scores = tuple(p+minus[j] for j, p in zip(plan.neighbors, plan.inflow))
    if plan.phase % 2:
        return plan, scores
    return replace(plan, selected=plan.neighbors[int(scores[1] > scores[0])]), scores
