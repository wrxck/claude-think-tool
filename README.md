# think-tool

**Make Claude think before it speaks.**

A Claude Code plugin that injects a metacognitive prompt before Claude processes your message, forcing it to critically evaluate whether its proposed solution is actually viable before acting.

## The Problem

Claude is confidently wrong more often than it should be:

- Hallucinated APIs, flags, and config options that don't exist
- Solutions that pattern-match to something similar but miss the actual issue
- Never saying "I don't know" even when it clearly doesn't know
- Blind confidence that wastes your time debugging the AI's mistakes

## What This Does

When you ask Claude a question or request a solution, this plugin injects a brief prompt that makes Claude:

1. **Check if it actually knows the answer** before responding
2. **Verify before fabricating** — if it's about to invent an API or flag, read the code first
3. **Consider whether the solution is right** or just pattern-matched
4. **Think about what could go wrong** if the solution is wrong
5. **Be honest about uncertainty** — "I'm not sure" beats a confident wrong answer

## When It Triggers

The hook is smart about when to inject — it doesn't slow down every interaction:

- **Triggers on:** questions, fix/debug requests, implementation asks, "how do I" messages
- **Skips:** short confirmations ("yes", "ok", "do it"), option selections, simple acknowledgements

## Install

```bash
claude plugins install think-tool wrxck-claude-plugins
```

## Status

Experimental (0.x.x). The prompt wording and trigger patterns will be refined based on real usage.

## Licence

MIT
