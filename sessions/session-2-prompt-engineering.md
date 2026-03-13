# Session 2 — Prompt + Context Engineering

**Duration:** 45 minutes
**Format:** Before/after exercise + context loading test
**What you need:** Laptop with access to [claude.ai](https://claude.ai), a real client brief or project document

---

## Recap + Goal (2 min)

Last week: everyone used Claude for a growth task.

**Goal for today:** learn to write prompts that get consistently good output, and understand why context changes everything.

---

## Concept + Demo (8 min)

### Bad prompt, bad output

Start with this prompt:

> "Write me some LinkedIn ad copy"

Show the output. It is generic and useless. This is what happens without structure.

### Introduce the RTCF framework

| Letter | Stands for | What it means |
|--------|-----------|---------------|
| **R** | Role | Who is Claude in this task? |
| **T** | Task | What exactly should it produce? |
| **C** | Context | What background info does it need? |
| **F** | Format | What should the output look like? |

### Same request with RTCF

> "You are a growth strategist at a B2B consultancy. Write 3 LinkedIn ad variants for [ICP: Heads of Marketing at scale-ups, 50-200 employees]. Value prop: [specific benefit]. Tone: direct, no jargon. Format: headline (max 70 chars) + body (max 150 chars) + CTA."

Show the output. It is specific and usable. Same tool, different input, completely different result.

### Context engineering

**The mental model:**
- The LLM is a CPU
- Context is RAM
- You are the OS

The more relevant context you load into the conversation, the better the output gets.

**Demo:** Run the same prompt twice:
1. WITHOUT a client brief attached — output is generic
2. WITH a client brief attached — output references real details from the brief

Compare the two side by side. The difference is obvious.

---

## Guided Exercise (15 min) — Before/After

### Step 1: Write a bad prompt

Pick a growth task you do weekly. Write the laziest possible prompt for it. Run it. Look at the generic output.

### Step 2: Rewrite with RTCF

Apply the framework. Run it. Compare.

**Examples to try:**

**Bad:** "Write an experiment brief"
**Good:** "You are a growth engineer designing a conversion experiment. Write an experiment brief for: hypothesis [X], targeting [ICP], measuring [metric]. Format: hypothesis statement, test design, success criteria, duration, risks."

**Bad:** "Analyze my funnel"
**Good:** "You are a growth analyst at a B2B consultancy. Here is a pirate funnel for [client]: [paste numbers]. Identify the weakest stage, explain why, and recommend 3 specific experiments to improve it. Format: table of funnel stages + analysis + recommendations."

**What to notice:** the RTCF version does not just sound better — it produces output you can actually use.

---

## Open Challenge (12 min) — Context Loading Test

### Part 1: With context
1. Upload a real client brief or project document to Claude
2. Ask Claude to generate GTM recommendations based on the document

### Part 2: Without context
1. Open a new conversation (no document attached)
2. Ask the exact same question

### Compare
- How much more specific is the output with context?
- What details does the context-loaded version include that the other one misses?

**Discussion question:** What does this teach us about how to work with Claude day to day?

**Key insight:** loading context is not optional. It is the difference between generic and useful.

---

## Show & Share (5 min)

1-2 people show their before/after prompt comparison.

**Question to ask:** What was the single biggest difference between the bad prompt and the RTCF prompt?

---

## Close (3 min)

### Takeaway

RTCF + context loading = consistently better output. The prompt IS the skill. A good prompt is reusable — write it once, use it every week.

### Homework

Write 3 RTCF prompts for tasks you do weekly. Examples:
- Experiment brief
- ICP draft
- Campaign analysis
- Ad copy
- Client update

Save them somewhere accessible. We will use them in later sessions.
