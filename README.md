# Telnyx Voice Lab

Small Flask app for experimenting with Telnyx Voice webhooks.

## Features
- Inbound webhook endpoint
- Call event logging
- Example TeXML-style response payload

## Quick start
`ash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
export TELNYX_API_KEY=your_key
python app.py
`",
",

- GET /health — service check
- POST /webhooks/voice — Telnyx voice webhook receiver

## License
MIT
