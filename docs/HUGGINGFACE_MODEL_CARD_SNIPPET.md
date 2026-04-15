# Companion App

For reliable schematic generation in LM Studio, use the companion app:

[kicad-gemma-lmstudio-companion](https://github.com/GalaxyRuler/kicad-gemma-lmstudio-companion)

This model works well as a local KiCad assistant in LM Studio, but direct raw `.kicad_sch` generation from chat output is not guaranteed to be valid for every request.

The companion app improves reliability by using this workflow:

1. LM Studio runs the model locally.
2. The app requests a structured circuit plan using JSON-schema output.
3. The app converts that plan into a real KiCad schematic with deterministic Python code.
4. The generated schematic is validated before use.

Recommended workflow:

- Use LM Studio chat directly for KiCad Q&A and guidance.
- Use the companion app when you want a saved `.kicad_sch` file.
