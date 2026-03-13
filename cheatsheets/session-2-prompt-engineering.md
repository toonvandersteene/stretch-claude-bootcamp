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
| "Write me some LinkedIn ads" | "You are a growth marketer for a B2B consultancy. Write 3 LinkedIn ad variants targeting Heads of Marketing at scale-ups (50-200 employees). Value prop: cut pipeline review time by 40%. Format: headline (max 70 chars), body (max 150 chars), CTA. Tone: direct, no buzzwords." |

The difference: Role, Task, Context, and Format are all explicit.

## Context Engineering Mental Model

> The LLM is a **CPU**. Context is **RAM**. You are the **OS**.

- The model can only work with what's loaded into context
- Your job: decide what information to load, in what order, with what priority
- More relevant context = better output. Irrelevant context = noise.

## How to Load Context

- **Paste documents** — briefs, transcripts, data, competitor pages
- **Describe the situation** — who the audience is, what stage they're at, what's been tried
- **Specify constraints** — word count, tone, what to avoid, must-include points

## Quick Reference: What to Include in Any Prompt

- [ ] **Who you are** — your role, your company, your expertise level
- [ ] **What you need** — the specific deliverable
- [ ] **Who it's for** — the audience, their level, their concerns
- [ ] **What format** — table, bullets, paragraphs, slide deck, email
- [ ] **What constraints** — length, tone, things to avoid, must-haves
