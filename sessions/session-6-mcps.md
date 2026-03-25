# Session 6 — MCPs + Guardrails: Connect Claude to Your Tools (Safely)

**Duration:** 48 minutes
**Goal:** Connect Claude Code to external tools (Notion, Gmail, Calendar), learn the safety rules for using AI in client work, and combine MCPs with skills into real workflows.
**What participants need:** Claude Code open, MCP settings pre-configured by facilitator, access to at least one connected tool (Notion/Gmail/Calendar).

---

## Recap + Goal (2 min)

- Last week: everyone built a skill and pushed it to the repo. You can now create reusable commands.
- Today: we connect Claude to your actual tools AND cover the safety rules for using AI in client work.

> "Until now, Claude could only read and write files. After today, it can read your Notion pages, draft your emails, and check your calendar — and you'll know exactly what's safe to hand it."

---

## What Are MCPs? (5 min)

MCP = Model Context Protocol server. Think of them as **plugins** that let Claude Code read and write to external tools.

**Mental model:** Skills tell Claude WHAT to do. MCPs give Claude access to WHERE your data lives.

### Available MCPs

| MCP | What Claude can do |
|-----|-------------------|
| Notion | Read pages, create entries, update databases |
| Gmail | Read, draft, and send emails |
| Google Calendar | Check availability, create events |

---

## AI Safety + Guardrails (8 min)

Not a compliance lecture. Practical safety rules for growth consultants using AI agents.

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

1. **Plan mode before risky actions** — review what Claude will do before it does it
2. **Review before sending** — Claude drafts, you decide. Nothing goes to a client without your eyes on it.
3. **Least privilege** — only approve the permissions Claude needs. If it asks to do something unexpected, say no and ask why.

### What's OK to share with Claude

- Public company info
- Your own frameworks and templates
- Anonymized data (no names, no emails)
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

> **Claude drafts, you decide.** Always review before sending to clients. You are responsible for everything with your name on it.

Full guidelines: see `GUIDELINES.md` in the repo.

---

## Live Demo: Multi-Tool Workflow (5 min)

Watch a workflow that crosses three tools without leaving Claude Code:

1. **"Pull the project brief for [client] from Notion"**
   - Claude reads the Notion page and shows the content
2. **"Generate a growth recommendation based on this brief"**
   - Claude uses the Notion content as context to write recommendations
3. **"Draft a follow-up email to the client with these recommendations"**
   - Claude creates a Gmail draft with the recommendations formatted for the client

**Facilitator talking point:** "Three tools. One conversation. No copy-pasting between tabs."

---

## Guided Exercise: First MCP Task (10 min)

MCP settings are pre-configured. Everyone picks **one path** to start with.

### Path A: Notion

Ask Claude Code:

> "Pull the project page for [client/project] from Notion and summarize the current status with next steps"

What to look for: Claude reads the actual Notion page content and structures a summary from it.

### Path B: Gmail

Ask Claude Code:

> "Draft a personalized outreach email to a [role] at a [company type] about [topic]. Make it specific to their likely pain points."

What to look for: Claude creates an actual Gmail draft you can review and send.

### Path C: Calendar

Ask Claude Code:

> "Check my calendar for next week and find 3 open 30-minute slots. Then draft a meeting invite message for a client call about [topic]."

What to look for: Claude reads your real calendar data and finds actual open slots.

### Authorization

When Claude asks for MCP authorization: **approve it**. It's asking permission to access your tool. This is expected.

### Troubleshooting

- If the MCP doesn't connect: flag the facilitator. Don't spend time debugging.
- Buddy system applies: if your buddy got it working and you didn't, pair up and work from their machine while the facilitator helps.

---

## Combine MCP + Skill (10 min)

Now combine skills (Session 5) with MCPs. This is where it gets powerful.

### Combination ideas

- **Notion + ICP builder:**
  "Pull [client] data from Notion, run `/icp-builder`, save the ICP back to Notion"

- **Experiment brief + Gmail:**
  "Run `/experiment-brief` for [hypothesis], then draft an email to the client proposing this experiment"

- **Cold outreach + Gmail:**
  "Run `/cold-outreach-sequence` for [ICP], then create Gmail drafts for each email in the sequence"

- **Calendar + Notion:**
  "Check my calendar for meetings with [client] this month, then update the Notion project page with a meeting log"

### Steps

1. Pick a combination that matches your actual work
2. Run it in Claude Code — let Claude chain the steps together
3. Review the output at each step
4. Push any new workflows or notes to the repo

**Facilitator:** this block is where people see the real value. Help them pick combinations that match tasks they actually do every week.

---

## Show & Share (5 min)

- 1-2 volunteers show their MCP + skill combination live
- Focus on: what real task does this replace? How much time does it save?

---

## Close (3 min)

### Capstone preview

Next week is build time. Between now and then, think about what recurring task you want to automate. The goal: build something boring that saves you 30 minutes a week.

### Homework

- Use Claude + an MCP **once this week for real work** (not a test — actual client or project work)
- Note what worked and what didn't
- Come to next session with a capstone idea: one task you do every week that Claude could handle
