#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic, stdlib only, no network. The playbook is a sales-page
rescue service for Gumroad creators: pick buyers, prove it publicly,
outreach with an exact script, deliver 5 rebuilds at $100 each.
"""

import os

ENTRY = (
    "72-HOUR ZERO-CAPITAL $500 PLAYBOOK: SALES-PAGE RESCUE FOR GUMROAD CREATORS\n"
    "HOUR 0-6 PICK THE BUYER. On Gumroad Discover, list 30 creators selling "
    "$20-$49 products with weak pages: vague headline, no outcome, no proof. "
    "Buyer: a creator losing sales to a weak page. Deliverable: 30 names and "
    "links. Cost: $0.\n"
    "HOUR 6-12 BUILD PROOF. Take one page; with your AI coding assistant "
    "rewrite its headline, offer and copy in fresh HTML. Post before/after on "
    "X. Deliverable: demo page, thread. Cost: $0.\n"
    "HOUR 12-48 OUTREACH. DM or email all 30: \"Hi [name], your [product] page "
    "hides the benefit - I rebuilt one like it, see it here: [thread link]. I "
    "will rebuild yours in 24 hours for $100, pay only on delivery. 5 slots - "
    "want one?\" Deliverable: 30 sent messages. Price: $100 per rebuild.\n"
    "HOUR 48-72 DELIVER AND COLLECT. For each yes, rebuild their page with your "
    "AI assistant, send the HTML and a Stripe payment link. Collect $100 on "
    "delivery. 5 buyers x $100 = $500. Total: $0 spent, $500 in 72 hours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
