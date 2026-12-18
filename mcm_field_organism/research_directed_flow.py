"""Isolated directed feedback. Diagnostics follow field.layer.neurons order."""

from dataclasses import dataclass

import numpy as np

from .research_detail_contact import _commit, _detail_system
from .research_directed_detail import DetailState, _with_resources


@dataclass(frozen=True)
class FlowStep:
    state: DetailState
    positive_in: np.ndarray
    net: np.ndarray
    integrated_net: np.ndarray
    local_error: float
    global_error: float


def advance_directed(state, base, step, config, details, *, steps=256):
    """RK4 with frozen pre-contact conductances and stage-local gradients."""
    field = state.field
    measured = dict(details)
    matrix, drive, duration = _detail_system(field, base, step, config, measured)
    ids = {n.neuron_id: i for i, n in enumerate(field.layer.neurons)}
    rate = 1 / config.response_time_seconds
    arcs = [(ids[i], ids[j], rate*q) for e in state.edges
            for i, j, q in ((e.first, e.second, e.forward),
                            (e.second, e.first, e.reverse)) if q]
    if type(steps) is not int or steps < 1:
        raise ValueError("Positive integer subdivision required")
    h = duration / steps
    loss = -matrix.diagonal().copy()
    for i, j, conductance in arcs:
        loss[i] += conductance
    if h * max(loss) > 0.25:
        raise ValueError("Contact too long for this subdivision")

    def rates(z):
        # Ordinary diffusion is already in matrix. Only transport the excess.
        pos = np.maximum(z, 0)
        neg = np.maximum(-z, 0)
        incoming = np.zeros_like(z)
        net = np.zeros_like(z)
        for i, j, c in arcs:
            plus = c * max(pos[i]-pos[j], 0)
            minus = c * max(neg[i]-neg[j], 0)
            incoming[j] += plus
            net[i] -= plus - minus
            net[j] += plus - minus
        ordinary = matrix @ z + drive
        return np.stack((ordinary + net, ordinary, net, incoming))

    initial = np.array([n.activation for n in field.layer.neurons], dtype=float)
    z = initial.copy()
    ordinary = np.zeros_like(z)
    extra = np.zeros_like(z)
    for _ in range(steps):
        a = rates(z)
        b = rates(z + h/2*a[0])
        c = rates(z + h/2*b[0])
        d = rates(z + h*c[0])
        incr = (h/6)*(a + 2*b + 2*c + d)
        z += incr[0]
        ordinary += incr[1]
        extra += incr[2]
    _, _, net, incoming = rates(z)
    result = _with_resources(state, step, measured, _commit(field, base, step, z))
    residual = z - initial - ordinary
    return FlowStep(result, incoming, net, extra,
                    float(max(abs(residual-extra))), float(abs(sum(residual))))
