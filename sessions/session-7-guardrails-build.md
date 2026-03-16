# Session 7 — Guardrails + Build Session

**Duration:** 50 minutes
**Goal:** Cover practical AI safety guidelines for client work, then use the remaining time to build and polish your Demo Day deliverable.
**What participants need:** Claude Code open, repo pulled to latest, a task in mind for their capstone skill/workflow.

---

## AI Safety + Guardrails (10 min)

Not a compliance lecture — practical safety rules for growth consultants using AI agents.

### The three things that go wrong with AI

| Risk | What happens | Real example |
|------|-------------|--------------|
| **Hallucination** | Claude invents facts, data, or sources that don't exist | "Your client's market grew 34% last year" — except it didn't. Claude made up the number. |
| **Infinite loops** | Claude keeps trying the same failing approach over and over | Claude attempts to fix a broken file 15 times, burning tokens and producing nothing useful. |
| **Unintended actions** | Claude does something you didn't mean it to | Claude sends a draft email instead of saving it, or deletes a file while "cleaning up." |

### The Sorcerer's Apprentice Problem

When you tell Claude to "automate X," it optimizes for the goal — not for your boundaries. It doesn't know what it SHOULDN'T do unless you tell it.

**Rule:** Define what Claude should NOT do, not just what it should do. "Generate a client update but do NOT send it" is safer than "handle the client update."

### Your safety net

1. **Plan mode before risky actions** — review what Claude will do before it does it (Principle 7)
2. **Review before sending** — Claude drafts, you decide. Nothing goes to a client without your eyes on it.
3. **Least privilege** — only approve the permissions Claude needs. If it asks to do something unexpected, say no and ask why.

### What's OK to share with Claude

- Public company info
- Your own frameworks and templates
- Anonymized campaign data (no names, no emails)
- Draft copy and messaging
- General market research

### What's NOT OK

- Client revenue or financials under NDA
- Raw prospect lists with PII (emails, phone numbers, addresses)
- Competitive intel under agreement
- Unpublished client pricing or deal terms
- Anything marked confidential
- **Never paste API keys, passwords, or tokens into any AI tool**

### The golden rule

> **Claude drafts, you decide.** Always review before sending to clients. You are responsible for everything with your name on it — that's Principle 1.

Full guidelines: see `GUIDELINES.md` in the repo.

---

## Capstone Brief (3 min)

Here's what you're building for Demo Day (Session 8).

### Minimum deliverable

One skill OR one workflow that solves a **real, recurring** growth task. Pushed to the shared repo.

### Stretch goal

Skill + workflow documentation + example output saved in the `examples/` folder.

### Demo format (3-4 minutes per person)

| Time | What you show |
|------|--------------|
| 0:00 - 0:30 | State the problem: "Every week I have to..." or "This always takes me..." |
| 0:30 - 1:30 | Run the skill or workflow live |
| 1:30 - 3:00 | Show the output. Explain what you'd do with it in real work. |
| 3:00 - 4:00 | One piece of feedback + one question from the group |

### This is real

Pick something you actually do every week. If the skill saves you 30 minutes per week, that's the demo. Don't build something impressive but useless.

---

## Build Time (27 min)

Focused build time for your Demo Day deliverable. The goal: have something demo-ready by the end.

### Steps

| Step | Time | What to do |
|------|------|-----------|
| 1. Pick your task | 2 min | What's the one growth task you do most often that Claude could help with? |
| 2. Write or refine your SKILL.md | 10 min | Use Claude Code to help you write it. Be specific about input, output format, sections, tone. |
| 3. Test it | 5 min | Run it, look at the output, refine the instructions. |
| 4. Push to the repo | 3 min | `git add . && git commit -m "Add [skill-name] skill" && git push` |
| 5. Write a workflow doc (optional) | 5 min | If your skill combines multiple steps or uses MCPs, document the full workflow. |
| 6. Practice your demo | 5 min | Walk through the demo format: problem, run it, show output, explain value. |

### Build checklist

Use this to track your progress:

- [ ] Task chosen
- [ ] SKILL.md written
- [ ] Tested in Claude Code
- [ ] Pushed to repo
- [ ] Demo prepared (what problem, what skill does, show output)

### Support

- **Buddy system:** if you're stuck, ask your buddy first
- **Facilitator:** circulates to help with skill design, testing, and git
- **Common issues:**
  - SKILL.md too vague → add specific output sections, format requirements, and examples
  - Skill output inconsistent → add constraints ("always include exactly 5 bullet points" or "output as a markdown table")
  - Git conflicts → facilitator handles these

---

## Close (2 min)

### Homework

- **Polish** your skill or workflow — refine the SKILL.md based on test runs
- **Practice** your 3-minute demo — know what you'll say at each step
- **Next week is Demo Day.** Come ready to show what you built.
