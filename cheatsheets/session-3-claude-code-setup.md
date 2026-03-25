# Session 3 — Claude Code + CLAUDE.md

## What Is Claude Code

Claude in your terminal. It can read files, write files, run commands, and connect to external tools.

## When to Use Console vs. Code

| Console (claude.ai) | Claude Code (terminal) |
|---|---|
| Quick one-off questions | Working with local files and folders |
| Simple drafts | Multi-file / multi-step tasks |
| No setup needed | Connecting to tools (Notion, Gmail, etc.) |
| Brainstorming | Building reusable skills |

**Rule of thumb:** if Claude needs to work with YOUR stuff (files, folders, tools), use Code.

## Terminal Basics

- **Open Terminal:** `Cmd+Space` > type "Terminal" > `Enter`
- `pwd` = where am I?
- `ls` = what files are here?
- `cd ~/Projects/stretch-claude-bootcamp` = go to bootcamp folder

## Install Claude Code

```bash
node --version                              # Need v18+
npm install -g @anthropic-ai/claude-code    # Install
cd ~/Projects/stretch-claude-bootcamp       # Go to project
claude                                      # Start
```

> If `npm` not found: install Node.js from [nodejs.org](https://nodejs.org) (LTS version)

## Choosing Models

| Model | Best for | Speed | Cost |
|-------|----------|-------|------|
| **Haiku** | Quick tasks, formatting, simple lookups | Fastest | Lowest |
| **Sonnet** | Most daily work, drafting, analysis | Fast | Medium |
| **Opus** | Complex reasoning, multi-step plans, deep analysis | Slower | Highest |

**In Chat:** click the model name at the top to switch.
**In Code:** type `/model` to change.

**Rule of thumb:** start with Sonnet. Switch to Opus when you need Claude to think harder.

## Plan Mode + Token Management

| Command | When | What it does |
|---------|------|-------------|
| **Shift+Tab** | Before complex tasks | Shows plan before executing (Principle 7) |
| `/clear` | Switching tasks | Wipes conversation, fresh start |
| `/compact` | Same task, long conversation | Compresses context, keeps working |
| `/model` | Need different capability | Switch between Haiku / Sonnet / Opus |

**Token tips:** Plan before building. Clear between tasks. Simple tasks cost little; multi-step builds cost more. Be mindful, not paranoid.

## CLAUDE.md — Your Project Instructions

A markdown file Claude reads automatically at conversation start. Like custom instructions (Session 2), but for Claude Code.

**Where it lives:** root of your project folder. One per project.

**What to include:**

| Section | Example |
|---------|---------|
| Your role | "Growth strategist at Stretch Innovation. Non-technical." |
| Output prefs | "Tables over prose. Be direct. No filler. Always include next steps." |
| Project rules | "All client names must be anonymized." |
| Tools you use | "We use Notion for project management, Gmail for client communication." |
| What NOT to do | "Never send emails without explicit approval." |

## memory.md — Persistent Memory

| | CLAUDE.md | memory.md |
|---|---|---|
| **Who writes it** | You | Claude accumulates it |
| **What it contains** | Instructions and rules | Preferences, decisions, patterns |
| **When it loads** | Every conversation start | Every conversation start |
| **Can you edit it** | Yes | Yes — it is just a file |

Both make Claude smarter about your work over time.

## Homework

Open Claude Code once this week. Do one growth task. Notice how CLAUDE.md shapes the output.
