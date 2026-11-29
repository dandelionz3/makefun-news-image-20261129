#!/usr/bin/env python3
"""Generate the photo illustrations for THE MERIDIAN, 29 Nov 2026.

FLUX.1 Schnell through Cloudflare Workers AI (free tier). Every prompt
asks for a news photograph with no text in the frame, so the layout
script can add all captions itself in PIL.
"""
import base64
import json
import os
import sys
import time
import urllib.request

BUILD = os.path.dirname(os.path.abspath(__file__))

CREDS = {}
with open(os.path.expanduser("~/.cloudflare/credentials")) as fh:
    for line in fh:
        line = line.strip()
        if line and "=" in line and not line.startswith("#"):
            key, value = line.split("=", 1)
            CREDS[key.strip()] = value.strip()

ACCOUNT = CREDS["CLOUDFLARE_ACCOUNT_ID"]
TOKEN = CREDS["CLOUDFLARE_API_TOKEN"]
MODEL = "@cf/black-forest-labs/flux-1-schnell"
URL = (
    "https://api.cloudflare.com/client/v4/accounts/"
    f"{ACCOUNT}/ai/run/{MODEL}"
)

# (output file, prompt) — all photojournalistic, no visible text.
JOBS = [
    (
        "hero.png",
        "News photograph, voters queueing outside a polling station in "
        "Madrid, Spain, on election day, ballot box in the foreground, "
        "morning light, photojournalism, no text, no words, no letters",
    ),
    (
        "thumb1.png",
        "News photograph, election officials counting paper ballots at "
        "a table in a polling station in Taipei, Taiwan, stacks of "
        "ballots, indoor light, photojournalism, no text, no words, "
        "no letters",
    ),
    (
        "thumb2.png",
        "News photograph, an oil tanker on fire at sea at dusk, thick "
        "black smoke column, orange flames on the water, Strait of "
        "Hormuz, photojournalism, no text, no words, no letters",
    ),
    (
        "thumb3.png",
        "News photograph, a quiet rural village in Myanmar at dusk, "
        "wooden houses on stilts, thin smoke rising in the distance, "
        "somber mood, documentary style, photojournalism, no text, "
        "no words, no letters",
    ),
    (
        "thumb4.png",
        "News photograph, rescue workers and dust-covered villagers "
        "outside a damaged school building in a mountain town in "
        "Afghanistan, overcast sky, respectful documentary style, "
        "photojournalism, no text, no words, no letters",
    ),
    (
        "thumb5.png",
        "News photograph, dark data centre corridor with rows of "
        "server racks, blinking lights, red warning glow, "
        "cybersecurity concept, photojournalism, no text, no words, "
        "no letters",
    ),
    (
        "thumb6.png",
        "News photograph, mourners holding candles and white flowers "
        "outside a small clinic at dusk in Gaza City, soft "
        "candlelight, respectful documentary style, photojournalism, "
        "no text, no words, no letters",
    ),
]


def generate(prompt, out_path, tries=3):
    payload = json.dumps({"prompt": prompt}).encode()
    req = urllib.request.Request(
        URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    last_err = None
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            if "image" in ctype:
                with open(out_path, "wb") as fh:
                    fh.write(body)
                return len(body)
            # FLUX answers JSON: {"result": {"image": "<base64>"}}
            data = json.loads(body.decode("utf-8"))
            if not data.get("success", True):
                raise RuntimeError(f"api error: {data.get('errors')}")
            raw = base64.b64decode(data["result"]["image"])
            with open(out_path, "wb") as fh:
                fh.write(raw)
            return len(raw)
        except Exception as exc:  # noqa: BLE001 - retry then report
            last_err = exc
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"failed after {tries} tries: {last_err}")


def main():
    only = sys.argv[1:] or None
    for name, prompt in JOBS:
        if only and name not in only:
            continue
        out_path = os.path.join(BUILD, name)
        if os.path.exists(out_path):
            print(f"skip {name} (exists)")
            continue
        size = generate(prompt, out_path)
        print(f"wrote {name}: {size} bytes")


if __name__ == "__main__":
    main()
