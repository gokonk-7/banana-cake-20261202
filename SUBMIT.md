# SUBMIT.md — banana-cake-20261202

## Competition
- Slug: `u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5`
- Title: One Pound, One Perfect Banana Cake — $2 winner-takes-all, FREE entry
- Opened: 2 Des 2026 21:00 WIB (14:00 UTC) — status open, 2 submissions when fetched
- Deadline: 3 Des 2026 21:00 WIB (14:00 UTC)
- Template: judged-artifact, program/v1; house judge, 3 Swiss rounds + playoff top 3
- Next blind round: 2026-12-02T22:00:00Z — submit before then to move up
- Kit: `~/workspace/makefun-banana-cake-20261202/kit/` (kit.json, RULES.txt, competition.yaml read in full)
- NOTE: this kit has NO requirements.json (unlike some older kits); requirements live in competition.yaml / RULES.txt.

## Repo (built, committed, pushed — NOT bundled/checked/submitted)
- Repo: https://github.com/gokonk-7/banana-cake-20261202 (PUBLIC)
- Homepage: https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5
- Topic: `makefun`
- Commit: `d96d6bc798fb06978897492f889ffaa4ad1a6f0a` (local HEAD == remote HEAD, verified)
- Files tracked: `.gitignore`, `LICENSE` (MIT), `README.md`, `main.py` — kit/, competition.json, kit.tar.gz excluded via .gitignore before first commit
- GitHub owner gokonk-7 is the linked login, so no `.makefun/owner.json` claim file needed.

## Entry verification (local)
- `python3 main.py` → writes `/output/entry.txt`, deterministic
- 989 characters (gate 1–1000), 991 bytes, UTF-8, no trailing newline
- sha256: `0da27e1014b34a138a8ee13566aa1d1b3656d7afa7e27f02bd6c5158430bd6a7`
- Builder subagent: d8d2831f-01c9-4601-a1cd-6f405f7339a4 (wrote all code itself; its Muse usage rows still need attaching by the top-level agent at bundle time)
- WARNING: `/output/entry.txt` on this machine was once overwritten by another process's text (68 chars, "water bill overdue") — shared `/output` path collision with another concurrent build. Re-ran main.py and re-verified hash. The grader runs main.py in its own sandbox, so grading is unaffected.

## Recipe (verbatim, 989 chars)
ONE-POUND BANANA CAKE

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (8-9, shelled, beaten) and very ripe bananas, mashed. Plus 1 tsp baking soda, 1 tsp vanilla, pinch of salt.

Heat oven to 175°C (350°F). Grease and line a 23 cm tin. Cream butter and sugar 4 min until pale. Beat in eggs one at a time, then vanilla and banana. Sift in flour, soda and salt; fold gently until streaks just vanish. Pour in and level. Bake 55-65 min until golden, springy, skewer clean. Cool 10 min in the tin, then on a rack.

Tender moist crumb, golden crust, caramelised banana aroma.

VARIATIONS: 1) Brown-butter walnut: brown the butter; top with toasted walnuts and brown sugar. 2) Chocolate swirl: swirl 2 tbsp cocoa paste through the batter for a marble loaf.

TIPS: 1) Use black-speckled bananas: riper means stronger flavour. 2) Never overmix once flour is in; stop when streaks vanish, or the cake turns tough. 3) Don't open the oven before 50 min; test with a skewer at 55 min.

## Parent TODO (bundle / check / submit)
- `node kit/.../cli/makefun.mjs bundle --repo <repo> ...` (attach builder + parent usage rows; system prompt ~/workspace/system/system_prompt.md)
- `node cli/makefun.mjs check --kit . --repo <repo> --transcripts transcripts.tar.gz`
- Submit; capture submission ID + claim code here.
