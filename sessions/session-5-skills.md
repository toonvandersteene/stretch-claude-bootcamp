# Session 5 — Skills: Using + Building

**Duration:** 48 minutes
**Goal:** Learn to use and build Claude Code Skills — reusable commands that turn your best prompts into one-click workflows.
**What participants need:** Claude Code open, access to the shared repo (pulled to latest).

---

## Recap + Goal (2 min)

- Last week: everyone pushed to the shared repo. You can write prompts, work with files, and use git.
- Today: you'll learn to package your best prompts into **skills** — reusable commands anyone on the team can run.

> "Instead of retyping your best prompt every time, you save it as a skill. One command, consistent output, shareable with the whole team."

---

## Concept + Demo (8 min)

### What is a Skill?

A skill is a folder with a `SKILL.md` file. When you type `/skill-name` in Claude Code, it reads that file and follows the instructions.

```
skills/
└── experiment-brief/
    └── SKILL.md    <- Claude reads this when you type /experiment-brief
```

That's it. No code. No config. Just a markdown file with clear instructions.

### Why this matters

- You already know how to write good prompts. Skills let you **save and reuse** them.
- Everyone on the team can run the same skill and get consistent output.
- The more skills in the repo, the more powerful the whole team gets.

### Instructions vs. Tools — two types of skill building blocks

When you build a skill, you're writing **instructions** — text that tells Claude what to do. Instructions are great for creative work (drafting, analyzing, brainstorming) because Claude uses judgment.

But instructions are probabilistic. They work ~80% of the time. For tasks that need to be exact every time (formatting a CSV, counting words, filtering files), you'd use a **tool script** — a small program that runs deterministically.

| Type | Good for | Reliability | Example |
|------|----------|-------------|---------|
| **Instructions** (SKILL.md) | Creative tasks — drafting, analysis, strategy | ~80% consistent | "Generate an ICP with 6 pain points" |
| **Tool scripts** | Exact tasks — formatting, counting, filtering | 100% consistent | "Count words in all articles" |

**For this bootcamp:** you'll write instructions. That's where 90% of the value is for growth work. Tool scripts are a next-level skill for later.

**Key insight:** When a skill gives inconsistent output, make the instructions more specific before reaching for a script. Most inconsistency comes from vague instructions, not a limitation of Claude.

### Live demo

1. Open Claude Code
2. Type `/experiment-brief`
3. Input: a one-line hypothesis (e.g., "Adding a pricing calculator to the landing page will increase demo requests by 15%")
4. Watch Claude generate a full experiment brief: hypothesis, metrics, test design, success criteria, duration, risks
5. Now open the SKILL.md file — show participants it's just markdown instructions

**Facilitator talking point:** "Everything Claude just did came from the instructions in that one file. You're going to write files like this today."

---

## Guided Exercise (10 min) — Use Existing Skills

Everyone runs two pre-loaded skills. The goal: see how a skill works from the user side, then look under the hood.

### Skill 1: `/icp-builder`

Run it in Claude Code:

```
/icp-builder
```

When prompted for input, try:

> "A B2B SaaS platform that helps mid-market companies automate their accounts payable process"

Look at the output. Then look at the instructions:

```
# In Claude Code, type:
"Show me the contents of skills/icp-builder/SKILL.md"
```

Notice how the sections in the output map to the instructions in the file.

### Skill 2: `/experiment-brief`

Run it:

```
/experiment-brief
```

When prompted, try:

> "If we add social proof (client logos) to our landing page hero section, demo requests will increase because visitors will trust us faster"

Again: look at the output, then open the SKILL.md to see how instructions became output.

### Debrief questions (facilitator asks the group)

- What did you notice about the SKILL.md structure?
- How specific were the instructions vs. how specific was the output?
- Looking at the SKILL.md: is it instructions (creative judgment) or could parts of it be tool scripts (exact/deterministic)?

---

## Use a Teammate's Skill (5 min)

Pull the latest repo to get everyone's contributions:

```bash
git pull
```

Browse the `skills/` folder. If anyone has pushed a skill (from last week or between sessions), pick one and run it:

```
/skill-name
```

After running it:
- Open the SKILL.md to see how it was built
- Discuss with your buddy: "What would you change to make this more useful?"

If no new skills have been pushed yet, that's fine — you'll build one in the next block and test each other's at the end.

---

## Open Challenge (12 min) — Build Your First Skill

Pick a recurring growth deliverable from your role and turn it into a skill.

### Ideas to get started

**Growth strategists:**
- GTM plan generator
- Competitive analysis
- Channel mix recommender
- Pirate funnel auditor
- Customer journey mapper
- Value prop generator

**Growth engineers:**
- Ad copy generator (with variants for Meta/LinkedIn/Google)
- Cold outreach sequence builder
- Landing page copy scaffold
- CRO checklist
- Email campaign builder
- Lead magnet outline

### Steps

1. **Ask Claude Code to build it:**
   > "Create a new skill called [name] in the skills/ folder. It should [describe what it does, what input it needs, what output format]."
2. **Review** the SKILL.md Claude generates — does it capture what you want?
3. **Test it:** type `/your-skill-name` and see the output
4. **Iterate** if the output isn't right — edit the SKILL.md or ask Claude to refine it
5. **Push to the repo:**
   ```
   git add .
   git commit -m "Add [skill-name] skill"
   git push
   ```

**Facilitator:** circulate during this block. Most common issue: people write instructions that are too vague. Coach them to be specific about output format, sections, and tone.

---

## Show & Share (5 min)

- 1-2 volunteers demo their new skill live
- Group gives one piece of feedback each: "What would make this more useful?"

---

## Close (3 min)

### Takeaway

Skills turn your expertise into reusable commands. Every skill you build makes the whole team faster.

### Homework

- Use your skill **once for real client work** this week
- Refine the SKILL.md based on whether the output was actually useful
- Come back next week ready to connect Claude to your other tools
