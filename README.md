# dotfiles-private-cookiecutter

A [Cookiecutter](https://cookiecutter.readthedocs.io/) template for scaffolding a **Loadout dotfiles-private** repository -- the private layer in the Loadout macOS machine configuration system.

## What This Creates

A fully structured `dotfiles-private` repository with the correct directory layout that [Loadout](https://github.com/oakensoul/loadout) expects, including:

- **dotfiles/** -- private shell and git config overlays (base + per-org)
- **brewfiles/** -- private Homebrew package lists (base + per-org)
- **claude/** -- private Claude Code instructions and MCP server configs
- **globals/** -- private global package install scripts
- **macos/** -- private macOS defaults scripts
- Pre-filled git identity for your primary org
- Proper `.gitignore` with security patterns
- `CLAUDE.md` with path contract documentation

## Prerequisites

- Python 3.8+
- [Cookiecutter](https://cookiecutter.readthedocs.io/):
  ```bash
  pip install cookiecutter
  # or
  brew install cookiecutter
  ```

## Usage

```bash
cookiecutter gh:oakensoul/dotfiles-private-cookiecutter
```

You will be prompted for:

| Variable | Description | Default |
|---|---|---|
| `github_username` | Your GitHub username | `your-github-username` |
| `git_name` | Your full name for git commits | `Your Name` |
| `git_email` | Your email for git commits | `you@example.com` |
| `primary_org` | Name of your primary org | `personal` |
| `additional_orgs` | Comma-separated extra orgs | (empty) |
| `include_devbox_presets` | Include devbox config dirs | `no` |
| `include_canvas_config` | Include canvas config dirs | `no` |
| `github_token_op_path` | 1Password path for GitHub token | `op://Personal/GitHub Token/credential` |

### After Generation

```bash
cd <username>-dotfiles-private

# Create a private GitHub repo and push
gh repo create <username>/dotfiles-private --private --source=. --push

# Clone to the location loadout expects
# (on the target machine)
git clone git@github.com:<username>/dotfiles-private.git ~/.dotfiles-private

# Build merged configuration
loadout build
```

## Loadout Ecosystem

This template is part of the [Loadout](https://github.com/oakensoul/loadout) macOS configuration system:

- [loadout](https://github.com/oakensoul/loadout) -- the build tool that merges layers
- [dotfiles](https://github.com/oakensoul/dotfiles) -- public base layer (universal macOS defaults)
- **dotfiles-private** (scaffolded by this template) -- private layer (identity, secrets refs, overrides)

## License

MIT
