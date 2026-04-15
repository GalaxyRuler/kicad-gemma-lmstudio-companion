"""Plan generation using LM Studio structured output."""

from __future__ import annotations

import json

from pydantic import ValidationError

from .lmstudio_client import LMStudioClient
from .prompts import PLANNER_SYSTEM_PROMPT
from .schema import CircuitPlan
from .validator import validate_plan


def generate_plan(
    *,
    client: LMStudioClient,
    model: str,
    prompt: str,
    temperature: float = 0.1,
    max_tokens: int = 1200,
    max_attempts: int = 2,
) -> CircuitPlan:
    schema = CircuitPlan.model_json_schema()
    base_messages = [
        {"role": "system", "content": PLANNER_SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]
    last_error: Exception | None = None

    for attempt in range(1, max_attempts + 1):
        messages = list(base_messages)
        if attempt > 1 and last_error is not None:
            messages.append(
                {
                    "role": "user",
                    "content": (
                        "The previous JSON plan was invalid. Return corrected JSON only. "
                        f"Validation error: {last_error}"
                    ),
                }
            )

        content = client.chat_structured(
            model=model,
            messages=messages,
            json_schema=schema,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        try:
            plan = CircuitPlan.model_validate(json.loads(content))
        except (json.JSONDecodeError, ValidationError) as exc:
            last_error = exc
            continue

        issues = validate_plan(plan)
        if not issues:
            return plan
        last_error = ValueError("; ".join(issues))

    if last_error is None:
        raise RuntimeError("Plan generation failed without an error message.")
    raise RuntimeError(f"Plan generation failed after {max_attempts} attempts: {last_error}")
