"""Structured plan schema returned by the model."""

from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field, model_validator


class Position(BaseModel):
    x: float = Field(description="KiCad schematic X coordinate in mm-like units")
    y: float = Field(description="KiCad schematic Y coordinate in mm-like units")


class Component(BaseModel):
    lib_id: str = Field(
        description="KiCad library id, for example Device:R, Device:C, Regulator_Linear:LP2985-3.3"
    )
    reference: str = Field(description="Component reference designator, for example R1")
    value: str = Field(description="Value shown in the schematic")
    footprint: str | None = Field(default=None, description="Optional KiCad footprint")
    position: Position | None = Field(default=None, description="Optional placement position")


class NetPin(BaseModel):
    reference: str = Field(description="Reference designator, for example R1")
    pin: str = Field(description="Pin number or name, for example 1")


class Net(BaseModel):
    name: str = Field(description="Net label, for example VIN")
    pins: List[NetPin] = Field(
        ...,
        min_length=1,
        description="Pins on this net. Each net must connect to at least one component pin.",
    )


class CircuitPlan(BaseModel):
    title: str = Field(description="Short title for the circuit")
    summary: str = Field(description="One short sentence describing the circuit")
    components: List[Component] = Field(
        ...,
        min_length=1,
        description="All components required to build the circuit.",
    )
    nets: List[Net] = Field(
        ...,
        min_length=1,
        description="Named electrical nets and the pins on each net.",
    )
    notes: List[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_references_unique(self) -> "CircuitPlan":
        refs = [component.reference for component in self.components]
        duplicates = {ref for ref in refs if refs.count(ref) > 1}
        if duplicates:
            dup_list = ", ".join(sorted(duplicates))
            raise ValueError(f"Duplicate component references are not allowed: {dup_list}")
        return self
