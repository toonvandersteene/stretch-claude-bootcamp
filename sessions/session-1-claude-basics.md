# Session 1 — What is Claude + Why It Matters for Growth

**Duration:** 48 minutes
**Format:** Concept + demo + hands-on + group challenge
**What you need:** Laptop with access to [claude.ai](https://claude.ai)

---

## Recap + Goal (3 min)

Welcome to the Claude Bootcamp.

**Goal for today:** understand how Claude works, see it in action, and use it for a real growth task.

No prior AI experience needed. We start from zero.

**Confidence survey baseline:** rate 1-5 — "How confident are you using AI for growth work?" Write it down. We measure again at the end of the bootcamp.

---

## How an LLM Reasons (10 min)

Claude is a large language model (LLM). Here is what that means in plain language.

### What happens when you type a prompt

Claude predicts the next most likely word, one at a time. It does not "think" the way you do. It generates text based on patterns it learned during training. When you ask it a question, it is not retrieving an answer from a database — it is constructing a response word by word, picking whatever comes next most plausibly.

This is why it is fast at drafting, structuring, and synthesizing. It is also why it can be wrong.

### Context window

Claude reads everything in the conversation at once. Your messages, its replies, any files you attached — all of it sits in what is called the context window. More relevant context = better output.

Think of it like briefing a smart colleague. If you say "write me a value prop," you get something generic. If you paste the client brief, describe the ICP, and include the competitive landscape, you get something useful. The model does not know what you did not tell it.

### No memory between conversations

Every new chat starts from zero. Claude does not remember yesterday's conversation. It does not know what you asked it last week. If context from a previous session matters, paste it in again.

This is by design. It also means you can start clean without worrying about old instructions bleeding in.

### Why it hallucinates

Claude is optimized to produce confident, fluent text. When it does not know something, it does not stop and say "I don't know." It generates plausible-sounding text instead. This is called hallucination.

Practical rule: always verify facts, numbers, quotes, and sources. Claude is a drafter, not a fact-checker. If the output includes a statistic or a claim you did not provide, check it before using it.

### The mental model

> **The LLM is a CPU, context is RAM, you are the OS.**

You decide what goes in (the prompt and context), what comes out (the task and format), and when to reset (new conversation). Claude does the processing. You run the system.

---

## Claude Chat vs. Claude Cowork vs. Claude Code (5 min)

Claude comes in three forms. You do not need all three right now — but knowing they exist helps you pick the right tool later.

| Tool | What it is | Best for | When to use |
|------|-----------|----------|-------------|
| Claude Chat (claude.ai) | Web interface, conversation-based | Quick questions, brainstorming, one-off drafts, exploring ideas | You need a quick answer or draft. No setup needed. |
| Claude Cowork | Claude as a collaborator alongside your documents/IDE | Pair-working on documents, code review, editing alongside you | You are working on a document and want Claude's input in real-time. |
| Claude Code | Claude in your terminal, working with your files | Multi-step tasks, working with local files, connecting to tools, building reusable skills | You need Claude to work with YOUR stuff — files, folders, integrations. |

**Rule of thumb:** Start with Chat. When you need Claude to work with your files or tools, move to Code. We will use Chat for the first two sessions, then install Code in Session 3.

---

## The 9 AI-First Principles (5 min)

These nine principles will guide everything we do in this bootcamp. Think of them as your operating system for working with AI.

**Mindset**

| # | Principle | In plain language |
|---|-----------|------------------|
| 1 | You Are Responsible | AI output with your name on it is your responsibility. Claude drafts, you decide. |
| 2 | Build for Yourself First | Test on your own work before sharing with clients or the team. |
| 3 | Narrow Scope | Solve one specific problem. Don't add features until the first thing works. |

**Input quality**

| # | Principle | In plain language |
|---|-----------|------------------|
| 4 | Speak the Right Language | Give Claude the right context: paste the brief, describe the ICP, include examples. |
| 5 | Don't Be Stingy on Input | More detail in = more useful output. The effort is in the prompt, not the generation. |
| 6 | Stick to the Point | Keep your instructions focused. Don't overload Claude with unrelated context. |

**Workflow**

| # | Principle | In plain language |
|---|-----------|------------------|
| 7 | Start with a Plan | Before building anything complex, review the plan first. Prevents rework. |
| 8 | Start with a Clean Slate | Long conversations get noisy. Reset when switching tasks. |
| 9 | Don't Build Your Own Agent | If Claude already solves the problem, use it directly. Don't add unnecessary layers. |

> "We'll practice each of these across the bootcamp. By Session 8, you'll have used all nine."

**Facilitator note:** Print the principles as a one-page reference card. Participants keep this for every session.

---

## Live Demo (5 min)

1. Paste a messy client brief into Claude
2. Ask: "Generate a structured ICP with demographics, pain points, and buying triggers"
3. Show how fast and specific the output is

**Facilitator note:** use a real (anonymized) brief if possible. The more realistic, the more it clicks.

---

## Guided Exercise (10 min)

Everyone opens [claude.ai](https://claude.ai).

Pick ONE of these tasks. Use a real client or project if you can:

1. **ICP generator** — Paste a client brief. Ask Claude to generate a first-draft ICP with demographics, pain points, and buying triggers.
2. **Competitive landscape** — Describe a market. Ask Claude for a competitive landscape overview with positioning and gaps.
3. **Campaign analysis** — Paste campaign results (even rough numbers). Ask Claude for a performance analysis with recommendations.

**Try it. See what you get.**

Then iterate once:
- "Make the pain points more specific"
- "Add channel recommendations"
- "Format this as a table"

Notice how the second output is better than the first. That is the core skill: iteration.

---

## Prompt Battle (8 min)

Everyone gets the same scenario:

> **Client:** B2B SaaS company selling to mid-market CFOs.
> **Need:** A value proposition for their new forecasting tool.

**Rules:**
1. Everyone writes their own prompt (3 minutes)
2. Generate a value proposition using Claude
3. Everyone shares their best output
4. Group votes: whose value prop is most compelling?

**Discussion after voting:**
- What made the winning prompt better?
- What context did they include that others didn't?
- Which of the 9 principles did the winning prompt follow best? (Hint: look at Principles 4 and 5)

---

## Close (2 min)

### Takeaway

Claude is useful right now for growth work. Better input = better output. You do not need to be technical to get value from it — you need to be specific.

### Homework

Use Claude Chat once this week for a real growth task. Screenshot the result — we will share next week.

### Next session

"Next week: how to write prompts that work every time."
