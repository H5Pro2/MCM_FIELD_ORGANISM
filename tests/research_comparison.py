"""One externally supplied synthetic history. No sampling or series runner."""

import math
from dataclasses import dataclass

from mcm_field_organism.research_detail_loop import prepare, receive
from tests.test_research_detail_loop import contact
from tests.test_research_directed_detail import D

MODES = ("flow", "positive", "infer", "balanced", "cut")


@dataclass(frozen=True)
class Score:
    source: int
    phase: int
    choice: int
    present: bool
    hit: bool
    remembered: int | None


def compare_one(initial, mode, events, *, absence_possible):
    """Events are (source, target or None, slot). Scores never feed policies."""
    if mode not in MODES:
        raise ValueError(mode)
    state = initial
    ids = {n.position[0]:n.neuron_id for n in state.field.layer.neurons}
    phases = (0,)*4
    memory = [None]*4
    for n,event in enumerate(events):
        source = event[0]
        if source not in (0,2):
            raise ValueError("Invalid source")
        tick = 10*n
        cue = contact(tick,source)
        if mode in ("positive","infer"):
            phase = phases[source]
            choice = phase if phase%2 else (memory[source] or 1)
            counters = list(phases)
            counters[source] = (phase+1)%4
            phases = tuple(counters)
            plan = None
        else:
            plan = prepare(state,phases,*cue,policy=mode)
            phase,phases = plan.phase,plan.phases
            choice, = (i for i in (1,3) if ids[i]==plan.selected)

        # Only the external sampler and scorer see ground truth.
        _,target,slot = event
        if target not in (1,3) and not (target is None and absence_possible):
            raise ValueError("Invalid outcome")
        if slot not in (0,1):
            raise ValueError("Invalid position")
        reads = []
        address = ids[choice]

        def read(key,s):
            if key != address or s != len(reads) or s > 1:
                raise ValueError("Uncommitted read")
            reads.append(s)
            return D if target is not None and key==ids[target] and s==slot else 0.

        base = contact(tick+5)
        if plan is None:
            values = tuple(read(address,s) for s in (0,1))
            if any(values):
                memory[source] = choice
            elif mode=="infer" and not absence_possible:
                memory[source] = 4-choice
        else:
            response,values = receive(plan,*base,read)
            state = response.state
            for step in (plan.cue,response):
                errors = [step.local_error,step.global_error]
                for row in step.state.anatomy().local_ledgers():
                    if not math.isfinite(row.free) or row.free<0:
                        raise ArithmeticError("Capacity")
                    errors.append(row.residual)
                if any(not math.isfinite(e) or abs(e)>1e-12 for e in errors):
                    raise ArithmeticError("Balance")
        if reads != [0,1] or any(values)!=(target==choice):
            raise ValueError("Measurement mismatch")
        yield Score(source,phase,choice,target is not None,any(values),memory[source])
