# CLAUDE.md — Private Base Instructions

This file contains private instructions that apply across all orgs. It is merged with the public base CLAUDE.md at build time by loadout.

## Identity

<!-- Add cross-org identity defaults here -->

## Secrets Management

- All secrets are resolved via 1Password CLI (`op://`) references
- Never hardcode tokens, keys, or credentials in any file

## Private MCP Servers

Private MCP server configuration is defined in `mcp-private.json` (this directory) and per-org configs in `claude/orgs/<org>/`.

## Cross-Org Conventions

<!-- Add private conventions that apply to all orgs here -->

## Notes

<!-- Add any private context for Claude that spans all orgs -->
