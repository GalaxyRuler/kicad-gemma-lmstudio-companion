# KiCad Gemma LM Studio Companion

CLI-first companion app for `KiCad-Gemma4-E2B-v3` in LM Studio.

This project turns a natural-language circuit request into:

1. A structured circuit plan from LM Studio using JSON-schema output.
2. A generated `.kicad_sch` file using `kicad-sch-api`.
3. A saved JSON plan for debugging and regression testing.

## Why this exists

The model is useful in LM Studio for KiCad Q&A, but direct raw `.kicad_sch` generation is not reliable enough on its own. This companion app uses a safer pipeline:

- LM Studio handles local inference
- the model produces structured JSON
- deterministic Python code builds the schematic

## Status

This is an MVP scaffold intended for GitHub publication and linking from the Hugging Face model card.

Current capabilities:

- Connects to LM Studio's local OpenAI-compatible server
- Requests a structured circuit plan with a JSON schema
- Saves the returned plan to disk
- Builds simple schematics via `kicad-sch-api` when installed

Validated locally:

- LM Studio local server at `http://127.0.0.1:1234/v1`
- Model: `kicad-gemma4-e2b-v3`
- Golden circuits:
  - voltage divider
  - LP2985 regulator
- Result: both generated `.kicad_sch` files passed `kicad-sch-api` validation with zero issues

Current limitations:

- Best for small single-sheet circuits
- Uses net labels between pins rather than full auto-routing
- Assumes the requested `lib_id` values exist in the user's KiCad setup

## Install

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[kicad]
```

## Requirements

- LM Studio running locally
- Local server enabled at `http://127.0.0.1:1234/v1`
- The KiCad model loaded in LM Studio
- `kicad-sch-api` installed for `.kicad_sch` generation

## Quick start

Generate a plan and a schematic:

```bash
kicad-lmstudio generate ^
  --model kicad-gemma4-e2b-v3 ^
  --output generated\lp2985_demo.kicad_sch ^
  --prompt "Create a 3.3V LP2985 regulator with VIN, VOUT, GND, input capacitor, and output capacitor."
```

Generate only the structured plan:

```bash
kicad-lmstudio plan ^
  --model kicad-gemma4-e2b-v3 ^
  --plan-out generated\plan.json ^
  --prompt "Create a voltage divider with two 10k resistors and net labels VIN, VOUT, and GND."
```

Run tests:

```bash
.venv\Scripts\python -m pytest
```

## Examples

Validated example artifacts are included in [`examples/`](examples):

- [`divider_plan.json`](examples/divider_plan.json)
- [`divider_demo.kicad_sch`](examples/divider_demo.kicad_sch)
- [`lp2985_plan.json`](examples/lp2985_plan.json)
- [`lp2985_demo.kicad_sch`](examples/lp2985_demo.kicad_sch)

## Output schema

The model is asked to return:

- `title`
- `summary`
- `components[]`
- `nets[]`
- `notes[]`

Each component includes:

- `lib_id`
- `reference`
- `value`
- optional `footprint`
- optional `position`

Each net includes:

- `name`
- `pins[]`, where each pin has `reference` and `pin`

## Suggested Hugging Face model card text

Add a section like this:

> For reliable schematic generation in LM Studio, use the companion app:
> [kicad-gemma-lmstudio-companion](https://github.com/YOUR_ORG/kicad-gemma-lmstudio-companion)
>
> The app connects to LM Studio's local API, requests a structured circuit plan from the model, and converts that plan into a real KiCad schematic file.

## First release checklist

- Confirm LM Studio can load the public GGUF from Hugging Face
- Replace `YOUR_ORG` with the final GitHub repo URL
- Test `plan` and `generate` from a fresh virtual environment
- Add one screenshot or terminal demo to the GitHub README
- Tag `v0.1.0` after the README and sample outputs are final

## Project layout

```text
src/kicad_lmstudio_companion/
  cli.py
  lmstudio_client.py
  schema.py
  planner.py
  kicad_builder.py
  prompts.py
  validator.py
```

## Roadmap

- Better library/footprint resolution
- More robust validation and repair
- GUI wrapper
- Golden-task eval harness for LM Studio
