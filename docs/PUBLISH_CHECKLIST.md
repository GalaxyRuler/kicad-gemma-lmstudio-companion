# Publish Checklist

## GitHub Repo

- Choose final repository name
- Push the companion app scaffold
- Replace `YOUR_ORG` placeholders in docs
- Add screenshots or terminal demo output
- Add sample generated files in `generated/` or `examples/`
- Create `v0.1.0` release tag

## Hugging Face Model Card

- Add the companion app link
- Add LM Studio local server instructions
- State that direct raw `.kicad_sch` output is not the recommended production path
- Add a recommended workflow section for the companion app
- Add known limitations honestly

## Final Validation

- Test from a clean virtual environment
- Run `plan` successfully
- Run `generate` successfully
- Confirm the resulting `.kicad_sch` validates cleanly
- Confirm all GitHub and Hugging Face links resolve correctly
