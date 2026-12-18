"""Isolated neutral-field experiment. Details are sparse, per-step contacts."""

import math
from collections.abc import Mapping

import numpy as np

from .field_step_time import MCMFieldStepTime
from .mcm_neuron_layer import MCMNeuronOutput
from .neutral_local_field_substrate import (
    NeutralLocalFieldSubstrateConfig,
    _generator_and_boundary,
    _integrate_exactly,
    _step_duration,
    advance_neutral_shared_field,
)
from .receptor_distributor import ReceptorDistribution
from .shared_mcm_field import SharedMCMField, _mapped_receptor_contacts


def advance_with_details(
    field: SharedMCMField,
    base: ReceptorDistribution,
    step: MCMFieldStepTime,
    config: NeutralLocalFieldSubstrateConfig,
    details: Mapping[str, float],
) -> SharedMCMField:
    """Apply one additional valid measurement per supplied base neuron ID."""
    if not details:
        return advance_neutral_shared_field(field, base, step, config)
    generator, boundary, elapsed = _detail_system(field, base, step, config, details)
    z = _integrate_exactly(
        np.array([n.activation for n in field.layer.neurons]), generator, boundary, elapsed
    )
    return _commit(field, base, step, z)


def _detail_system(field, base, step, config, details):
    elapsed = _step_duration(base, step)
    contacts = _mapped_receptor_contacts(field.docks, base)
    neurons = field.layer.neurons
    indices = {n.neuron_id: i for i, n in enumerate(neurons)}
    generator, boundary = _generator_and_boundary(field, base, config)
    rate = 1.0 / config.response_time_seconds
    for key, value in details.items():
        if key not in contacts:
            raise ValueError("Detail requires a measured base contact")
        if isinstance(value, bool) or not math.isfinite(value) or abs(value) > 1:
            raise ValueError("Invalid normalized detail")
        i = indices[key]
        generator[i, i] -= rate
        boundary[i] += rate * value

    return generator, boundary, elapsed


def _commit(field, base, step, z):
    neurons = field.layer.neurons
    outputs = {
        n.neuron_id: MCMNeuronOutput(float(z[i]), n.afterimage)
        for i, n in enumerate(neurons)
    }
    return field.advance(
        base, lambda drive: outputs[drive.previous.neuron_id], step_time=step
    )
