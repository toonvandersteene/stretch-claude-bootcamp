# Session 4 — GitHub + The Shared Repo

**Duration:** 47 minutes
**Format:** Walkthrough + collaborative exercise
**What you need:** Laptop with Claude Code installed, GitHub account (create one at [github.com](https://github.com) before the session if you do not have one)

---

## Recap + Goal (2 min)

Last week: everyone has Claude Code running with a CLAUDE.md file.

**Goal for today:** connect to the shared repo. By the end of this session, everyone has pushed something to it.

---

## Concept + Demo (8 min)

### What is GitHub

A shared folder with version history. Everyone can add to it, nothing gets lost.

### Why it matters for us

We are building a shared library of skills and templates. Instead of everyone having their own prompts in random docs, we have one place where everyone contributes and everyone benefits.

Every template you add makes the whole team faster.

### Key concepts

| Term | What it means | Analogy |
|------|--------------|---------|
| **Repository (repo)** | The shared folder | A Google Drive folder, but with version history |
| **Clone** | Download a copy to your computer | "Download folder" |
| **Commit** | Save a snapshot of your changes | "Save" with a description |
| **Push** | Upload your changes so everyone can see them | "Sync to cloud" |
| **Pull** | Download everyone else's latest changes | "Refresh" |

That is everything you need. Git has hundreds of features — we use five.

### Live demo

1. Clone the repo
2. Open a file
3. Edit it
4. Commit the change
5. Push it
6. Show it appearing on GitHub in the browser

**Facilitator note:** do this slowly. Everyone watches the full flow once before they try it themselves.

---

## Guided Exercise (15 min)

### Part 1: Clone the repo and add your name

Facilitator screen-shares. Everyone follows along.

```bash
# Clone the repo (first time only — skip if you already have it)
git clone https://github.com/stretchinnovation/stretch-claude-bootcamp.git

# Move into the repo folder
cd stretch-claude-bootcamp

# Start Claude Code
claude
```

Inside Claude Code, say:

> "Add my name to CONTRIBUTORS.md — Name: [your name], Role: [your role], Specialty: [your growth specialty]"

Then push the change:

```bash
# Stage all changes
git add .

# Commit with a message
git commit -m "Add [your name] to contributors"

# Push to GitHub
git push
```

**Check:** Open the repo on GitHub in your browser. Does everyone see each other's names appearing?

### Part 2: Explore the repo structure

Before you add your own content, let's tour what's already here.

In Claude Code, type:

> "Show me the folder structure of this repo and explain what each folder is for"

Key folders:

| Folder | What's in it |
|--------|-------------|
| `skills/` | Team skills — reusable commands (SKILL.md files) |
| `prompts/` | Prompt templates organized by type (strategy, execution, data, client-comms) |
| `cheatsheets/` | One-page reference per session |
| `examples/` | Example outputs for reference |
| `workflows/` | Multi-step workflow documentation |

Also look at `GUIDELINES.md` — the team's rules for what to share and not share with Claude.

"This is the library you're building together. Every template and skill you add makes the whole team faster."

### Part 3: Create your first prompt template

Inside Claude Code, say:

> "Create a prompt template for [describe a growth task you do weekly] and save it as prompts/strategy/[name].md"

Use the `prompts/strategy/` folder for strategic tasks (ICP, GTM, positioning) or `prompts/execution/` for execution tasks (ads, emails, experiments).

Then push it:

```bash
git add .
git commit -m "Add [template name] prompt template"
git push
```

### If you hit a merge conflict

This can happen when two people edit the same file at the same time. Do not panic. Run:

```bash
git pull
```

Claude Code can help resolve it. Say: "There is a merge conflict. Help me resolve it."

---

## Open Challenge (12 min)

Pick a growth task you do at least once a week. Write a reusable prompt template using RTCF (from Session 2). Push it to the shared repo.

**Ideas:**

| Category | Template ideas |
|----------|---------------|
| Strategy | ICP generator, competitive analysis, GTM checklist, positioning framework |
| Execution | Ad copy template, cold email sequence, experiment brief, landing page copy |
| Analysis | Funnel analysis, campaign performance review, CRO audit, channel mix |
| Client work | Client update template, kickoff prep, quarterly review structure |

**Goal:** the repo should have at least one template per person by the end of this session.

Use Claude Code to write the template. Include:
- The RTCF prompt itself
- A brief description of when to use it
- Example input (what you would paste/provide)
- What good output looks like

---

## Pull + Use a Teammate's Template (5 min)

Everyone has pushed at least one template. Now use someone else's.

```bash
# Get everyone's latest changes
git pull
```

Browse the `prompts/` folder. Pick a template that someone else pushed. Run it in Claude Code — paste the template into Claude with your own input.

**Discussion:** Did the template work for your use case? What would you change?

This is the point: the repo gets more valuable with every contribution.

---

## Show & Share (5 min)

Browse the repo together — see what everyone pushed.

1-2 people walk through their template:
- What task is it for?
- How did you structure the prompt?
- Would you actually use this next week?

---

## Close (3 min)

### Takeaway

The shared repo is now live. Every template you add makes the whole team better. This is a living resource — it gets more valuable the more people contribute.

### Homework

Browse the repo this week. Read 3 templates that other people pushed. Think about:
- Which ones would you actually use?
- What would you improve?

### What is next

Next week: we turn your best templates into one-command skills.
