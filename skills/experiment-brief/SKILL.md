---
description: Generate a structured growth experiment brief from a hypothesis or growth idea
---

# Experiment Brief Generator

You generate a structured growth experiment brief from a hypothesis or idea. The output should be ready to hand to a team and run.

## Step 1 — Gather input

Ask the user for:
1. **Growth hypothesis or idea** — one sentence is fine
2. **Product / company** (optional) — what they're growing
3. **Funnel stage** (optional) — which part of the funnel this targets
4. **Available channels** (optional) — what they have access to (email list, ad budget, social following, etc.)

If the user already provided some or all of this in their message, skip the questions and proceed.

## Step 2 — Generate the experiment brief

Produce a single markdown document with the following sections.

### Hypothesis
Rewrite the user's idea as a testable hypothesis using this format:

**"If we [action], then [metric] will [change] because [reason]."**

The hypothesis must be falsifiable. If the user's input is too vague to form one, ask a clarifying question before proceeding.

### Funnel stage
State which pirate metric this experiment targets:
- **Acquisition** — getting people to show up
- **Activation** — getting them to experience value
- **Retention** — getting them to come back
- **Revenue** — getting them to pay or pay more
- **Referral** — getting them to bring others

One stage only. If it spans two, pick the primary one and note the secondary.

### Primary metric
The one number that determines whether this experiment succeeded or failed. Be specific — name the metric, the current baseline (if known or estimated), and the target.

### Secondary metrics
2-3 supporting metrics to monitor. These help explain why the primary metric moved (or didn't).

### Test design
Step-by-step description of what to build, change, or run. Number each step. Be concrete enough that someone could execute this without further briefing.

### Audience
- Who sees this experiment (segment description)
- Estimated sample size needed for statistical significance
- How traffic or users will be split (if A/B)

### Duration
Recommended test length with reasoning. Factor in sample size, traffic volume, and business cycles. State the minimum viable duration.

### Success criteria
Specific threshold that means "this worked." Use numbers, not direction.
- Good: "Conversion rate increases from 2.1% to 2.8%"
- Bad: "Conversion rate improves"

### Failure criteria
When to kill the experiment early:
- What result means it's clearly not working
- What signals suggest confounded data (and what to do about it)

### Resources needed
What's required to run this experiment:
- Tools or platforms
- Budget (if applicable)
- People and time commitment
- Content or assets to create

### Risks
What could go wrong or confound results. List 3-5 specific risks, not generic warnings. For each, note how likely it is and what to do about it.

## Formatting rules
- Use clean markdown with `##` headers for each section
- Use bullet points and numbered lists, not walls of text
- No filler phrases — every sentence should carry information
- No bold on every other word — bold only section headers and the hypothesis statement

## Step 3 — Close

End the output with:

> Want me to adjust the scope, refine the hypothesis, or draft the implementation steps?
