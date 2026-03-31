# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Repository Overview

This is a **private dotfiles repository** for the Loadout macOS configuration system. It contains personal identity configuration, secrets references, and private overrides that are merged with the public base layer at build time.

## Security Rules

- All secrets MUST be resolved via 1Password CLI (`op://`) references
- NEVER hardcode tokens, API keys, passwords, or credentials in any file
- Use `op read "op://vault/item/field"` for runtime secret access
- This repository should remain **private** on GitHub

## Layer Model

This repo is the private layer in a three-layer system:

1. **Base** (`~/.dotfiles/`) -- public defaults
2. **Org** -- team configs (managed via `dotfiles/orgs/` and other `orgs/` directories)
3. **Private** -- this repo, cloned to `~/.dotfiles-private/`

Loadout merges these layers. Private files override or extend base files.

## Path Contracts

Loadout expects these paths relative to the repo root:

- `dotfiles/base/` -- private base dotfiles
- `dotfiles/orgs/{org}/` -- per-org dotfile overrides
- `brewfiles/base/Brewfile` -- private base Homebrew packages
- `brewfiles/orgs/Brewfile.{org}` -- per-org Homebrew packages
- `claude/base/CLAUDE.md` -- private base Claude instructions
- `claude/base/mcp-private.json` -- private base MCP server config
- `claude/orgs/{org}/CLAUDE.md` -- per-org Claude instructions
- `claude/orgs/{org}/mcp-{org}.json` -- per-org MCP server config
- `globals/base/globals.sh` -- private base globals script
- `globals/orgs/globals.{org}.sh` -- per-org globals scripts
- `macos/base/set-defaults.sh` -- private base macOS defaults
- `macos/orgs/{org}/set-defaults.sh` -- per-org macOS defaults

## Common Commands

```bash
# Build merged configuration
loadout build

# Dry-run to preview changes
loadout build --dry-run
```
