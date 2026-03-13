# Session 4 — GitHub Basics

## What Is GitHub

A shared folder with version history. Everyone can add to it, nothing gets lost.

## Key Concepts

| Concept | One-liner |
|---|---|
| **Repository** | A shared project folder (this bootcamp repo is one) |
| **Commit** | A save point — a snapshot of your changes with a message |
| **Push** | Upload your commits to GitHub so others can see them |
| **Pull** | Download the latest changes from GitHub |
| **Branch** | Your own copy to work on without affecting others |

## Essential Commands

```bash
# First time only — clone the repo
git clone https://github.com/stretchinnovation/stretch-claude-bootcamp.git
cd stretch-claude-bootcamp

# Before you start working — get latest changes
git pull

# After you've made changes
git add .
git commit -m "Add my prompt template for ICP building"
git push
```

## If Something Goes Wrong

Ask Claude Code. Type:

```
I tried to push but got an error. Here's what happened: [paste error]
```

Claude will explain the error and give you the exact command to fix it.

## Fallback: GitHub Desktop

If the terminal feels like too much, download the GUI app:
**[desktop.github.com](https://desktop.github.com)**

Same functionality, visual interface. No commands needed.

## Today's Tasks

- [ ] Clone the repo
- [ ] Add your name to CONTRIBUTORS.md
- [ ] Push
- [ ] Create a prompt template in `prompts/`
- [ ] Push again
