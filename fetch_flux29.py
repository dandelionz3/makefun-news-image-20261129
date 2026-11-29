#!/usr/bin/env python3
"""Fetch the 7 front-page images via Cloudflare Workers AI FLUX.1 Schnell.

Reads the Cloudflare account id and API token from
~/.cloudflare/credentials (JSON keys or KEY=VALUE lines; the token is
never printed). Writes hero.png and thumb1..thumb6.png into this
directory. Run once, before draw_meridian29.py:

    python3 fetch_flux29.py
"""

import json
import sys
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
CREDENTIALS = Path.home() / ".cloudflare" / "credentials"
MODEL = "@cf/black-forest-labs/flux-1-schnell"

PROMPTS = {
    "hero.png": (
        "Wide photo of a long queue of voters outside a polling station "
        "in Madrid at dawn, ballot boxes, Spanish flags, documentary "
        "news photography, muted morning light"
    ),
    "thumb1.png": (
        "Taipei street at night with election posters and a crowd "
        "outside a campaign rally, neon signs, documentary news photo"
    ),
    "thumb2.png": (
        "Oil tanker at sea near the Strait of Hormuz with smoke rising "
        "from its deck at dusk, distant coastline, news photography"
    ),
    "thumb3.png": (
        "Rural village in Myanmar at dusk, smoke over rooftops, people "
        "gathering in a dusty street, documentary news photo"
    ),
    "thumb4.png": (
        "Mountain town in eastern Afghanistan, rescue workers and dust "
        "after an explosion near a market, overcast light, news photo"
    ),
    "thumb5.png": (
        "Dark server room with rows of blinking racks and a lone engineer "
        "at a terminal, blue glow, cinematic news illustration"
    ),
    "thumb6.png": (
        "Candlelit funeral procession in Gaza at night, mourners carrying "
        "a draped coffin through a narrow street, documentary photo"
    ),
}


def load_credentials(path):
    """Return (account_id, api_token) from a JSON or KEY=VALUE file."""
    text = path.read_text(encoding="utf-8").strip()
    try:
        data = json.loads(text)
        account = data.get("account_id") or data.get("accountId")
        token = (
            data.get("api_token")
            or data.get("apiToken")
            or data.get("token")
        )
        if account and token:
            return account, token
    except json.JSONDecodeError:
        pass
    values = {}
    for line in text.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")
    account = (
        values.get("CLOUDFLARE_ACCOUNT_ID")
        or values.get("ACCOUNT_ID")
        or values.get("account_id")
    )
    token = (
        values.get("CLOUDFLARE_API_TOKEN")
        or values.get("CF_API_TOKEN")
        or values.get("API_TOKEN")
        or values.get("api_token")
    )
    if not account or not token:
        raise SystemExit(f"Could not find account id and token in {path}")
    return account, token


def generate(account, token, prompt):
    url = (
        "https://api.cloudflare.com/client/v4/accounts/"
        f"{account}/ai/run/{MODEL}"
    )
    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {token}"},
        json={"prompt": prompt},
        timeout=120,
    )
    response.raise_for_status()
    payload = response.json()
    if not payload.get("success"):
        raise SystemExit(f"Workers AI error: {payload}")
    return response.content


def main():
    account, token = load_credentials(CREDENTIALS)
    for filename, prompt in PROMPTS.items():
        data = generate(account, token, prompt)
        target = HERE / filename
        target.write_bytes(data)
        print(f"Wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
