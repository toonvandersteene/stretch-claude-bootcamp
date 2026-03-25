# Session 6 — MCPs + Guardrails

## What Are MCPs

Plugins that let Claude Code read and write to external tools.

**Skills = WHAT Claude does. MCPs = WHERE Claude accesses data.**

| MCP | What Claude can do |
|-----|-------------------|
| Notion | Read pages, create entries, update databases |
| Gmail | Read, draft, and send emails |
| Google Calendar | Check availability, create events |

## AI Safety — Three Risks

| Risk | What happens | Prevention |
|------|-------------|------------|
| **Hallucination** | Claude invents facts or numbers | Always verify claims and data |
| **Infinite loops** | Claude retries the same failing approach | Watch for repeated attempts, stop it |
| **Unintended actions** | Claude sends instead of drafts | Define what NOT to do in CLAUDE.md |

## Safety Rules

**Your safety net:**
1. Plan mode before risky actions
2. Claude drafts, you decide — review before sending
3. Least privilege — only approve what's needed

**OK to share:** Public info, your frameworks, anonymized data, drafts, market research

**NOT OK:** Client financials under NDA, raw prospect lists with PII, competitive intel under agreement, unpublished pricing, anything confidential, API keys/passwords

## Combination Ideas

| MCP + Skill | What it does |
|-------------|-------------|
| Notion + `/icp-builder` | Pull client data, generate ICP, save back to Notion |
| `/experiment-brief` + Gmail | Generate brief, draft client email proposing the experiment |
| Calendar + Notion | Check meeting schedule, update project page with meeting log |

## When Claude Asks for Permission

Approve it — it's asking your permission to access a tool. This is expected and safe.

## Homework

Use Claude + MCP once this week for real work. Come to Session 7 with your capstone idea.
