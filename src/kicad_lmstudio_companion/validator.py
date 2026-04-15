"""Lightweight plan validation helpers."""

from __future__ import annotations

from .schema import CircuitPlan


def validate_plan(plan: CircuitPlan) -> list[str]:
    issues: list[str] = []
    references = {component.reference for component in plan.components}

    for net in plan.nets:
        if len(net.pins) < 1:
            issues.append(f"Net {net.name!r} has no pins.")
        for pin in net.pins:
            if pin.reference not in references:
                issues.append(
                    f"Net {net.name!r} references missing component {pin.reference!r}."
                )

    if not plan.components:
        issues.append("Plan has no components.")

    return issues
