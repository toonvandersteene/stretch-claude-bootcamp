# Session 4 — GitHub + The Shared Repo

## What Is GitHub

A shared folder with version history. Everyone can add to it, nothing gets lost.

## Five Terms You Need

| Term | What it means | Analogy |
|------|--------------|---------|
| **Repository (repo)** | The shared project folder | Google Drive folder with version history |
| **Clone** | Download a copy to your computer | "Download folder" |
| **Commit** | Save a snapshot of your changes | "Save" with a description |
| **Push** | Upload your changes so everyone can see them | "Sync to cloud" |
| **Pull** | Download everyone else's latest changes | "Refresh" |

That is everything. Git has hundreds of features — we use five.

## The Flow

```bash
# First time only
git clone https://github.com/stretchinnovation/stretch-claude-bootcamp.git
cd stretch-claude-bootcamp

# Before you start working
git pull

# After you make changes
git add .
git commit -m "Add [description]"
git push
```

## Repo Structure

| Folder | What is in it |
|--------|--------------|
| `skills/` | Team skills — reusable commands (SKILL.md files) |
| `prompts/` | Prompt templates by type (strategy, execution, data, client-comms) |
| `cheatsheets/` | One-page reference per session |
| `examples/` | Example outputs for reference |
| `workflows/` | Multi-step workflow documentation |

Also read `GUIDELINES.md` — the team's rules for what to share and not share with Claude.

## Creating a Prompt Template

In Claude Code:

> "Create a prompt template for [describe a growth task] and save it as prompts/strategy/[name].md"

Use `prompts/strategy/` for strategic tasks (ICP, GTM, positioning) or `prompts/execution/` for execution tasks (ads, emails, experiments).

Then push it:

```bash
git add .
git commit -m "Add [template name] prompt template"
git push
```

## If Something Goes Wrong

| Problem | Fix |
|---------|-----|
| Push fails | Run `git pull` first, then `git push` again |
| Merge conflict | In Claude Code: "There is a merge conflict. Help me resolve it." |
| Lost in terminal | `pwd` to see where you are, `ls` to see files |

## Session Checklist

- [ ] Clone the repo
- [ ] Add your name to CONTRIBUTORS.md
- [ ] Push
- [ ] Create a prompt template in `prompts/`
- [ ] Push again
- [ ] Pull and try a teammate's template

## Homework

Browse the repo this week. Read 3 templates others pushed. Think: which would you use? What would you improve?
