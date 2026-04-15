"""Deterministic KiCad schematic builder from a structured plan."""

from __future__ import annotations

from pathlib import Path

from .schema import CircuitPlan, Component

LIB_ID_ALIASES = {
    "R": "Device:R",
    "C": "Device:C",
    "L": "Device:L",
    "LED": "Device:LED",
}


def _default_position(index: int) -> tuple[float, float]:
    x = 100.0 + (index % 4) * 30.0
    y = 100.0 + (index // 4) * 25.0
    return (x, y)


def _component_position(component: Component, index: int) -> tuple[float, float]:
    if component.position is not None:
        return (component.position.x, component.position.y)
    return _default_position(index)


def _normalize_lib_id(lib_id: str) -> str:
    lower_lib_id = lib_id.lower()
    if lower_lib_id.startswith("capacitor:"):
        return "Device:C"
    if lower_lib_id.startswith("resistor:"):
        return "Device:R"
    if lower_lib_id.startswith("led:"):
        return "Device:LED"
    if ":" in lib_id:
        return lib_id
    return LIB_ID_ALIASES.get(lib_id, lib_id)


def build_schematic(plan: CircuitPlan, output_path: str | Path) -> Path:
    try:
        import kicad_sch_api as ksa
    except ImportError as exc:
        raise RuntimeError(
            "kicad-sch-api is not installed. Install with `pip install -e .[kicad]`."
        ) from exc

    schematic = ksa.create_schematic(plan.title)

    for index, component in enumerate(plan.components):
        position = _component_position(component, index)
        schematic.components.add(
            _normalize_lib_id(component.lib_id),
            component.reference,
            component.value,
            position,
        )

    for net in plan.nets:
        for pin in net.pins:
            schematic.add_label(net.name, pin=(pin.reference, pin.pin))

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    schematic.save(str(path))
    return path
