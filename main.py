#!/usr/bin/env python3
"""Write the 72-Hour Zero-Capital $500 Playbook to entry.txt.

Deterministic, stdlib-only, no network. The program writes exactly one
text file: <output>/entry.txt (UTF-8, no trailing newline).

Output directory: --output, else $MAKEFUN_OUTPUT_DIR, else /output.
"""

import argparse
import os
import sys

ENTRY = """$0 to $500 in 72h: 5 jobs x $100, paid on delivery. No audience, no upfront cost. Build each with Cursor.
1. H0-6 Upwork: SaaS founder. 3-email onboarding flow, $100. "Hi Sara, your trial users get no onboarding email - I wrote your 3-email flow, $100. Want it today?"
2. H6-18 Fiverr: Shopify seller. 2-email cart-recovery sequence, $100. "Hi Tom, 70% of carts abandoned, no recovery email - I wrote your 2-email sequence, $100. Send it?"
3. H18-36 Contra: newsletter writer, 2,000 subs, 18% opens. 5-email welcome sequence, $100. "Hi Maya, new subscribers get no welcome email - I wrote your 5-email sequence, $100. Want it?"
4. H36-54 Reddit r/forhire: indie hacker. 3 headlines + hero copy, $100. "SaaS landing pages rewritten: 3 headlines + hero copy, $100, 24h, pay on delivery. DM URL."
5. H54-72 X DMs: course creator. 2-email checkout-recovery flow, $100. "Hi Priya, checkout abandoners hear nothing - I wrote your 2-email recovery flow, $100. Want it?"
Total $500 via Stripe on delivery."""


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the 72-hour zero-capital $500 playbook to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
