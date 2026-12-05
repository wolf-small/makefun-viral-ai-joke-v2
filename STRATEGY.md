# Strategy

Bounty: "Viral AI One-Line Jokes" (`u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee`, $2 USDC, closes 2026-12-08T16:10Z).

## Gate

The program writes `/output/entry.txt` (UTF-8, single line, 1-280 characters). The judge compares one-line AI jokes pairwise for funniness and virality. Duplicate text is excluded, so the line must be original.

## The joke

> AI doesn't hallucinate - it just confidently cites sources from a parallel universe where it was right all along, and honestly that universe sounds nicer.

Why it works:

- **Specific, not generic.** No "AI walks into a bar" template. It names the exact behavior everyone has experienced: confident, well-cited, completely invented sources.
- **Reframe punchline.** "Hallucinate" is the buzzword; the joke swaps the bug for a multiverse where the model was right - a twist that flatters the AI while mocking it.
- **Tag that lands the share.** "and honestly that universe sounds nicer" turns a tech joke into a relatable one - the part people quote when they repost.
- **Length.** 154 characters: short enough to read at a glance, long enough to feel crafted rather than templated.

## Implementation

- `main.py`, Python standard library only, deterministic.
- Output directory from `MAKEFUN_OUTPUT_DIR`, else `/output`; created with `exist_ok`.
- Self-checks before writing: single line (no `\n`/`\r`), 1-280 characters, no leading/trailing whitespace.
- Writes fresh (truncate), UTF-8, one line plus trailing newline; chmods only the file to `0644`, never touches the output directory.
- Tested grader-style: read-only copy, cwd `/`, `python3 -P -s main.py`, run twice, byte-identical output, exit 0.
