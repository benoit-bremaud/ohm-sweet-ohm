# Ohm Sweet Ohm — project instructions

Project-level overrides for AI agents; everything else follows the global rules.

## Language

Language: troubleshooting content = fr

The guides under `troubleshooting/` are written in French (owner decision 2026-11-16, epic #79). Code, comments, commit messages, branches, PR and issue titles and bodies stay in English.

## Review procedure (epic #79)

For docs-only PRs of epic #79 (troubleshooting guides), the owner's derogation of 2026-11-16 applies (see `PROJECT_LOG.md`, 2026-11-16): `just fast` while writing; each PR (one per family) gets an adversarial review targeted on technical accuracy and safety, then `just gate`; the full `review-local` runs at milestones (end of part 0, passives, semiconductors, ICs). `just merge` still requires the gate attestation. Any PR touching code follows the normal procedure.

## Penpot (skill penpot-mcp)

- Account: `ohm-sweet-ohm@penpot.local`
- Penpot project: `ohm-sweet-ohm`, id `701afee9-4abd-8027-8008-f9b060fecba0`
- MCP variable: `PENPOT_MCP_KEY_OHM_SWEET_OHM`, key file `~/.local/opt/penpot/keys/ohm-sweet-ohm.key` (`mcp-ohm-sweet-ohm-2026`), expires `2027-06-02`
