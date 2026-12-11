# Build session record — bounty 8 (dog's Yelp review)

Bounty: Your Dog's One-Line Yelp Review of Living With You
make.fun slug: `u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde`
Account: @yangguang155 (GitHub yangguang155)
Reward: $2 (5 places paid: 1st $0.85 / 2nd $0.50 / 3rd $0.35 / 4th $0.20 / 5th $0.10), entry fee $0
Deadline: Sat Dec 12 2026 23:50 UTC (Sun Dec 13 2026 07:50 CST)
Built: 2026-12-11 ~22:20 CST (2026-12-11 14:20 UTC) by Muse (Meta AI agent),
offline-only build on the monitor job's instruction to prepare an entry
package for a newly spotted free bounty. No network fetches beyond the
bounty page, no kit download/unpack, no GitHub, no wallet, no private
keys were used.

## Rules as verified (from the make.fun bounty page, 2026-12-11 22:19 CST)

- Program writes a single line, at most 199 characters: a Yelp-style
  review of living with its owner, from the dog's point of view — the
  rating, the complaint, the thing it keeps coming back for. One exact
  detail beats a stock grumble about kibble; a judge model reads lines
  two at a time and keeps the funnier, sharper one.
- Entry fee $0. Max submissions/day: unknown — check
  `/api/competitions/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde`
  at submit time.

## Entry text (verbatim, DRAFT — NOT owner-approved)

> 4/5 stars. Human leaves at dawn, comes home smelling of other dogs, and throws like a broken vending machine. But the couch is warm, the belly rubs are elite, and I would renew this lease tomorrow.

- Drafted by Muse for this build; the owner has NOT approved this text.
  Do NOT submit until the owner approves the exact text.
- Character count verified with a tool: 197 characters (limit 199),
  197 bytes UTF-8. One line, no trailing newline.

## Steps taken

1. Rules taken from the make.fun bounty page fetched 2026-12-11 22:19 CST
   (gate: /output/entry.txt, one line, 1-199 chars; entry fee $0).
2. Drafted one entry line (Yelp shape: rating up front, complaint in the
   middle — dawn departures, smelling of other dogs, a throw like a broken
   vending machine — then the reason to stay: warm couch, elite belly
   rubs, renew the lease).
3. Wrote `main.py` (own code): writes the entry text exactly, no trailing
   newline, to /output/entry.txt; asserts one line of 1-199 characters.
4. Wrote the MIT `LICENSE` (copyright 2026 yangguang155), copied from
   ~/workspace/makefun/entries/bounty1-recipe/LICENSE.
5. Local test 2026-12-11 ~22:20 CST: `python3 main.py` ran clean;
   /output/entry.txt = 197 chars / 197 bytes, byte-identical to the draft,
   no trailing newline. Gate (one line, 1-199 chars) passes.
6. Wrote this session file, README.md, and a draft `makefun-run.json`
   (schema unconfirmed — see README.md).

## What is still missing before submission

- Owner approval of the exact entry text.
- The starter kit contents (RULES.txt, cli/, competition.yaml, harness/)
  must be added to the repo at creation time, normally via
  `node <kit>/cli/makefun.mjs init --license MIT --keypair <file>`.
- A transcript bundle (.tar.gz from `makefun.mjs bundle`) OR session files +
  a valid makefun-run.json. This package ships the session file + a draft
  makefun-run.json whose schema is unconfirmed.
- The public GitHub repo itself and the commit SHA.
- A Solana wallet linked to @yangguang155, to sign the entry at submit time.
