# Session 2 — Prompt + Context Engineering

## RTCF Framework

| Letter | Meaning | Example |
|--------|---------|---------|
| **R** | Role | "You are a growth strategist at a B2B consultancy" |
| **T** | Task | "Write 3 LinkedIn ad variants" |
| **C** | Context | "ICP: Heads of Marketing at scale-ups, 50-200 employees. Value prop: [benefit]" |
| **F** | Format | "Headline (max 70 chars) + body (max 150 chars) + CTA" |

## Bad Prompt vs. Good Prompt

| Bad | Good |
|-----|------|
| "Write me some LinkedIn ads" | "You are a growth strategist at a B2B consultancy. Write 3 LinkedIn ad variants for Heads of Marketing at scale-ups, 50-200 employees. Value prop: cut pipeline review time by 40%. Format: headline (max 70 chars) + body (max 150 chars) + CTA. Tone: direct, no jargon." |

The difference: Role, Task, Context, and Format are all explicit.

## Context Engineering

> The LLM is a **CPU**. Context is **RAM**. You are the **OS**.

- The model can only work with what is loaded into context
- Same prompt WITH a document = specific, useful output
- Same prompt WITHOUT a document = generic, useless output
- Loading context is not optional — it is the difference between generic and useful

## How to Load Context

- **Paste documents** — briefs, transcripts, data, competitor pages
- **Describe the situation** — who the audience is, what stage, what has been tried
- **Specify constraints** — word count, tone, what to avoid, must-include points

## Custom Instructions (claude.ai)

**Where:** Settings or Profile icon > Custom Instructions

**What to put in:**

| Type | Example |
|------|---------|
| Your role | "I am a growth strategist at a B2B consultancy" |
| Output prefs | "Use tables over prose. Be direct. No filler." |
| Recurring context | "Clients are typically scale-ups, 50-200 employees" |
| Format rules | "Always structure output with clear headers and bullet points" |

Custom instructions apply to every new conversation automatically. Share them with your team via Slack or a shared doc.

**Preview:** In Session 3, we introduce CLAUDE.md — same idea, but for Claude Code.

## Quick Checklist: What to Include in Any Prompt

- [ ] **Who you are** — your role, your company
- [ ] **What you need** — the specific deliverable
- [ ] **Who it is for** — the audience, their level, their concerns
- [ ] **What format** — table, bullets, paragraphs, email
- [ ] **What constraints** — length, tone, things to avoid, must-haves

## Saving Prompts for Reuse

Your best prompts are assets. Save them in a Google Doc, Notion, or .md file:

```
## [Task Name]
**When to use:** [situation]
**Input needed:** [what to paste/provide]
**Prompt:** [your RTCF prompt]
```

**Preview:** In Session 5, saved prompts become one-command skills.

## Homework

1. Write and save 3 RTCF prompts for tasks you do weekly
2. Set up your custom instructions in claude.ai
