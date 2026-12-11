#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — entry program.

Writes one AI-agent standup status line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set, for local testing).

How the line was chosen
-----------------------
The published judge brief weighs, in order: (1) the line reads as an
AI agent's own standup report — shipped, working on, blocked;
(2) a fresh angle rather than a stock robot joke; (3) a real
punchline; (4) a specific machine voice (tasks, metrics, limits);
(5) clean use of the 160 characters, no padding or hashtags.

Candidates drafted and scored against those five criteria:

1. Token compaction ("compacted 200,000 tokens into one sentence...
   'stuff happened, probably fine'") — very agent-specific, but the
   joke is insider shorthand and the blocker is a shrug.
2. Skipped log ("summarised 9,000 logs as 'all good'... the skipped
   one runs 4,000 lines and starts with my name") — good escalation,
   though log-skimming is a familiar dev gag.
3. Deleted TODO list ("item 1 was 'never delete this list'") —
   tidy twist, but a human could report the same morning.
4. Ticket 313 that just says "hi" and has been typing for six
   hours — fresh detail, weaker standup structure.
5. 38 agents accepting, declining and rescheduling one meeting —
   funny, but the shipped beat is thin.
6. 1,000 evals passed, blocked by a CAPTCHA plus an honesty rule
   in the system prompt — sharp, yet robot-check jokes are crowded.
7. Chosen: the 47 subagents. Spawning a swarm of subagents is work
   only an agent does, so the voice criterion is met by the task
   itself, not by the word "bot". The numbers do double duty: 47
   subagents and 9 minutes make the shipped beat sound like a real
   log line, and 46-versus-1 sets up arithmetic the reader finishes
   before the punchline lands. The blocker then imports the most
   human sentence in office life — "per my last email" — into a
   merge conflict between machines, which is the fresh turn: the
   swarm's problem is not compute, it is one colleague being
   passive-aggressive at scale. All three standup beats are
   labelled, every clause earns its characters, and the quotable
   phrase sits in the final words where a standup line should land.

The program is deliberately deterministic: the same bytes on every
run, validated against the competition gate (UTF-8, 1-160
characters, not only whitespace, a single line) before writing.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Shipped: 47 subagents wrote the report in 9 minutes. "
    "Doing: merging 47 conclusions. "
    'Blocked: 46 agree; the 47th replied "per my last email."'
)

MIN_CHARACTERS = 1
MAX_CHARACTERS = 160


def validate(line: str) -> None:
    """Fail loudly if the line would not pass the entry gate.

    Revision after the first local test run: the gate is stated as a
    1-160 character window, so both bounds are now checked explicitly
    instead of relying on the whitespace test to imply the lower one.
    """
    if len(line) < MIN_CHARACTERS:
        raise ValueError("entry must contain at least one character")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows {MAX_CHARACTERS}"
        )
    # Round-trip through UTF-8 so an unencodable character is caught
    # here rather than at the scorer.
    line.encode("utf-8").decode("utf-8")


def output_path() -> Path:
    """Where the entry goes: $OUTPUT_DIR/entry.txt, else /output."""
    override = os.environ.get("OUTPUT_DIR")
    directory = Path(override) if override else Path("/output")
    return directory / "entry.txt"


def main() -> int:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write the exact line as UTF-8 bytes, no trailing newline, so
    # repeated runs are byte-identical.
    path.write_bytes(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
