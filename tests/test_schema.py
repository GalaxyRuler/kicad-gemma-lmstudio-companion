from kicad_lmstudio_companion.schema import CircuitPlan
from kicad_lmstudio_companion.validator import validate_plan


def test_plan_validation_flags_missing_component() -> None:
    plan = CircuitPlan.model_validate(
        {
            "title": "Divider",
            "summary": "Simple divider.",
            "components": [
                {"lib_id": "Device:R", "reference": "R1", "value": "10k"},
            ],
            "nets": [
                {
                    "name": "VIN",
                    "pins": [
                        {"reference": "R1", "pin": "1"},
                        {"reference": "R2", "pin": "1"},
                    ],
                }
            ],
            "notes": [],
        }
    )

    issues = validate_plan(plan)
    assert any("R2" in issue for issue in issues)
