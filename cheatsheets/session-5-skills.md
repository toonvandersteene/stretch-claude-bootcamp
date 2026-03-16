# Session 5 — Claude Code Skills

## What is a Skill?

A reusable command in Claude Code. Type `/skill-name` and Claude follows the instructions in the SKILL.md file.

## How It Works

Any folder with a `SKILL.md` file inside `skills/` becomes a command.

```
skills/
└── icp-builder/
    └── SKILL.md    ← this file IS the skill
```

## How to Use a Skill

```bash
cd ~/Projects/stretch-claude-bootcamp
claude
# then type:
/icp-builder
```

## Pre-loaded Skills to Try

| Skill | What it does | Input needed |
|-------|-------------|--------------|
| `/icp-builder` | Full ICP from company description | Company name + what they sell |
| `/experiment-brief` | Growth experiment design | One-line hypothesis |

## How to Build Your Own Skill

1. Create a folder: `skills/your-skill-name/`
2. Create `SKILL.md` inside it
3. Write instructions for Claude: what to ask the user, what to generate, what format
4. Push to repo

## SKILL.md Template

```markdown
---
description: One-line description of what this skill does
---

# Instructions

Ask the user for: [what input you need]

Then generate:
1. [Section 1]
2. [Section 2]
...

Format: [how to format the output]
```

## Instructions vs. Tools

| | Instructions (SKILL.md) | Tool Scripts |
|---|---|---|
| **What** | Text telling Claude what to do | Small programs that run exactly |
| **Good for** | Creative work — drafting, analysis, strategy | Exact tasks — formatting, counting, filtering |
| **Reliability** | ~80% consistent | 100% consistent |
| **This bootcamp** | Yes — this is what you'll build | Later — next-level skill |

**Rule of thumb:** If the output is inconsistent, make your instructions more specific first.

## Skill Ideas

**For growth strategists:**
- GTM planner
- Competitive analysis
- Channel mix recommender
- Pirate funnel auditor
- Customer journey mapper

**For growth engineers:**
- Ad copy generator (Meta/LinkedIn/Google)
- Cold outreach sequence
- Landing page copy scaffold
- CRO checklist
- Email campaign builder
