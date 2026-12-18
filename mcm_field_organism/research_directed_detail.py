"""Isolated pre-contact detail acquisition. No conductive feedback yet."""

from dataclasses import dataclass
import math
from typing import Mapping

from .dynamic_substrate_dts1_step import (
    DTS1EdgeParticipation, DTS1StepRates, compute_dts1_closed_prestate_step,
)
from .dynamic_substrate_s1hi_resource_anatomy import (
    DTS1EdgeResource, DTS1NodeCapacity, DTS1ResourceAnatomy,
)
from .neutral_local_field_substrate import _neighbor_matrix
from .research_detail_contact import advance_with_details
from .shared_mcm_field import SharedMCMField

RATES = DTS1StepRates(0.4, 0.3, 0.2)


@dataclass(frozen=True)
class DirectedEdge:
    first: str
    second: str
    forward: float = 0.0
    reverse: float = 0.0
    refractory: float = 0.0

    def __post_init__(self):
        if self.first >= self.second or any(
            not math.isfinite(v) or v < 0
            for v in (self.forward, self.reverse, self.refractory)
        ):
            raise ValueError("Invalid directed edge")


@dataclass(frozen=True)
class DetailState:
    field: SharedMCMField
    edges: tuple[DirectedEdge, ...]

    @classmethod
    def empty(cls, field):
        ids = [n.neuron_id for n in field.layer.neurons]
        rows, cols = _neighbor_matrix(field).nonzero()
        pairs = sorted((ids[i], ids[j]) for i, j in zip(rows, cols) if ids[i] < ids[j])
        return cls(field, tuple(DirectedEdge(*pair) for pair in pairs))

    def anatomy(self):
        return DTS1ResourceAnatomy(
            tuple(DTS1NodeCapacity(n.neuron_id, 1.0) for n in self.field.layer.neurons),
            tuple(DTS1EdgeResource(e.first, e.second, e.forward + e.reverse, e.refractory)
                  for e in self.edges),
        )


def acquire_details(state: DetailState, base, step, config,
                    details: Mapping[str, float]) -> DetailState:
    """Freeze the measurement once and commit both independent prestate maps."""
    measured = dict(details)
    next_field = advance_with_details(state.field, base, step, config, measured)
    return _with_resources(state, step, measured, next_field)


def _with_resources(state, step, measured, next_field):
    field = state.field
    anatomy = state.anatomy()
    z = {n.neuron_id: abs(n.activation) for n in field.layer.neurons}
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
