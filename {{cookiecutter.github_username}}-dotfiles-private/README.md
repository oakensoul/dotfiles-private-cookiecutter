# {{ cookiecutter.github_username }}-dotfiles-private

Private dotfiles layer for the [Loadout](https://github.com/oakensoul/loadout) macOS machine configuration system.

## Overview

This repository is the **private layer** in Loadout's three-layer merge model:

1. **Base** (`dotfiles`) -- universal macOS defaults (public)
2. **Org** -- team/company configs (separate repo, optional)
3. **Private** (this repo) -- personal identity, secrets references, and overrides

Loadout merges these layers at build time. Private layer files override or extend the base layer.

## Directory Structure

```
{{ cookiecutter.github_username }}-dotfiles-private/
├── dotfiles/
│   ├── base/               # Private base dotfiles (merged with public base)
│   │   ├── .zshrc          # Private shell config extensions
│   │   └── .gitconfig      # Private git config extensions
│   └── orgs/
│       └── {{ cookiecutter.primary_org }}/
│           ├── .gitconfig   # Org-specific git identity
│           └── .zshrc       # Org-specific shell config
├── brewfiles/
│   ├── base/
│   │   └── Brewfile        # Private base Homebrew packages
│   └── orgs/
│       └── Brewfile.{{ cookiecutter.primary_org }}  # Org-specific packages
├── claude/
│   ├── base/
│   │   ├── CLAUDE.md       # Private Claude Code instructions
│   │   └── mcp-private.json # Private MCP server config
│   └── orgs/
│       └── {{ cookiecutter.primary_org }}/
│           ├── CLAUDE.md    # Org-specific Claude context
│           └── mcp-{{ cookiecutter.primary_org }}.json  # Org MCP config
├── globals/
│   ├── base/               # Private base global package scripts
│   └── orgs/               # Per-org global package scripts
├── macos/
│   ├── base/               # Private base macOS defaults scripts
│   └── orgs/               # Per-org macOS defaults scripts
├── CLAUDE.md               # Top-level Claude Code context for this repo
└── .gitignore
```

## How It Works

Loadout reads files from this repo at well-known paths and merges them with the base layer:

- **dotfiles/** -- files are layered on top of the base dotfiles during `loadout build`
- **brewfiles/** -- Brewfile fragments are concatenated and run with `brew bundle`
- **claude/** -- CLAUDE.md files are concatenated; MCP JSON files are deep-merged
- **globals/** -- scripts are executed during `loadout globals`
- **macos/** -- `set-defaults.sh` scripts are run during `loadout macos`

## Usage

### Initial Setup

```bash
# Clone to the location loadout expects
git clone git@github.com:{{ cookiecutter.github_username }}/{{ cookiecutter.github_username }}-dotfiles-private.git ~/.dotfiles-private

# Run loadout to merge layers
loadout build
```

### Adding Secrets References

Use 1Password CLI (`op://`) references instead of hardcoded values:

```bash
# Example: set a token via 1Password
export GITHUB_TOKEN=$(op read "{{ cookiecutter.github_token_op_path }}")
```

### Adding a New Org

Create the org directory skeleton:

```bash
mkdir -p dotfiles/orgs/myorg
mkdir -p claude/orgs/myorg
# Add Brewfile.myorg to brewfiles/orgs/
# Then configure loadout with: loadout config --add-org myorg
```

## Links

- [Loadout](https://github.com/oakensoul/loadout) -- the build tool
- [dotfiles](https://github.com/oakensoul/dotfiles) -- public base layer
