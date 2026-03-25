# Session 2 — Prompt + Context Engineering

**Duration:** 48 minutes
**Format:** Before/after exercise + custom instructions + context test
**What you need:** Laptop with access to [claude.ai](https://claude.ai), a real client brief or project document

---

## Recap + Goal (3 min)

Homework check: "Who used Claude this week? What did you try?" 2-3 quick shares.

**Goal for today:** learn to write prompts that get consistently good output, set up custom instructions, and start saving your best prompts.

---

## RTCF Framework (8 min)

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

---

## Context Engineering (5 min)

**The mental model (callback to Session 1):**
- The LLM is a CPU
- Context is RAM
- You are the OS

The more relevant context you load into the conversation, the better the output gets.

**Demo:** Run the same prompt twice:
1. WITHOUT a client brief attached — output is generic
2. WITH a client brief attached — output references real details from the brief

Compare the two side by side. The difference is obvious.

---

## Custom Instructions in Claude Chat (7 min)

### What they are

Custom instructions are persistent rules that Claude follows in every new conversation. You set them once, they apply automatically. No need to repeat yourself at the start of every chat.

### Where to find them

claude.ai → Settings → Custom Instructions (or click your Profile icon → Custom Instructions)

### What to put in them

Think of this as your default briefing to Claude. Include:

- **Your role:** "I am a growth strategist at a B2B consultancy"
- **Output preferences:** "Use tables over prose. Be direct. No filler."
- **Recurring context:** "My clients are typically scale-ups with 50-200 employees"
- **Format rules:** "Always structure output with clear headers and bullet points"

### Live demo

1. Set a custom instruction with the examples above
2. Start a brand new conversation
3. Ask Claude a question — show how the output is already tailored without repeating yourself

### Sharing with your team

Custom instructions are just text. Copy them and share via Slack or a shared doc so the whole team starts from a consistent baseline.

### Preview

In Session 3, we will see a more powerful version of this called CLAUDE.md — same idea, but for Claude Code. It lives in your project and applies automatically every time you open a conversation.

---

## Before/After Exercise (12 min)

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

## Saving Prompts for Reuse (5 min)

### Key insight

Your best prompts are assets. A prompt you wrote once and use every week saves you time every week. Treat them like templates, not throwaway messages.

### How to save

Create a text file — Google Doc, Notion page, or just a plain .md file — with your best prompts organized by task type.

### What to save

The full RTCF prompt + a note about when to use it + what input to provide.

### Template

```
## [Task Name]
**When to use:** [situation]
**Input needed:** [what to paste/provide]
**Prompt:**
[your RTCF prompt]
```

### Preview

In Session 5, we will turn these saved prompts into one-command skills. The prompts you save this week become the raw material.

---

## Context Loading Test (5 min)

### Part 1: With context
1. Upload a real client brief or project document to Claude
2. Ask Claude to generate GTM recommendations based on the document

### Part 2: Without context
1. Open a new conversation (no document attached)
2. Ask the exact same question

### Compare
- How much more specific is the output with context?
- What details does the context-loaded version include that the other one misses?

**Key insight:** loading context is not optional. It is the difference between generic and useful.

---

## Close (3 min)

### Takeaway

RTCF + context loading + custom instructions = consistently better output. The prompt is the skill. Custom instructions make your defaults permanent. Saving prompts makes your best work reusable.

### Homework

1. **Write and save 3 RTCF prompts** for tasks you do weekly. Keep them somewhere accessible — we use them in later sessions.
2. **Set up your custom instructions** in claude.ai before next week.
