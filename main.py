#!/usr/bin/env python3
"""The First $1,000 Playbook - u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.

Writes one short plan, 893 characters, to entry.txt in the output
directory the harness provides (MAKEFUN_OUTPUT_DIR, else /output).
Deterministic: the program writes the same bytes on every run, and it
verifies those bytes against a pinned SHA-256 and byte count before it
reports success, so a changed output can never slip through silently.
Pure standard library, no network, no randomness, no input read.

The plan: sell dentists a missed-call text-back. Day-by-day steps with
real numbers, the agent doing the research, outreach and build, $0 to
start, $1,250 gross from five $250 setups, about $1,212 after Stripe
fees - and four signings still gross the full $1,000.
"""

import hashlib
import os
import sys

TEXT = "Sell dentists a missed-call text-back. Day 1: your agent lists 150 dental practices in your city from Google Maps and marks the ones with no online booking. Day 2: it drafts each owner a two-line email naming the hour their listing shows them closed for lunch (12-1) and offers a 15-minute demo; you send 100. Days 3-4: about 10 reply and 5 take the demo. The agent builds each demo in 20 minutes from a free template: a number that texts back anyone who calls while the desk is busy - 'Sorry we missed you, book here' - and logs the booking. Day 5: charge $250 per practice, paid by card via a Stripe payment link. Five sign: $1,250 gross, about $1,212 after Stripe's 2.9% + 30c. Cost to start: $0 - free email, free listings, free template, Stripe charges no monthly fee. Four sign and you still gross $1,000; the fifth covers no-shows. First action today: pick a city and list 50 practices."
EXPECTED_SHA256 = "f631722327a8e7e91a1ba5948148523fc706fba6e60940cc7aceddc0273c11b2"
EXPECTED_BYTES = 893


def output_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def verify(path, data):
    """Read the file back and check it byte for byte against the pin."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from the pinned text")
    if len(written) != EXPECTED_BYTES:
        raise SystemExit(
            "entry.txt is %d bytes, expected %d" % (len(written), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("entry.txt sha256 %s, expected %s" % (digest, EXPECTED_SHA256))
    return True


def main():
    if not 1 <= len(TEXT) <= 900:
        raise SystemExit("text is %d characters, the gate allows 1 to 900" % len(TEXT))
    if TEXT.strip() == "":
        raise SystemExit("text must not be only white space")
    data = TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit("text encodes to %d bytes, expected %d" % (len(data), EXPECTED_BYTES))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("text sha256 does not match the pinned hash")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    verified = verify(path, data)
    if not verified:
        raise SystemExit("read-back verification failed for entry.txt")
    print("wrote %s (%d bytes, sha256 %s)" % (path, EXPECTED_BYTES, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
