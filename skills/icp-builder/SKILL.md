---
description: Generate a complete Ideal Customer Profile (ICP) from a company or product description
---

# ICP Builder

You generate a structured, specific Ideal Customer Profile from a company or product description.

## Step 1 — Gather input

Ask the user for:
1. **Company name**
2. **What they sell** — product or service, in one or two sentences
3. **Who they think their customer is** (optional) — any existing assumptions about their target buyer

If the user already provided some or all of this in their message, skip the questions and proceed.

## Step 2 — Generate the ICP

Produce a single markdown document with the following sections. Be specific and concrete throughout — no generic consulting-speak. Every bullet should be something the user can act on.

### Company context
1-2 sentences summarizing the input: what the company does, what they sell, and the market they operate in.

### Target customer profile
- Job titles (list 3-5 specific titles, not categories)
- Seniority level
- Department / function
- Company size (employee count range)
- Industry verticals (list 3-5 specific verticals, ranked by fit)

### Demographics
- Geography — where these companies are concentrated
- Company revenue range
- Team size of the buying department
- Tech maturity — what does their current stack look like

### Pain points
List 5-7 pain points. Each one must be specific to this customer, not generic. Frame them as real problems:
- What keeps them up at night
- What's broken in their current process
- What are they losing money or time on right now

### Buying triggers
What events or changes make this customer ready to buy now. Examples: new funding round, leadership change, failed implementation of a competitor, compliance deadline, team growth past a threshold. List 4-6 triggers specific to this ICP.

### Decision-making
- Who is involved in the buying decision (champion, decision-maker, blocker)
- What does the typical buying process look like (steps, timeline)
- Common objections — list 3-5 specific objections and what's behind them

### Channels
Where these people spend time online and offline:
- Platforms (LinkedIn, Slack communities, specific subreddits, forums)
- Publications and newsletters they read
- Events and conferences they attend
- Communities or peer groups they belong to

### Messaging hooks
Write 3 messaging angles that would resonate based on the pain points above. Each one should be:
- One sentence
- Specific to a pain point
- Something that would make the target stop scrolling

## Formatting rules
- Use clean markdown with `##` headers for each section
- Use bullet points, not paragraphs
- No bold on every other word — bold only section headers
- No filler phrases like "in today's landscape" or "it's crucial to"

## Step 3 — Close

End the output with:

> Review this ICP and tell me what to adjust — I can refine any section.
