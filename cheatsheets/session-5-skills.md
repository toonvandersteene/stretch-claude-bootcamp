# Session 5 — Skills: Using + Building

## What Is a Skill

A folder with a SKILL.md file. Type `/skill-name` in Claude Code → Claude reads the file and follows the instructions.

```
skills/
└── experiment-brief/
    └── SKILL.md    ← Claude reads this when you type /experiment-brief
```

No code. No config. Just a markdown file with clear instructions.

## Pre-loaded Skills to Try

| Skill | What it does | Try with |
|-------|-------------|----------|
| `/icp-builder` | Generates a structured ICP | "B2B SaaS helping mid-market companies automate accounts payable" |
| `/experiment-brief` | Creates a full experiment brief | "Adding social proof to hero section will increase demo requests" |

After running: open the SKILL.md to see how instructions became output.

## Build Your First Skill

In Claude Code:

> "Create a new skill called [name] in the skills/ folder. It should [what it does, what input it needs, what output format]."

Then test: `/your-skill-name`

Then push:
```bash
git add .
git commit -m "Add [skill-name] skill"
git push
```

## Making Skills Consistent

- Be specific about output sections, format, and tone
- Add constraints: "always include exactly 5 bullet points"
- Include examples of what good output looks like
- When output is inconsistent → make instructions more specific first

## Instructions vs. Tool Scripts

| Type | Good for | Reliability |
|------|----------|-------------|
| **Instructions** (SKILL.md) | Creative tasks — drafting, analysis, strategy | ~80% consistent |
| **Tool scripts** | Exact tasks — formatting, counting, filtering | 100% consistent |

For this bootcamp: you write instructions. That's where 90% of the value is.

## Homework

Use your skill once this week for real client work. Refine the SKILL.md based on the results.
