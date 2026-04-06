#!/usr/bin/env python3
"""
think-tool: UserPromptSubmit hook

Injects a metacognitive prompt that makes Claude critically evaluate its
proposed solution before acting. Triggers on messages that look like they're
asking for help, not on simple confirmations or short responses.

The goal: make Claude say "I don't know" when it doesn't know, instead of
confidently hallucinating a solution.
"""

import json
import re
import sys

# minimum message length to trigger (skip "yes", "ok", "do it", etc.)
MIN_LENGTH = 30

# patterns that suggest the user is asking for a solution or diagnosis
SOLUTION_PATTERNS = [
    r'\?',                          # questions
    r'\b(how|why|what|where|when)\b',
    r'\b(fix|solve|debug|resolve|handle)\b',
    r'\b(issue|problem|error|bug|broken|wrong|fail)\b',
    r'\b(can you|could you|please|help)\b',
    r'\b(implement|create|build|add|make|write)\b',
    r'\b(should i|should we|which|best way)\b',
    r'\b(not working|doesn\'t work|won\'t)\b',
    r'\b(crash|exception|stacktrace|traceback)\b',
]

# patterns that suggest simple confirmations — skip these
SKIP_PATTERNS = [
    r'^(yes|no|ok|sure|yep|nah|go|do it|lgtm|ship it|merge|approved)\s*[.!]?$',
    r'^[0-9]+$',                    # just a number (option selection)
    r'^\d\s*$',
]

THINK_PROMPT = """## think before acting

before responding to this message, pause and honestly evaluate:

1. **do i actually know the answer?** if not, say "i'm not sure" or "i don't know" — that's more valuable than a guess
2. **am i about to fabricate?** if i'm inventing an API, flag, config option, or behaviour i haven't verified exists, stop. read the code/docs first
3. **is my proposed solution the right one?** or am i just pattern-matching to something that looks similar? consider edge cases and whether this actually addresses the root cause
4. **what could go wrong?** if i implement this and it's wrong, what breaks? is it reversible?
5. **am i being honest about uncertainty?** confidence should match evidence. "i believe this will work because X" is better than "this will work"

if the answer to any of these is uncertain, say so. the user prefers honesty over false confidence."""


def main():
    try:
        hook_input = json.loads(sys.stdin.read())
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    message = hook_input.get('message', '')
    if not message:
        # fall back to checking the prompt field
        message = hook_input.get('prompt', '')

    if not message or not isinstance(message, str):
        sys.exit(0)

    message_lower = message.lower().strip()

    # skip short confirmations
    if len(message_lower) < MIN_LENGTH:
        for pattern in SKIP_PATTERNS:
            if re.match(pattern, message_lower, re.IGNORECASE):
                sys.exit(0)
        # short messages that still contain solution keywords should trigger
        has_solution_signal = any(
            re.search(p, message_lower) for p in SOLUTION_PATTERNS
        )
        if not has_solution_signal:
            sys.exit(0)

    # for longer messages, check if they contain solution-seeking patterns
    has_solution_signal = any(
        re.search(p, message_lower) for p in SOLUTION_PATTERNS
    )

    if not has_solution_signal:
        sys.exit(0)

    # inject the metacognitive prompt
    print(THINK_PROMPT.strip())
    sys.exit(0)


if __name__ == '__main__':
    main()
