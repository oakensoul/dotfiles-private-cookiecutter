#!/usr/bin/env python3
"""Post-generation hook for dotfiles-private cookiecutter template.

Creates additional org directory skeletons and initializes the git repository.
"""

import os
import subprocess
import sys


def create_org_skeleton(org: str) -> None:
    """Create the full directory skeleton for an org."""
    org = org.strip()
    if not org:
        return

    dirs = [
        os.path.join("dotfiles", "orgs", org),
        os.path.join("claude", "orgs", org),
    ]

    for d in dirs:
        os.makedirs(d, exist_ok=True)

    # dotfiles/orgs/{org}/.gitconfig — empty placeholder
    gitconfig_path = os.path.join("dotfiles", "orgs", org, ".gitconfig")
    if not os.path.exists(gitconfig_path):
        with open(gitconfig_path, "w") as f:
            f.write(f"# [user] identity for {org} org\n")
            f.write("# [user]\n")
            f.write("#     name = Your Name\n")
            f.write("#     email = you@example.com\n")

    # dotfiles/orgs/{org}/.zshrc — empty placeholder
    zshrc_path = os.path.join("dotfiles", "orgs", org, ".zshrc")
    if not os.path.exists(zshrc_path):
        with open(zshrc_path, "w") as f:
            f.write(f"# ~/.zshrc — Org-specific shell configuration for {org}\n")
            f.write(f"# Add {org}-specific shell config here.\n")

    # brewfiles/orgs/Brewfile.{org}
    brewfile_path = os.path.join("brewfiles", "orgs", f"Brewfile.{org}")
    if not os.path.exists(brewfile_path):
        with open(brewfile_path, "w") as f:
            f.write(f"# Brewfile.{org} — Org-specific Homebrew packages\n")

    # claude/orgs/{org}/CLAUDE.md
    claude_md_path = os.path.join("claude", "orgs", org, "CLAUDE.md")
    if not os.path.exists(claude_md_path):
        with open(claude_md_path, "w") as f:
            f.write(f"# CLAUDE.md — {org} Org Instructions\n\n")
            f.write(f"Add {org}-specific Claude Code instructions here.\n")

    # claude/orgs/{org}/mcp-{org}.json
    mcp_path = os.path.join("claude", "orgs", org, f"mcp-{org}.json")
    if not os.path.exists(mcp_path):
        with open(mcp_path, "w") as f:
            f.write('{\n  "mcpServers": {}\n}\n')

    print(f"  Created org skeleton: {org}")


def main() -> None:
    additional_orgs = "{{ cookiecutter.additional_orgs }}"

    if additional_orgs.strip():
        orgs = [o.strip() for o in additional_orgs.split(",") if o.strip()]
        for org in orgs:
            create_org_skeleton(org)

    # Initialize git repository
    try:
        subprocess.run(["git", "init"], check=True, capture_output=True)
        subprocess.run(["git", "add", "."], check=True, capture_output=True)
        subprocess.run(
            ["git", "commit", "-m", "Initial scaffold from dotfiles-private-cookiecutter"],
            check=True,
            capture_output=True,
        )
        print("  Initialized git repository with initial commit.")
    except subprocess.CalledProcessError as e:
        print(f"  Warning: git init/commit failed: {e}", file=sys.stderr)

    print()
    print("Success! Your dotfiles-private repo has been scaffolded.")
    print()
    print("Next steps:")
    print("  1. cd into the generated directory")
    print("  2. Create a private GitHub repo and push:")
    print("       gh repo create <username>/<repo-name> --private --source=. --push")
    print("  3. Clone it to ~/.dotfiles-private on your machine")
    print("  4. Run 'loadout build' to merge with the base layer")
    print()


if __name__ == "__main__":
    main()
