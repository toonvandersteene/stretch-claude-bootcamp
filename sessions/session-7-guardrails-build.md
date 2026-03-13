# Session 7 — Guardrails + Build Session

**Duration:** 42 minutes
**Goal:** Cover practical AI safety guidelines for client work, then use the remaining time to build and polish your Demo Day deliverable.
**What participants need:** Claude Code open, repo pulled to latest, a task in mind for their capstone skill/workflow.

---

## Guardrails Theory (5 min)

Quick and direct. Not a compliance lecture — practical rules for growth consultants using AI.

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

### The golden rule

> **Claude drafts, you decide.** Always review before sending to clients.

Claude is fast and consistent, but it doesn't know your client relationship, political dynamics, or what was said off the record. You are the quality gate.

### Full guidelines

See `GUIDELINES.md` in the repo for the complete reference. Keep it bookmarked.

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

## Build Time (32 min)

This is the longest unstructured block in the bootcamp. The goal: have something demo-ready by the end.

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
