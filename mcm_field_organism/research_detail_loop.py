"""Synthetic ring only. A committed address precedes both detail reads."""

from dataclasses import dataclass
from math import fsum

from .research_directed_flow import FlowStep, advance_directed
from .shared_mcm_field import _mapped_receptor_contacts


@dataclass(frozen=True)
class Preparation:
    cue: FlowStep
    source: str
    phase: int
    neighbors: tuple[str, str]
    inflow: tuple[float, float]
    selected: str
    phases: tuple[int, ...]


def prepare(state, phases, base, step, config, *, policy="flow"):
    """Local phase counters follow layer order. Controls share the same search."""
    field = state.field
    contacts = _mapped_receptor_contacts(field.docks, base)
    if len(contacts) != 4 or len(phases) != 4:
        raise ValueError("Four base addresses and counters required")
    source, = (key for key, value in contacts.items() if value != 0)
    neurons = field.layer.neurons
    index = {n.neuron_id: i for i,n in enumerate(neurons)}
    adjacent = {j for e in state.edges for i,j in
                ((e.first,e.second),(e.second,e.first)) if i == source}
    left, right = sorted(adjacent, key=lambda key: neurons[index[key]].position)
    cue = advance_directed(state, base, step, config, {})
    flow = tuple(float(cue.positive_in[index[k]]) for k in (left,right))
    counters = list(phases)
    phase = counters[index[source]]
    counters[index[source]] = (phase+1) % 4
    if policy not in ("flow","balanced","cut") or phase not in range(4):
        raise ValueError("Unknown policy or phase")
    if phase % 2:
        selected = left if phase == 1 else right
    elif policy == "balanced":
        selected = left if phase == 0 else right
    else:
        # A disconnected input has the same outcome as an exact tie.
        selected = right if policy == "flow" and flow[1] > flow[0] else left
    return Preparation(cue, source, phase, (left,right), flow, selected, tuple(counters))


def receive(plan, base, step, config, read):
    """One valid summed contrast, including measured zero, at the selected site."""
    state = plan.cue.state
    if len(_mapped_receptor_contacts(state.field.docks, base)) != 4:
        raise ValueError("Incomplete base")
    samples = tuple(read(plan.selected, slot) for slot in (0,1))
    if any(not -1 <= v <= 1 for v in samples):
        raise ValueError("Invalid contrast")
    return advance_directed(state, base, step, config,
                            {plan.selected: fsum(samples)}), samples
