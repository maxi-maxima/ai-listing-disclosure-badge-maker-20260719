# AI Listing Disclosure Badge Maker

## Pain point
Marketplaces and real-estate teams need a simple, auditable way to disclose AI-generated or AI-edited listing media.

## Why now
HN discussed NYC requiring landlords/realtors to disclose AI in listings; disclosure tooling is timely beyond real estate.

## Install and run
No third-party dependency is required. Python 3.9+ is enough.

```bash
python -m src.main --help
python -m src.main --title 'Sunny apartment' --media kitchen.jpg --ai-used --edit 'virtual staging'
```

## Example
```bash
python -m src.main --title 'Sunny apartment' --media kitchen.jpg --ai-used --edit 'virtual staging'
```

The command prints a concise report and can be used in CI or local automation.

## Self-check
```bash
python tests/test_main.py
```

## Roadmap
- Add richer input templates.
- Add CI-friendly JSON and SARIF export where useful.
- Add more real-world fixtures from community feedback.

## License
MIT
