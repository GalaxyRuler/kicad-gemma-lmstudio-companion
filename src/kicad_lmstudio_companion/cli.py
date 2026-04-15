"""CLI entrypoint for the LM Studio companion app."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .kicad_builder import build_schematic
from .lmstudio_client import LMStudioClient
from .planner import generate_plan
from .validator import validate_plan


def _common_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="kicad-lmstudio", add_help=False)
    parser.add_argument("--base-url", default="http://127.0.0.1:1234/v1")
    parser.add_argument("--model", required=True)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--temperature", type=float, default=0.1)
    parser.add_argument("--max-tokens", type=int, default=1200)
    return parser


def _write_plan(plan: object, path: str | None) -> None:
    if not path:
        return
    plan_path = Path(path)
    plan_path.parent.mkdir(parents=True, exist_ok=True)
    plan_path.write_text(json.dumps(plan, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(prog="kicad-lmstudio")
    subparsers = parser.add_subparsers(dest="command", required=True)

    plan_parser = subparsers.add_parser("plan", parents=[_common_parser()], add_help=True)
    plan_parser.add_argument("--plan-out", required=True)

    generate_parser = subparsers.add_parser(
        "generate",
        parents=[_common_parser()],
        add_help=True,
    )
    generate_parser.add_argument("--output", required=True)
    generate_parser.add_argument("--plan-out", default=None)

    args = parser.parse_args()
    client = LMStudioClient(base_url=args.base_url)

    plan = generate_plan(
        client=client,
        model=args.model,
        prompt=args.prompt,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
    )
    issues = validate_plan(plan)
    if issues:
        for issue in issues:
            print(f"warning: {issue}", file=sys.stderr)

    if args.command == "plan":
        _write_plan(plan.model_dump(mode="json"), args.plan_out)
        print(f"Saved plan to {args.plan_out}")
        return

    _write_plan(plan.model_dump(mode="json"), args.plan_out)
    output = build_schematic(plan, args.output)
    print(f"Saved schematic to {output}")


if __name__ == "__main__":
    main()
