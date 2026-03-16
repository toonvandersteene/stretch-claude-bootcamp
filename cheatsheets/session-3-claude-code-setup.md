# Session 3 — Claude Code + Terminal Setup

## What Is Claude Code

Claude in your terminal. It can read files, write files, run commands, and connect to external tools.

## When to Use Console vs. Code

| Use Console (claude.ai) | Use Claude Code (terminal) |
|---|---|
| Quick questions | Working with local files |
| One-off drafts | Multi-step tasks |
| Brainstorming | Generating multiple deliverables |
| No setup needed | Connecting to tools (MCPs) |

## Terminal Basics

- **Open Terminal:** `Cmd+Space` → type "Terminal" → `Enter`
- You are always "in" a folder. Type `pwd` to see where.
- `ls` = list files in current folder
- `cd ~/Projects/stretch-claude-bootcamp` = go to bootcamp folder

## Install Claude Code

```bash
npm install -g @anthropic-ai/claude-code
```

> If `npm` not found: install Node.js first from [nodejs.org](https://nodejs.org)

## Start Claude Code

```bash
cd ~/Projects/stretch-claude-bootcamp
claude
```

You're now in a conversation with Claude — inside your project folder.

## First Things to Try

| What to type | What happens |
|---|---|
| `Read the README and tell me what this repo is about` | Claude reads the file and summarizes it |
| `List all skills in the skills/ folder` | Claude scans the directory and explains what's there |
| `Draft a cold outreach sequence for [ICP]` | Claude writes a multi-step sequence as a file |
| `Create a prompt template for competitive analysis` | Claude generates a reusable .md file |

## Key Differences From Console

- Claude Code **sees your files** — no need to paste content
- Claude Code **can write files** — it saves directly to your project
- Claude Code **runs commands** — git, scripts, file operations
- You talk to it in **plain English**, same as the console

## Plan Mode (Principle 7)

Before complex tasks, press **Shift+Tab** or type `/plan`:
- Claude shows its plan before executing
- You approve, adjust, or reject
- Cheaper than letting Claude build the wrong thing

## Session Management

| Command | When | What it does |
|---------|------|-------------|
| `/clear` | Switching tasks | Fresh start, wipes conversation |
| `/compact` | Same task, long conversation | Compresses context, keeps working |
| `/plan` or `Shift+Tab` | Before complex tasks | Shows plan before executing |

**Token tip:** Plan before building. Clear between tasks. This keeps costs down and output quality up.
