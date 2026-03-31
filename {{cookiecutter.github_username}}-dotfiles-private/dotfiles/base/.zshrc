# ~/.zshrc — Private base shell configuration
# This file is merged with the public base .zshrc by loadout at build time.
#
# Use this for private shell config that applies across all orgs:
# - Private PATH additions
# - Environment variables (use `op read` for secrets)
# - Private aliases and functions
#
# Examples:
#
#   # Add a private bin directory
#   [[ -d "$HOME/.private-bin" ]] && export PATH="$HOME/.private-bin:$PATH"
#
#   # 1Password-backed environment variable
#   export GITHUB_TOKEN=$(op read "op://Personal/GitHub Token/credential")
#
#   # Private alias
#   alias myserver='ssh user@myserver.example.com'
