# Session 6 — MCPs: Connecting Claude to Your Tools

**Duration:** 45 minutes
**Goal:** Connect Claude Code to external tools (Notion, Gmail, Calendar) so it can read and write across your stack — not just generate text.
**What participants need:** Claude Code open, MCP settings pre-configured by facilitator, access to at least one connected tool (Notion/Gmail/Calendar).

---

## Recap + Goal (2 min)

- Last week: everyone built a skill and pushed it to the repo. You can now create reusable commands.
- Today: you'll connect Claude to your actual tools. Claude goes from "smart text tool" to "tool that works across your stack."

> "Until now, Claude could only read and write files. After today, it can read your Notion pages, draft your emails, and check your calendar."

---

## Concept + Demo (8 min)

### What are MCPs?

MCP = Model Context Protocol server. Think of them as **plugins** that let Claude Code read and write to external tools.

**Mental model:** Skills tell Claude WHAT to do. MCPs give Claude access to WHERE your data lives.

### Available MCPs

| MCP | What Claude can do |
|-----|-------------------|
| Notion | Read pages, create entries, update databases |
| Gmail | Read, draft, and send emails |
| Google Calendar | Check availability, create events |

### Live demo — multi-step workflow

Watch a workflow that crosses three tools without leaving Claude Code:

1. **"Pull the project brief for [client] from Notion"**
   - Claude reads the Notion page and shows the content
2. **"Generate a growth recommendation based on this brief"**
   - Claude uses the Notion content as context to write recommendations
3. **"Draft a follow-up email to the client with these recommendations"**
   - Claude creates a Gmail draft with the recommendations formatted for the client

**Facilitator talking point:** "Three tools. One conversation. No copy-pasting between tabs. That's what MCPs do."

---

## Guided Exercise (15 min) — Set Up + First MCP Task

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

## Open Challenge (12 min) — Combine MCP + Skill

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

### Takeaway

MCPs turn Claude from a writing tool into a workflow tool. Skills + MCPs = automated growth workflows that cross your entire stack.

### Homework

- Use Claude + an MCP **once this week for real work** (not a test — actual client or project work)
- Note what worked and what didn't — bring observations to next week's session
- Next week: guardrails (what's safe to share) + build time for Demo Day
