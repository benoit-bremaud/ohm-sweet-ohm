# Local review — ohm-sweet-ohm (branch feat/225-din-rail-figure-bricks)

- Date: 2026-11-30
- Commit: e94e264
- Scope: branch diff origin/main...HEAD (`scripts/figures/din_rail.py`, `scripts/figures/test_figures.py`)
- Checks run: adversarial (fresh reviewer, 2 rounds) · tests
- Verdict: ship as-is · Must 0 · Should 0 · Nice 1 (fixed)

## Adversarial review (#236)

- Round 1 on `d19eb4f`: Must 0 · Should 6 · Nice 5 · unverified 1 · Push gate: open
- Round 2 on `e94e264`: 10 fixed · 0 not fixed · 0 regressed · new Must 0 · **Push gate: open**
- Optional second review (owner's own account): not run (never a gate step)

## Pre-merge gate (`--push`)

- `mise x -- just check` green on `e94e264`: exit 0, 445 Python tests, `din_rail.py` 100 % covered, gitleaks clean. SonarQube, doc coverage and E2E are deferred to the pre-merge run (`just gate`).
- Gate: **pre-push green** (never GREEN).

## 🔴 Must Have

_None._

## 🟡 Should Have

_None_ (six fixed in `e94e264`: lamp/lever overlap, duct height, PSU minimum, stylised heights and pole width, dark-theme hole stroke, docstring).

## 🔵 Nice to Have

- Flange fold lines at 2.5 mm from the rail edge are unverified against EN 60715 `[adversarial]` · cosmetic · check before first use in a real figure.

## ⚪ Disagree / Intentional

- Unescaped labels follow `elements.text`; a feed-through block returns its top entry only.

## Per-dimension summary

- Adversarial: gate open after two rounds · Tests: no Must, weak assertions tightened · Design, docs, security, correctness: covered by the adversarial review (small, pure, I/O-free module).
