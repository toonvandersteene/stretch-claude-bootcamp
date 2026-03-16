# Session 7 — Guardrails + Build Session

## Three AI Risks to Know

| Risk | What happens | Your defense |
|------|-------------|-------------|
| **Hallucination** | Claude invents facts or data | Verify numbers and claims before sharing with clients |
| **Infinite loops** | Claude retries the same failure | Cancel and rephrase if Claude is stuck |
| **Unintended actions** | Claude does something you didn't ask for | Use Plan mode. Review before approving actions. |

**The Sorcerer's Apprentice Rule:** Tell Claude what NOT to do, not just what to do.

## What's OK to Share with Claude?

| OK | NOT OK |
|----|--------|
| Public company info | Client revenue/financials under NDA |
| Your own frameworks | Raw prospect lists with PII |
| Anonymized campaign data | Competitive intel under agreement |
| Draft copy and content | Unpublished client pricing |
| General market research | Anything marked confidential |
| | API keys, passwords, tokens — NEVER |

## Safety Net

1. Plan mode before risky actions (Principle 7)
2. Claude drafts, you decide (Principle 1)
3. Only approve permissions Claude actually needs

Full guidelines: see `GUIDELINES.md` in the repo.

## Capstone Brief

- **What to build:** one skill OR one workflow that solves a real recurring growth task
- **Minimum:** SKILL.md file that generates useful output, pushed to repo
- **Stretch:** skill + workflow doc + example output
- **Demo:** 3-4 minutes — show the problem, run the skill, show the output

## Build Session Checklist

- [ ] Pick your recurring growth task
- [ ] Write or refine your SKILL.md
- [ ] Test it in Claude Code
- [ ] Push to the shared repo
- [ ] Prepare 3-min demo
