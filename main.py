#!/usr/bin/env python3
"""
The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

A tiny standalone entry for the make.fun bounty of the same name.
When this program runs it prints exactly one line to standard output:
a single funny excuse, spoken in the voice of the Wi-Fi router itself,
explaining why the connection just dropped.

Design notes
------------
The joke is written from the router's point of view, because that is
where the comedy lives: a small blinking box that has been asked to
carry an entire household's streaming, gaming, video calls, smart
bulbs, doorbells, and at least one mysterious device nobody remembers
buying. The router is not a villain here. It is tired, slightly
dramatic, and very aware of the neighbour's microwave.

The excuse therefore leans on the details every reader recognises:
the blinking light, the weak signal from the far bedroom, the
microwave interference at exactly the wrong moment, and the sheer
number of devices all shouting for bandwidth at once. The twist at
the end reframes the drop not as a failure, but as the router's one
small act of self-preservation.

Constraints honoured by this file:
    * exactly one printed line, nothing before or after it;
    * no more than 200 characters on that line;
    * English only, no lists, no links, no extra paragraphs;
    * no third-party dependencies, standard library only.
"""

# The one and only line this program exists to deliver.
# It is kept as a named constant so the validation below (and any
# curious reader) can inspect it without running the joke first.
EXCUSE = (
    "I didn't drop you — after 47 devices, three 4K streams, and the "
    "neighbour's microwave, my blinking light just filed for divorce."
)

# Bounty limits, named so the checks read like the rules they enforce.
MAX_CHARACTERS = 200
MAX_LINES = 1


def validate(excuse: str) -> str:
    """Return the excuse unchanged, or raise if it breaks a rule.

    The checks are deliberately boring and strict: a funny line that
    quietly grows to two lines or 201 characters would fail the
    bounty no matter how good the punchline is, so the program
    refuses to print anything that does not fit the brief.
    """
    cleaned = excuse.strip()

    if not cleaned:
        raise ValueError("the excuse must not be empty")

    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the excuse must be a single line")

    if len(cleaned.splitlines()) > MAX_LINES:
        raise ValueError("the excuse must be a single line")

    if len(cleaned) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(cleaned)} characters; "
            f"the limit is {MAX_CHARACTERS}"
        )

    if "http://" in cleaned or "https://" in cleaned:
        raise ValueError("the excuse must not contain a link")

    return cleaned


def main() -> None:
    """Validate the excuse, then print it — and nothing else."""
    print(validate(EXCUSE))


if __name__ == "__main__":
    main()
