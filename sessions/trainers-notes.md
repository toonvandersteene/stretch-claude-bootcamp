# Claude Bootcamp — Trainer's Notes

Complete facilitator guide for all 8 sessions. Written for a non-technical trainer who uses Claude Code daily but needs scripted support for explaining concepts.

**Your strengths as trainer:** You use Claude Code every day. You've built skills, connected MCPs, automated workflows. You know what works because you've done it. Lean on that experience — your personal examples are more convincing than any slide.

**Your safety nets:** This guide gives you exact phrases to say, screen sequences to follow, and prepared answers to common questions. For topics you're less familiar with (LLM internals, install troubleshooting), read from the script. That's what it's there for.

**"I don't know" protocol:** When someone asks a question you can't answer: "Good question. I don't have the exact answer — let me check and come back to you next week." Write it on a visible "parking lot" list (whiteboard or shared doc). Follow up in the next session. This builds trust.

---

## Before You Start: Facilitator Checklist

- [ ] All participant Claude Pro/Team accounts provisioned
- [ ] All participant GitHub accounts created
- [ ] Shared repo cloned and tested on your machine
- [ ] Both pre-loaded skills tested (/icp-builder, /experiment-brief)
- [ ] MCP settings files pre-configured (for Session 6)
- [ ] 2-3 anonymized client briefs ready to share (for exercises)
- [ ] Confidence survey sent (baseline before Session 1)
- [ ] 9 AI-First Principles reference card printed (one per participant)
- [ ] Session cheat sheets printed (one per participant per session)

---

## Session 1 — How Claude Thinks + Why It Matters

**Duration:** 48 min | **Vibe:** Energetic, low-pressure, hands-on from minute 15

### Pre-Session Prep (do this the day before)
- [ ] Open claude.ai and test with an anonymized client brief
- [ ] Have the ICP demo prompt ready to paste
- [ ] Print 9 AI-First Principles reference cards
- [ ] Prepare the Prompt Battle scenario (B2B SaaS CFO value prop)
- [ ] Confidence survey ready (digital or paper)
- [ ] Test screen sharing

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Welcome + survey | ✓ CONFIDENT | None |
| How an LLM reasons | 📋 SCRIPT | Read the "say this" phrases below until comfortable. You understand this intuitively — the script helps you articulate it. |
| Chat vs Cowork vs Code | ✓ CONFIDENT | You use Chat and Code daily. For Cowork: read the one-liner, don't go deeper. |
| 9 AI-First Principles | ✓ CONFIDENT | You live these. Just walk through the card. |
| Live demo | ✓ CONFIDENT | Use your own anonymized brief if possible. |
| Guided exercise | ✓ CONFIDENT | Walk around, help people. |
| Prompt Battle | ✓ CONFIDENT | Keep it fun, time it strictly. |

### Detailed Facilitation Guide

#### Block 1: Welcome + Confidence Baseline (3 min)

**Say this:** "Welcome to the Claude Bootcamp. This is hands-on — not a lecture. By the end of this hour, everyone will have used Claude for a real growth task. No prior AI experience needed."

**Do this:** Hand out the confidence survey. "Rate 1-5: how confident are you using AI for growth work? Be honest — we measure again at the end."

**Timing cue:** Collect surveys and move on at 12:03 sharp.

#### Block 2: How an LLM Reasons (10 min)

**Say this:** "Before we use Claude, let's understand what it actually does. This is not magic — it's a tool. And like any tool, it works better when you understand how it works."

**Say this (token prediction):** "When you type a prompt, Claude predicts the most likely next word. Then the next word after that. And the next. That's it. It doesn't 'think' or 'know' — it generates text based on patterns it learned from a massive amount of text. This is why it's so good at writing and structuring — and why it can also be confidently wrong."

**Say this (context window):** "Claude reads everything in the conversation at once. The more relevant context you give it, the better the output. Think of it like briefing a smart colleague: if you give them the full brief, they do better work than if you just say 'write me something.'"

**Say this (no memory):** "Important: Claude does NOT remember yesterday's conversation. Every new chat starts from zero. If you had a great conversation yesterday and start a new one today, Claude has no idea what you talked about. Later we'll learn about CLAUDE.md and memory files that solve this — but for now, know that every conversation is a fresh start."

**Say this (hallucination):** "Claude is optimized to sound confident. When it doesn't know something, it doesn't say 'I don't know.' It generates something that sounds plausible. This is called hallucination. It's the biggest risk with AI. Rule: always verify facts, numbers, and sources. Never trust a statistic Claude gives you without checking."

**Say this (mental model):** "Here's the mental model that ties it all together. Think of the LLM as a CPU — it does the processing. Context is the RAM — it's what Claude has available to work with. You are the OS — you decide what goes in, what comes out, and when to reset. This means: the quality of your output depends entirely on what you put in."

**If someone asks: "Is this the same as ChatGPT?"**
→ "Same type of technology — they're both large language models. Different companies, different strengths. We use Claude because [company reason]. But the skills you learn here — writing good prompts, giving context, reviewing output — work with any AI tool."

**If someone asks: "Will it replace my job?"**
→ "No. It replaces tasks, not jobs. The people who use AI well get better at their jobs. The people who ignore it fall behind. That's why we're here."

**If someone asks: "How does it actually learn?"**
→ "It was trained on a huge amount of text. Think of it as having read the internet. It learned patterns — how sentences work, what comes after what. It doesn't understand meaning the way we do, but it's very good at producing useful text. For our purposes: give it good input, get good output."

**Timing cue:** This block runs until 12:13. Move on even if people want to keep discussing — the exercises will reinforce the concepts.

#### Block 3: Chat vs Cowork vs Code (5 min)

**Say this:** "Claude comes in three flavors. Today we'll use the first one — Chat. We'll move to Code in Session 3."

**Show this:**
1. Show the comparison table on screen (from the session handout or slide)
2. Point to each row: "Chat is what we'll use today — the web interface at claude.ai. Quick, no setup."
3. "Cowork is Claude alongside your documents — useful if you're writing in an IDE. Most of you won't need this day-to-day."
4. "Code is Claude in your terminal — for working with files, connecting tools, building skills. That's where we're headed."

**Say this:** "Rule of thumb: start with Chat. When you need Claude to work with your files or tools, move to Code."

**Timing cue:** 5 minutes max. Don't explain Cowork in detail — one sentence is enough.

#### Block 4: 9 AI-First Principles (5 min)

**Say this:** "These nine principles will guide everything we do. Think of them as your operating system for working with AI."

**Show this:**
1. Put the three-table overview on screen
2. Walk through each cluster briefly: "Mindset — this is about responsibility and scope. Input quality — what you give Claude determines what you get back. Workflow — how to structure your AI work."
3. Don't lecture on each one. Say: "We'll practice each of these across the bootcamp. By Session 8, you'll have used all nine."

**Do this:** Hand out the reference card. "Keep this. Bring it every week."

**Timing cue:** 5 minutes. Don't explain every principle — the exercises will make them concrete.

#### Block 5: Live Demo (5 min)

**Show this:**
1. Open claude.ai in your browser
2. Start a new conversation
3. Paste an anonymized client brief (have this copied to clipboard beforehand)
4. Type: "Generate a structured ICP with demographics, pain points, and buying triggers based on this brief"
5. Wait for the output to generate — let people read
6. Point out: "Look how fast that was. And look how specific — it pulled details from the brief."

**Say this:** "This is what Claude does well: it takes messy input and produces structured output. The key is the input. We gave it a real brief — that's why the output is specific, not generic."

**If output has errors:** Don't panic. Say: "See this? This is why Principle 1 matters — You Are Responsible. Claude's output is a draft. You review it."

**Timing cue:** Don't rush the demo. Let people read the output. Move on at 12:23.

#### Block 6: Guided Exercise (10 min)

**Say this:** "Your turn. Open claude.ai. Pick one of these three tasks — use a real client or project if you can."

**Show this:** Display the three options on screen (ICP generator, competitive landscape, campaign analysis).

**Do this:**
1. Walk around the room
2. Help people who don't have content to paste — provide anonymized briefs
3. Common blocker: people don't know what to ask. Point them to the cheat sheet.
4. After 7 minutes, say: "Now iterate — ask Claude to improve one thing. 'Make the pain points more specific.' 'Add channel recommendations.' 'Format this as a table.'"

**Say this (at 7 min):** "Now iterate. Ask Claude to improve one thing. Notice how the second output is better than the first. That's the core skill: iteration."

**Buddy system:** "Turn to your buddy. Show them what you got. What's one thing that surprised you?"

**Timing cue:** Move on at 12:33 regardless. Say: "If you're still working, that's fine — we'll do more in a moment."

#### Block 7: Prompt Battle (8 min)

**Say this:** "Everyone gets the same scenario. You have 3 minutes to write your best prompt. Then we compare outputs."

**Show this:** Display the scenario on screen: "Client: B2B SaaS company selling to mid-market CFOs. Need: A value proposition for their new forecasting tool."

**Do this:**
1. Start the timer: 3 minutes for writing prompts
2. "Time's up. Generate your output."
3. "Share your best output — read it to the group or screen-share."
4. Quick hand-raise vote: "Whose value prop is most compelling?"
5. Debrief: "What made the winning prompt better? Which principles did they use?"

**Say this (debrief):** "The winner probably gave more context — that's Principle 4. And more detail — that's Principle 5. Better input, better output. Every time."

**Timing cue:** Time the 3 minutes strictly. Vote quickly — don't let the debrief run over.

#### Block 8: Close (2 min)

**Say this:** "Claude is useful right now for growth work. The key is giving it enough context. Better input, better output. That's the one thing to remember."

**Say this:** "Homework: use Claude once this week for a real growth task. Screenshot the result — we'll share next week."

**Say this:** "Next week: how to write prompts that work every time, and how to set up custom instructions so Claude already knows who you are."

### Session 1 FAQ

| Question | Answer |
|----------|--------|
| Is this the same as ChatGPT? | Same type of technology, different company. Skills you learn here work with any AI tool. |
| Will it replace my job? | No — it replaces tasks, not jobs. People who use AI well get better at their work. |
| Can I use this for personal stuff? | Your Claude account is for work. Check with the team if you want to use it for personal tasks. |
| How much does it cost? | The company covers it. Don't worry about the cost — we'll talk about token management in Session 3. |
| Is my data safe? | Claude doesn't use your conversations for training. But still follow the sharing rules — we'll cover those in detail in Session 6. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 2 — Prompt Engineering + Repeatable Prompts

**Duration:** 48 min | **Vibe:** Analytical, before/after comparisons, aha moments

### Pre-Session Prep (do this the day before)
- [ ] Prepare the bad prompt to demo: "Write me some LinkedIn ad copy"
- [ ] Prepare the RTCF version of the same prompt (have it copied)
- [ ] Have a client brief ready to upload for the context demo
- [ ] Test custom instructions in claude.ai — know where the settings are
- [ ] Have the prompt saving template ready to show

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Recap + homework | ✓ CONFIDENT | None |
| RTCF framework | ✓ CONFIDENT | You use this daily. The demo is straightforward. |
| Context engineering | ✓ CONFIDENT | You've seen this effect many times. |
| Custom Instructions | 📋 SCRIPT | Test the exact click path beforehand. Read the script for export/sharing part. |
| Before/After exercise | ✓ CONFIDENT | Walk around, coach. |
| Saving prompts | ✓ CONFIDENT | Show the template, explain the concept. |
| Context Loading Test | ✓ CONFIDENT | Same as context engineering demo. |

### Detailed Facilitation Guide

#### Block 1: Recap + Homework (3 min)

**Say this:** "Last week we learned what Claude is and how it reasons. Who used Claude this week? What did you try?"

**Do this:** Get 2-3 quick shares. Don't let this run long. Say: "Great — today we learn WHY some prompts work and others don't."

**Timing cue:** Move on at 12:03.

#### Block 2: RTCF Framework (8 min)

**Say this:** "I'm going to show you something. Watch the output."

**Show this:**
1. Open claude.ai, new conversation
2. Type: "Write me some LinkedIn ad copy"
3. Wait for the output. Let people read it.
4. Say: "Generic. Useless. This is what happens without structure."
5. Now type the RTCF version: "You are a growth strategist at a B2B consultancy. Write 3 LinkedIn ad variants for Heads of Marketing at scale-ups, 50-200 employees. Value prop: [specific benefit]. Tone: direct, no jargon. Format: headline (max 70 chars) + body (max 150 chars) + CTA."
6. Wait for output. Let people compare.

**Say this:** "Same tool. Same topic. Completely different output. The difference is four things: Role, Task, Context, Format. We call this RTCF."

**Show this:** Display the RTCF table on screen. Walk through each letter with the LinkedIn ad example.

**If someone asks: "Do I need to use this every time?"**
→ "For quick questions, no. For anything you'd share with a client or teammate, yes. RTCF is the difference between a draft you throw away and a draft you actually use."

**Timing cue:** Move on at 12:11.

#### Block 3: Context Engineering (5 min)

**Say this:** "Remember from last week: the LLM is a CPU, context is RAM, you are the OS. Now let's see what that means in practice."

**Show this:**
1. Open a new conversation
2. Run a prompt WITHOUT a client brief: "Generate GTM recommendations for a scale-up entering the European market"
3. Show the generic output
4. Open another new conversation
5. Upload a real (anonymized) client brief
6. Run the exact same prompt
7. Show the output side by side

**Say this:** "See the difference? The context-loaded version references actual details from the brief. The other one is making everything up. This is why context loading is not optional — it's the difference between useful and useless."

**Timing cue:** Move on at 12:16.

#### Block 4: Custom Instructions (7 min)

**Say this:** "Now imagine you could tell Claude who you are and how you want output — once — and have it apply to every new conversation. That's custom instructions."

**Show this:**
1. Open claude.ai
2. Click your profile icon (top right)
3. Click "Custom Instructions" (or Settings → Custom Instructions)
4. Show the input field
5. Type example instructions:
   ```
   I am a growth strategist at a B2B consultancy called Stretch Innovation.
   My clients are typically scale-ups with 50-200 employees.
   Use tables over prose. Be direct. No filler.
   Always structure output with clear headers and bullet points.
   ```
6. Save
7. Open a NEW conversation
8. Type a simple prompt: "Give me 3 growth experiment ideas for a SaaS onboarding flow"
9. Point out: "See how the output is already tailored? Tables, direct, structured — without me saying any of that in the prompt."

**Say this:** "To share with your team: just copy the text and paste it in a Slack message or doc. Everyone can set the same baseline."

**Say this:** "In Session 3, we'll see a more powerful version of this called CLAUDE.md — same idea, but for Claude Code. Think of custom instructions as the training wheels."

**If someone asks: "Where exactly do I find this?"**
→ Show the click path again slowly. "Profile icon → Custom Instructions. It's there in the settings."

**If someone asks: "Can I have different instructions for different tasks?"**
→ "Not in Chat — it's one set of instructions for all conversations. In Claude Code, you can have different CLAUDE.md files per project. We'll get there in Session 3."

**Timing cue:** Move on at 12:23. Don't let people tinker with settings — they can do that for homework.

#### Block 5: Before/After Exercise (12 min)

**Say this:** "Your turn. Pick a growth task you do weekly. Write the laziest possible prompt for it. Run it. Look at the generic output. Then rewrite it with RTCF and run it again."

**Show this:** Display the examples on screen (bad vs good experiment brief, bad vs good funnel analysis).

**Do this:**
1. Walk around. Most people struggle with R (Role).
2. Coach them: "What role would you give to a freelancer doing this task? Say that."
3. After 8 minutes: "Now compare your two outputs side by side. What changed?"

**Buddy system:** "Turn to your buddy. Show your before and after. What's the biggest difference?"

**Timing cue:** Move on at 12:35.

#### Block 6: Saving Prompts for Reuse (5 min)

**Say this:** "Your best prompts are assets. If you wrote a prompt today that works, save it. A prompt you use every week saves you time every week."

**Show this:** Display the template on screen:
```
## [Task Name]
**When to use:** [situation]
**Input needed:** [what to paste/provide]
**Prompt:**
[your RTCF prompt]
```

**Say this:** "Save your best prompts somewhere accessible — Google Doc, Notion page, text file. Doesn't matter where, as long as you can find it. In Session 5, we'll turn these into one-command skills. The prompts you save this week become the raw material."

**Timing cue:** Move on at 12:40.

#### Block 7: Context Loading Test (5 min)

**Say this:** "One more exercise. Upload a real document to Claude and ask for recommendations based on it. Then try the same question without the document."

**Do this:** Walk around. If someone doesn't have a document, provide an anonymized brief.

**Say this:** "The difference is obvious, right? Context loading is not optional."

**Timing cue:** Move on at 12:45.

#### Block 8: Close (3 min)

**Say this:** "RTCF plus context loading plus custom instructions — that's the formula. The prompt IS the skill."

**Say this:** "Two homework items. One: write and save 3 RTCF prompts for tasks you do weekly. Two: set up your custom instructions in claude.ai before next week. Bring your saved prompts to Session 4 — we'll use them."

**Say this:** "Next week: we install Claude Code and create your first CLAUDE.md file."

### Session 2 FAQ

| Question | Answer |
|----------|--------|
| Do I need RTCF every time? | For anything you'd share with a client, yes. For quick personal questions, not necessary. |
| What if I forget the framework? | Use the cheat sheet. After a few weeks it becomes second nature. |
| Can Claude remember my custom instructions? | Yes — custom instructions persist across all new conversations until you change them. |
| What's the difference between custom instructions and CLAUDE.md? | Custom instructions are for Claude Chat (the web). CLAUDE.md is for Claude Code (the terminal). Same concept, different tool. We'll cover CLAUDE.md next week. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 3 — Claude Code: Setup + CLAUDE.md

**Duration:** 50 min | **Vibe:** Hands-on, patient, supportive — highest-risk session for install issues

### Pre-Session Prep (do this the day before)
- [ ] Run `node --version` on your machine — confirm it works
- [ ] Run `claude` in Terminal — confirm Claude Code starts
- [ ] Have the bootcamp repo cloned and ready
- [ ] Copy all install commands into a separate notes doc (so you can paste them if screen-sharing breaks)
- [ ] Have the CLAUDE.md example ready to show
- [ ] Test VS Code with Claude extension as fallback
- [ ] Know where your own CLAUDE.md file is — you'll show it as a real example

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Recap | ✓ CONFIDENT | One sentence. |
| Why Claude Code | ✓ CONFIDENT | You use this daily. |
| Terminal 101 | ✓ CONFIDENT | Three commands, nothing more. |
| Step-by-step install | 📋 SCRIPT | You know the commands, but troubleshooting Node.js/npm issues is unpredictable. Have the troubleshooting tree ready. |
| Token optimization | ✓ CONFIDENT | You use /clear, /compact, and plan mode daily. |
| Models + plan mode | ✓ CONFIDENT | You switch models regularly. Share your own experience. |
| CLAUDE.md + memory.md | ✓ CONFIDENT | You built your own CLAUDE.md. Show it. Explain from experience. |
| Guided exercise | ✓ CONFIDENT | Walk around, help people. |

### Detailed Facilitation Guide

#### Block 1: Recap (2 min)

**Say this:** "Last week you learned RTCF, set up custom instructions, and saved your best prompts. Today we move from Claude Chat to Claude Code. Same Claude, but running on your computer with access to your files."

**Timing cue:** Move on at 12:02.

#### Block 2: Why Claude Code (5 min)

**Say this:** "Remember the Chat vs Code table from Session 1? Here's when Code wins: when you need Claude to read your files, create documents, connect to your tools, or do multi-step work."

**Show this:**
1. Show the Console vs Code table on screen
2. Point to each row briefly

**Say this:** "Rule of thumb: if Claude needs to work with YOUR stuff — files, folders, tools — use Code. If you just need a quick answer, use Chat."

**Timing cue:** Move on at 12:07.

#### Block 3: Terminal 101 (3 min)

**Say this:** "A terminal is just a text-based way to talk to your computer. That's all it is. Three commands. That's all you need."

**Show this:**
1. Open Terminal (Cmd+Space, type "Terminal", Enter)
2. Type `pwd` → "This shows where you are. Like looking at the address bar in Finder."
3. Type `ls` → "This lists what's in the current folder."
4. Type `cd ~/Projects` → "This moves to a different folder."
5. "That's it. Claude Code handles everything else."

**Timing cue:** Move on at 12:10. Do NOT teach more terminal commands.

#### Block 4: Step-by-Step Install (15 min)

**Say this:** "We're going to install Claude Code together. Screen-share is on — follow along. If you get stuck, raise your hand or ask your buddy."

**Show this:**
1. Type `node --version`
   - If version shows: "Good. You have Node.js."
   - If "command not found": "Go to nodejs.org, download LTS, install, reopen Terminal, try again."
2. Type `npm install -g @anthropic-ai/claude-code`
   - Wait for it to finish. Say: "This takes a minute."
   - If permission error: "Try `sudo npm install -g @anthropic-ai/claude-code` and type your password."
3. Type `cd ~/Projects/stretch-claude-bootcamp`
4. Type `claude`
5. Follow authentication prompts on screen

**Say this:** "Don't panic if it takes a few tries. Install issues are normal."

**Buddy system:** "If your buddy is stuck, help them. If both of you are stuck, raise your hand."

**If someone is stuck after 5 min:** Pair them with someone whose install worked. They can follow along on the buddy's screen.

**If install completely fails:** "Use VS Code with the Claude extension for today. We'll sort it out before next session."

**Timing cue:** At 12:25, say: "We need to move on. If you're still installing, keep going — your buddy can help. We'll do a check at the end."

#### Block 5: Models + Plan Mode + Token Management (5 min)

**Say this:** "Three things that will save you time and money with Claude Code."

**Show this (models):**
1. Show the model comparison table (Haiku/Sonnet/Opus)
2. "In Claude Code, type `/model` to switch. In Chat, click the model name at the top."
3. "My rule: Sonnet for most things. Opus when I need Claude to think harder. Haiku for quick formatting."

**Show this (plan mode):**
1. In Claude Code, type something like: "Analyze the README and suggest improvements"
2. Press Shift+Tab before sending
3. "See? Claude shows a plan before executing. You review it, approve it, then it runs."
4. "Use this whenever you ask Claude to build, create, or restructure something. It prevents rework."

**Show this (token management):**
1. Type `/clear` — "Fresh start. Use this when switching tasks."
2. Mention `/compact` — "If a conversation is getting long but you're on the same task, this compresses without losing context."

**Say this:** "Treat tokens like electricity. You don't panic about the bill, but you turn off the lights. Plan mode, /clear between tasks, right model for the job."

**Timing cue:** Move on at 12:30.

#### Block 6: CLAUDE.md + memory.md (8 min)

**Say this:** "Remember custom instructions from last week? CLAUDE.md is the same thing, but for Claude Code. You write a file, and Claude reads it automatically at the start of every conversation."

**Show this:**
1. Open your own CLAUDE.md file (or the example from the session handout)
2. Walk through each section: "See — my role, my output preferences, project-specific rules, what NOT to do."
3. "This file lives in your project folder. When I start Claude Code in that folder, it reads this before I say anything."

**Say this (memory.md):** "There's also memory. This is different — it's not instructions you write. It's notes Claude saves about you over time. Your preferences, patterns, things you've told it to remember. You can read and edit it — it's just a file. Think of CLAUDE.md as your manual for Claude, and memory as Claude's notebook about you."

**If someone asks: "Do I need both?"**
→ "Start with CLAUDE.md. It's the most impactful. Memory builds up naturally over time as you use Claude Code."

**If someone asks: "Can I see my memory file?"**
→ "Yes — it's in your Claude settings folder. You can open it, read it, edit it, delete things. It's just markdown."

**Timing cue:** Move on at 12:38.

#### Block 7: Guided Exercise (10 min)

**Say this:** "Three steps. First: if Claude Code isn't running yet, install it now — buddy system. Second: type 'Read the README.md and tell me what this repo is about.' Third: create your CLAUDE.md."

**Show this:**
1. In Claude Code, type: "Create a CLAUDE.md file in this folder. Include: my role (growth strategist/engineer at Stretch Innovation), my output preferences (tables over prose, direct, no filler), and one project-specific rule."
2. Show the generated file
3. Type `/clear`
4. Ask Claude a question — show that it already knows the role and preferences

**Do this:** Walk around. Help people who are still installing. For those who have Claude Code running, make sure they create the CLAUDE.md and test it.

**Buddy system:** "Show your buddy your CLAUDE.md. Compare: what did you each put in it?"

**Timing cue:** Move on at 12:48.

#### Block 8: Close (2 min)

**Say this:** "Hands up if Claude Code is working." Count.

**Say this (if some are stuck):** "If yours isn't working yet, stay after for 15 minutes — we'll sort it out. It needs to work before next week."

**Say this:** "Homework: open Claude Code once this week. Do one growth task. Notice how CLAUDE.md shapes the output."

**Say this:** "Next week: we connect to each other with GitHub."

### Session 3 FAQ

| Question | Answer |
|----------|--------|
| Why terminal instead of the web? | Claude Code can read your files, create documents, and connect to tools like Notion and Gmail. The web version can't. |
| What if I break something? | Claude Code asks permission before making changes. If something goes wrong, you can always undo. Don't worry. |
| Is this safe? Is Claude reading all my files? | Claude only reads files you point it to, in the folder you're in. It doesn't scan your whole computer. |
| Can I use this at home? | If you have a Claude account, yes. Your CLAUDE.md stays in the project folder — it goes where the project goes. |
| What's the difference between /clear and /compact? | /clear wipes everything — fresh start. /compact keeps the context but compresses it. Use /clear between tasks, /compact during long tasks. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 4 — GitHub + The Shared Repo

**Duration:** 47 min | **Vibe:** Collaborative, celebratory (first shared contributions)

### Pre-Session Prep (do this the day before)
- [ ] Test git clone, commit, push on your machine
- [ ] Make sure the shared repo is accessible to all participants
- [ ] Have GitHub Desktop installed as a fallback GUI
- [ ] Prepare a small edit to demo the clone-edit-commit-push flow
- [ ] Clear any pending commits on the repo so it's clean

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Recap | ✓ CONFIDENT | None |
| What is GitHub | ✓ CONFIDENT | You use git daily via Claude Code. Keep it to the 5 terms. |
| Live demo | ✓ CONFIDENT | Practice the flow once: clone → edit → commit → push → show on GitHub. |
| Clone + add name | 📋 SCRIPT | You know the commands, but git errors in a group setting are unpredictable. Have `git pull` ready as the fix-all. |
| Repo structure | ✓ CONFIDENT | You know this repo. Walk through the folders. |
| Create template | ✓ CONFIDENT | They're using their saved RTCF prompts. Walk around and help. |
| Teammate's template | ✓ CONFIDENT | Just git pull and pick one. |

### Detailed Facilitation Guide

#### Block 1: Recap (2 min)

**Say this:** "Everyone has Claude Code running with a CLAUDE.md file. Today we connect to each other through a shared repo."

**Timing cue:** Move on at 12:02.

#### Block 2: What is GitHub (5 min)

**Say this:** "GitHub is a shared folder with version history. Everyone can add to it, nothing gets lost. That's it."

**Show this:** Display the 5-term table (repo, clone, commit, push, pull).

**Say this:** "Five words. That's all you need. Clone is download. Push is upload. Pull is refresh. Commit is save with a description. Repo is the folder."

**Say this:** "We are building a shared library. Every template you add makes the whole team faster."

**Timing cue:** Move on at 12:07. Don't mention branches, merge conflicts, or anything advanced.

#### Block 3: Live Demo (5 min)

**Show this:**
1. Open Terminal
2. `git clone https://github.com/stretchinnovation/stretch-claude-bootcamp.git` (or show the repo if already cloned)
3. Open a file in the repo
4. Make a small edit (e.g., add a line to a file)
5. `git add .`
6. `git commit -m "Demo edit"`
7. `git push`
8. Open GitHub in browser — refresh — show the change appeared

**Say this:** "That's the whole flow. Clone once, then: edit, commit, push. Let's do it together."

**Timing cue:** Do this slowly. Everyone watches before they try.

#### Block 4: Clone + Add Name (10 min)

**Say this:** "Everyone: follow along. We're going to clone the repo and add your name."

**Show this:** Screen-share every step. Wait for the room at each step.
1. `git clone https://github.com/stretchinnovation/stretch-claude-bootcamp.git`
2. `cd stretch-claude-bootcamp`
3. `claude` (start Claude Code)
4. "Add my name to CONTRIBUTORS.md — Name: [name], Role: [role]"
5. Exit Claude Code
6. `git add .`
7. `git commit -m "Add [name] to contributors"`
8. `git push`

**Do this:** After each person pushes, refresh GitHub on screen. "Look — your name is live."

**If someone gets a git error:** "Run `git pull` first, then try `git push` again." This fixes 90% of issues.

**Buddy system:** "If you're stuck, your buddy helps first."

**Timing cue:** Move on at 12:22.

#### Block 5: Repo Structure Walkthrough (5 min)

**Say this:** "Before you add your own content, let's see what's already here."

**Show this:**
1. In Claude Code: "Show me the folder structure of this repo"
2. Walk through each folder: skills/, prompts/, cheatsheets/, examples/, workflows/
3. Open GUIDELINES.md briefly: "These are the rules for what's safe to share with Claude. Read it later — we'll cover this in detail in Session 6."

**Say this:** "This is the library you're building together. Every template and skill you add makes the whole team faster."

**Timing cue:** Move on at 12:27.

#### Block 6: Create Prompt Template (10 min)

**Say this:** "Remember the prompts you saved from Session 2? Time to put one in the repo."

**Show this:** How to create a template using Claude Code:
1. "Create a prompt template for [task] and save it as prompts/strategy/[name].md"
2. Show the output
3. Push: `git add . && git commit -m "Add [name] template" && git push`

**Do this:** Walk around. Help people pick the right subfolder (strategy, execution, data, client-comms). If someone doesn't have saved prompts, help them write one on the spot.

**Timing cue:** Move on at 12:37.

#### Block 7: Pull + Use Teammate's Template (5 min)

**Say this:** "Everyone's pushed something. Now let's use each other's work."

**Show this:**
1. `git pull` (in Terminal, outside Claude Code)
2. Browse the prompts/ folder
3. Pick a template someone else pushed
4. Run it in Claude Code with your own input

**Say this:** "Did it work for your use case? What would you change? This is the point — the repo gets more valuable with every contribution."

**Timing cue:** Move on at 12:42.

#### Block 8: Show & Share + Close (5 min)

**Do this:** Open the repo on GitHub in the browser. "Look at what we built in 45 minutes."

**Do this:** 1-2 people walk through their template: what task, how structured, would you use it next week?

**Say this:** "Next week: we turn your best templates into one-command skills. One word, consistent output."

### Session 4 FAQ

| Question | Answer |
|----------|--------|
| What if I mess up and push something wrong? | Everything can be changed. Push first, improve later. Nothing is permanent. |
| Do I need to know git? | You need 5 commands. Claude Code can help with the rest. |
| Can I edit from the GitHub website? | Yes, but we recommend using Claude Code — it's faster and you'll practice for later sessions. |
| What happens if two people edit the same file? | That's a merge conflict. Run `git pull` first. If it's still broken, I'll help you fix it. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 5 — Skills: Using + Building

**Duration:** 48 min | **Vibe:** Level-up moment — from users to builders

### Pre-Session Prep (do this the day before)
- [ ] Test /icp-builder and /experiment-brief in the bootcamp repo
- [ ] Open and read both SKILL.md files so you can explain them
- [ ] Pull the latest repo — check if anyone pushed new skills between sessions
- [ ] Have 2-3 skill ideas ready for people who get stuck choosing

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Recap | CONFIDENT | None |
| What is a skill | CONFIDENT | You've built multiple skills. Explain from experience. |
| Use pre-loaded skills | CONFIDENT | Run them live. You know these. |
| Use teammate's skill | CONFIDENT | Just git pull and run. |
| Build your first skill | CONFIDENT | You've done this many times. Coach on specificity. |
| Instructions vs tools | CONFIDENT | Keep it brief — most people won't need tool scripts. |

### Detailed Facilitation Guide

#### Block 1: Recap (2 min)

**Say this:** "Last week: everyone pushed templates to the repo and used each other's work. Today we level up: we turn your best prompts into one-command skills."

**Timing cue:** Move on at 12:02.

#### Block 2: What is a Skill (5 min)

**Say this:** "A skill is a folder with one file: SKILL.md. When you type /skill-name in Claude Code, it reads that file and follows the instructions. No code. No config. Just a markdown file."

**Show this:**
1. Show the folder structure: `skills/experiment-brief/SKILL.md`
2. Open the SKILL.md file — let people see it's just text
3. "See? Instructions in plain language. That's all a skill is."

**Say this:** "You already know how to write good prompts. A skill is a saved prompt that anyone on the team can run with one command."

**Timing cue:** Move on at 12:07.

#### Block 3: Use Pre-loaded Skills (10 min)

**Show this:**
1. In Claude Code, type `/icp-builder`
2. When prompted, input: "A B2B SaaS platform that helps mid-market companies automate their accounts payable process"
3. Wait for the output. Let people read.
4. "Now look under the hood." Open `skills/icp-builder/SKILL.md`
5. Point: "See this instruction? That's why the output has that section. The SKILL.md controls everything."
6. Repeat with `/experiment-brief`

**Say this:** "Notice how the sections in the output map to the instructions in the file. More specific instructions = more consistent output."

**Do this:** Have everyone run both skills and then open the SKILL.md files.

**Buddy system:** "Turn to your buddy. Open the SKILL.md and compare it to the output. What do you notice?"

**Timing cue:** Move on at 12:17.

#### Block 4: Use a Teammate's Skill (5 min)

**Say this:** "Let's check if anyone pushed new skills since last week."

**Show this:**
1. `git pull` (in Terminal)
2. Browse the skills/ folder
3. If new skills exist: pick one, run it
4. If none: "That's fine — you'll build one now and test each other's at the end."

**Say this:** "After running it: open the SKILL.md. What would you change to make it more useful?"

**Timing cue:** Move on at 12:22.

#### Block 5: Build Your First Skill (15 min)

**Say this:** "Pick a recurring growth task from your role. Something you do at least once a week. Turn it into a skill."

**Show this:** Display the ideas list on screen (GTM plan, competitive analysis, ad copy generator, cold outreach, CRO checklist, etc.)

**Say this:** "In Claude Code, type: 'Create a new skill called [name] in the skills/ folder. It should [describe what it does, what input it needs, what output format].'"

**Do this:**
1. Walk around. Most common issue: SKILL.md files that are too vague.
2. Coach: "What output sections do you want? What format? How many items per section? Be specific."
3. After they generate: "Now test it. Type /your-skill-name."
4. If output isn't right: "Edit the SKILL.md — make the instructions more specific."
5. Push: `git add . && git commit -m "Add [skill-name] skill" && git push`

**If someone finishes early:** "Test someone else's skill and give them feedback."

**Timing cue:** At 12:32, say: "Start pushing now. Test first, then push."

#### Block 6: Instructions vs Tools (3 min)

**Say this:** "Quick distinction. Everything you've built today uses instructions — text that tells Claude what to do. Instructions are great for creative work: drafting, analysis, strategy. They work about 80% consistently."

**Say this:** "For tasks that need to be exact every time — formatting a CSV, counting words, filtering data — you'd use a tool script. That's a small program. We won't build those in this bootcamp, but know the distinction: instructions for creative work, scripts for exact work."

**Say this:** "When your skill gives inconsistent output, make the instructions more specific FIRST. Most inconsistency comes from vague instructions, not from needing a script."

**Timing cue:** Move on at 12:40.

#### Block 7: Show & Share (5 min)

**Do this:** 1-2 volunteers demo their new skill live. Group gives feedback: "What would make this more useful?"

**Timing cue:** Keep demos to 2 min each.

#### Block 8: Close (3 min)

**Say this:** "Skills turn your expertise into reusable commands. Every skill you build makes the whole team faster."

**Say this:** "Homework: use your skill once this week for real client work. Not a test — actual work. Refine the SKILL.md based on whether the output was useful."

**Say this:** "Next week: we connect Claude to your actual tools — Notion, Gmail, Calendar."

### Session 5 FAQ

| Question | Answer |
|----------|--------|
| Can I build a skill without Claude Code? | You could write the SKILL.md file manually, but Claude Code makes it much faster. It also helps you test and iterate. |
| How specific should the SKILL.md be? | As specific as possible. Include output sections, format requirements, tone, and constraints. Vague instructions = inconsistent output. |
| Can skills use MCPs? | Yes — in Session 6 we'll connect tools. A skill can include instructions to read from Notion or draft emails. |
| What if my skill doesn't work? | Open the SKILL.md, read the instructions, and make them more specific. That fixes 90% of issues. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 6 — MCPs + Guardrails

**Duration:** 48 min | **Vibe:** Magic moment + practical safety rules

### Pre-Session Prep (do this the day before)
- [ ] Test ALL three MCPs on your machine (Notion, Gmail, Calendar)
- [ ] Have MCP settings files ready to distribute
- [ ] Know the common error messages and fixes
- [ ] Have a Notion page ready for the demo
- [ ] Have the full demo workflow rehearsed: Notion pull → recommendations → Gmail draft
- [ ] Print/share GUIDELINES.md

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Recap | CONFIDENT | None |
| What are MCPs | CONFIDENT | You use MCPs daily. "Plugins" is the right word. |
| AI safety + guardrails | CONFIDENT | You've internalized these rules. Real examples from your own experience work best. |
| Live demo | CONFIDENT | Rehearse the 3-step workflow once. MCPs can be flaky — have a backup plan. |
| First MCP task | SCRIPT | You know how MCPs work, but troubleshooting connection issues in a group is unpredictable. Have the buddy system ready. |
| Combine MCP + skill | CONFIDENT | You've done this many times. Help people pick realistic combinations. |

### Detailed Facilitation Guide

#### Block 1: Recap (2 min)

**Say this:** "Last week everyone built a skill. Today: two things. We connect Claude to your actual tools — Notion, Gmail, Calendar. And we cover the safety rules for using AI in client work."

**Timing cue:** Move on at 12:02.

#### Block 2: What are MCPs (5 min)

**Say this:** "MCP stands for Model Context Protocol. Don't worry about what that means. Think of MCPs as plugins. Skills tell Claude WHAT to do. MCPs give Claude access to WHERE your data lives."

**Show this:** Display the MCP table (Notion, Gmail, Google Calendar) with what Claude can do with each.

**Say this:** "After today, Claude can pull from your Notion, draft your emails, and check your calendar — all without leaving Claude Code."

**Timing cue:** Move on at 12:07.

#### Block 3: AI Safety + Guardrails (8 min)

**Say this:** "Before we connect Claude to your real tools, let's talk about what can go wrong. This is not a compliance lecture — these are practical rules."

**Show this:** Display the three-risk table (Hallucination, Infinite loops, Unintended actions) with real examples.

**Say this (Sorcerer's Apprentice):** "Remember the Sorcerer's Apprentice? The apprentice told the broom to carry water. Didn't say when to stop. Same thing with Claude. If you say 'automate this,' Claude optimizes for the goal — not for your boundaries. Always tell Claude what NOT to do, not just what to do."

**Say this (safety net):** "Three rules. One: use plan mode before risky actions — review what Claude will do. Two: Claude drafts, you decide — nothing goes to a client without your eyes on it. Three: least privilege — only approve what Claude needs."

**Show this:** Display the OK / NOT OK sharing lists.

**Say this:** "Full guidelines are in GUIDELINES.md in the repo. Read it. The golden rule: you are responsible for everything with your name on it. That's Principle 1."

**If someone asks: "Can Claude read my private emails?"**
→ "Only if you approve it. Claude asks for permission before accessing any tool. If it asks to do something you didn't expect, say no and ask why."

**If someone asks: "What if Claude sends an email I didn't want?"**
→ "This is why we say 'Claude drafts, you decide.' In your CLAUDE.md, add: 'Never send emails without my explicit approval.' Claude will draft them, but you review and send manually."

**Timing cue:** Move on at 12:15. Don't dwell — the rules sink in through practice.

#### Block 4: Live Demo — Multi-Tool Workflow (5 min)

**Show this:**
1. Open Claude Code
2. "Pull the project brief for [client] from Notion" — Claude reads Notion, shows content
3. "Generate growth recommendations based on this brief" — Claude uses Notion content as context
4. "Draft a follow-up email to the client with these recommendations" — Claude creates Gmail draft
5. Show the Gmail draft: "Look — three tools, one conversation, no copy-pasting between tabs."

**Say this:** "This is what MCPs do. Claude goes from a writing tool to a workflow tool."

**Backup plan:** If an MCP doesn't connect during the demo, have a screenshot of a previous successful run. Say: "MCPs can be finicky — here's what it looks like when it works. We'll troubleshoot yours in the exercise."

**Timing cue:** Move on at 12:20.

#### Block 5: First MCP Task (10 min)

**Say this:** "Pick one path. Don't try all three — get one working first."

**Show this:** Display the three paths (Notion, Gmail, Calendar) on screen with the exact prompts.

**Do this:** Walk around. Most common issue: MCP not connecting.
1. Check settings files
2. If it doesn't work: pair with someone whose does
3. Don't spend more than 3 minutes troubleshooting one person — buddy system

**Say this (authorization):** "When Claude asks for permission to access a tool, approve it. It's asking your permission. This is expected and safe."

**Buddy system:** "If yours is working and your buddy's isn't, pair up. Work from the one that works."

**Timing cue:** Move on at 12:30.

#### Block 6: Combine MCP + Skill (10 min)

**Say this:** "Now the real power: combine a skill with an MCP. This is where it gets interesting."

**Show this:** Display the combination ideas on screen (Notion + ICP builder, experiment brief + Gmail, etc.)

**Do this:** Help people pick combinations that match tasks they actually do every week. If someone chains skill + MCP successfully, celebrate it.

**Timing cue:** Move on at 12:40.

#### Block 7: Show & Share (5 min)

**Do this:** 1-2 volunteers show their MCP + skill combination. Focus: what real task does this replace? How much time saved?

**Timing cue:** Keep to 2 min each.

#### Block 8: Close (3 min)

**Say this:** "MCPs turn Claude from a writing tool into a workflow tool. Skills plus MCPs equals automated growth workflows across your entire stack."

**Say this:** "Homework: use Claude plus an MCP once this week for real work — not a test. Note what worked and what didn't."

**Say this:** "Next week is build time. Think about what recurring task you want to automate. Something boring that saves you 30 minutes a week. That's your Demo Day project."

### Session 6 FAQ

| Question | Answer |
|----------|--------|
| Can Claude read my private emails? | Only if you approve it. Claude asks permission before accessing any tool. |
| What if Claude sends an email without asking? | Add "Never send emails without explicit approval" to your CLAUDE.md. It drafts, you send. |
| Why isn't my MCP connecting? | Common issues: settings file misconfigured, authentication expired, or the tool needs re-authorization. Flag the facilitator. |
| Can I connect other tools? | Yes — MCPs exist for many tools. We start with Notion, Gmail, Calendar. You can add more later. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 7 — Capstone Build Session

**Duration:** 50 min | **Vibe:** Focused, productive, supportive

### Pre-Session Prep (do this the day before)
- [ ] Pull the latest repo — make sure all previous contributions are merged
- [ ] Have the capstone brief and demo format on screen/printed
- [ ] Timer ready (phone timer works)
- [ ] Have 3-4 skill ideas written down for people with no idea
- [ ] Clear your own Claude Code session so you can help troubleshoot

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Capstone brief | CONFIDENT | Read the brief, know the demo format. |
| Build time | CONFIDENT | You're coaching, not presenting. Walk around, help with SKILL.md specificity and git. |
| Buddy demo practice | CONFIDENT | Announce the format, then let pairs work. |

### Detailed Facilitation Guide

#### Block 1: Capstone Brief (5 min)

**Say this:** "Today is build time. You're going to build one skill or workflow that solves a real, recurring growth task. This is what you'll demo next week."

**Show this:** Display the demo format table on screen.

**Say this:** "The rule: build something boring that saves you 30 minutes every week. Don't build something impressive but useless. If it saves you time on Tuesday, that's the demo."

**Say this:** "If you have no idea: what's the task you do most often that you wish someone else could do? That's your skill."

**For people still stuck, suggest:**
- "Weekly client update summary"
- "Experiment brief from a hypothesis"
- "Campaign performance analysis template"
- "Cold outreach sequence for a new ICP"

**Timing cue:** Move on at 12:05. Release them to build.

#### Block 2: Build Time (35 min)

**Show this:** Display the steps table and build checklist on screen.

**Do this:** Set a visible timer.

**Announce at 10 min (12:15):** "Everyone should have a SKILL.md by now. If you don't, ask your buddy or call me over."

**Announce at 20 min (12:25):** "Testing time. Run your skill. If the output isn't right, make the instructions more specific."

**Announce at 30 min (12:35):** "Push time. `git add . && git commit -m 'Add [skill-name] skill' && git push`. Then start preparing your demo."

**Common coaching moments:**
- SKILL.md too vague → "What sections do you want in the output? What format? Write that into the SKILL.md."
- Output inconsistent → "Add constraints. 'Always include exactly 5 bullet points.' 'Output as a markdown table with these columns.'"
- Person is polishing instead of pushing → "Push now, polish later. Done beats perfect."
- Person paralyzed by choice → Give them ONE suggestion based on what they've done in previous sessions.
- Git conflict → Handle it yourself: `git pull`, resolve, `git push`.

**Timing cue:** At 12:40, say: "Five more minutes. If you haven't pushed, push now."

#### Block 3: Buddy Demo Practice (8 min)

**Say this:** "Pair up with your buddy. Each of you: practice your 3-minute demo. State the problem, run the skill, show the output, explain the value. Your buddy gives ONE piece of feedback: 'What would make this clearer or more useful?'"

**Do this:** Let pairs work. Walk around and listen. If someone doesn't have anything to demo, help them describe what they were trying to build.

**Timing cue:** 4 minutes per person. Announce: "Switch" at 12:44.

#### Block 4: Close (2 min)

**Say this:** "Hands up if you've pushed to the repo." Count.

**Say this (for anyone who hasn't):** "Stay for 5 minutes. We'll get you pushed before you leave."

**Say this:** "Next week is Demo Day. Practice your 3-minute demo one more time before the session. Come ready to show what you built."

### Session 7 FAQ

| Question | Answer |
|----------|--------|
| Can I keep building after the session? | Absolutely. Push updates anytime. |
| What if my skill doesn't work for the demo? | Show what it's supposed to do and explain your approach. Tech issues happen — the thinking matters. |
| Can I combine skills + MCPs for my capstone? | Yes. That's the stretch goal. If you can chain them, do it. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Session 8 — Demo Day

**Duration:** 45 min | **Vibe:** Celebration, pride, energy

### Pre-Session Prep (do this the day before)
- [ ] Pull the latest repo — everyone's contributions should be merged
- [ ] Repo open on screen
- [ ] Timer ready (4 min per person)
- [ ] Voting mechanism decided (hand-raise or Slack poll)
- [ ] Session 1 confidence scores ready for comparison
- [ ] Know who is presenting (check if anyone dropped out or needs to share screen)

### Confidence Map

| Block | Confidence | Prep needed |
|-------|-----------|-------------|
| Demos | CONFIDENT | Time them. Ask the debrief question after each. |
| Voting | CONFIDENT | Keep it quick and fun. |
| Confidence pulse | CONFIDENT | Have Session 1 numbers ready to compare. |
| Close | CONFIDENT | This is your moment. Celebrate what the team built. |

### Detailed Facilitation Guide

#### Demos (35 min)

**Say this:** "No recap today. Straight to demos."

**For each presenter:**
1. "You have 4 minutes. State the problem, run it live, show the output, explain the value."
2. Start the timer.
3. At 3:30: "30-second warning."
4. At 4:00: "Time. One piece of feedback and one question from the group."

**After each demo, ask the group:** "One thing you'd use or steal from this?"

**If a skill fails live:** "Tech issues happen. Walk us through what it's supposed to do — show us the SKILL.md or a previous output."

**If someone didn't build anything:** "Walk through a skill you used this bootcamp and how you'd improve it. That counts."

**If group is 8+:** Consider splitting into two groups of 4. Each group demos, then the two best from each group demo to everyone.

**Timing cue:** Strict on time. It's respectful to everyone.

#### Voting (3 min)

**Say this:** "Two categories. Quick show of hands."

1. "Most Useful for Client Work — which skill or workflow would you actually use tomorrow?" → Vote.
2. "Most Creative Workflow — which one surprised you?" → Vote.

**Say this:** "The winners." Announce. Celebrate.

#### Final Confidence Pulse (2 min)

**Say this:** "Remember Session 1? You rated 1-5 on how confident you are using AI for growth work. Do it again now."

**Show this:** Session 1 numbers side by side with today's. Let the delta speak for itself.

**Say this:** "That's growth. Real growth."

#### Close (5 min)

**Show this:** Open the repo on screen. Show the skills/ folder. Count the contributions.

**Say this:** "Eight weeks ago, most of you hadn't used a terminal. Now you have a shared library of AI-powered growth tools that you built yourselves."

**Do this:** Merge all outstanding contributions to main. Everyone runs `git pull`.

**Say this:** "What's next: keep using skills in daily work. Add new ones whenever you build something reusable. Share discoveries in the team channel. And we need a repo maintainer — someone who reviews and organizes contributions monthly. Any volunteers?"

**Do this:** Go around the room. "One sentence: what's the one thing you'll use from this bootcamp next week?"

**Say this:** "Eight sessions. Real skills. A shared library. Well done."

### Session 8 FAQ

| Question | Answer |
|----------|--------|
| Can we keep adding skills after the bootcamp? | That's the whole point. The repo is a living thing. |
| Who maintains the repo? | Whoever volunteers. One person reviews monthly, keeps it organized. |
| Can new team members use these skills? | Yes — clone the repo, run the skills. That's the power of a shared library. |

### Parking Lot Template
Questions I couldn't answer this session:
1. ___

---

## Cross-Session Facilitator Principles

1. **Never talk for more than 10 minutes straight.** If you're talking, they're not building.
2. **Demo first, explain second.** Show the output, then explain how it happened.
3. **Real work only.** Every exercise should use real (anonymized) client data, not made-up scenarios.
4. **Name the principle.** When something works or fails, tie it to one of the 9 AI-First Principles. This builds the mental model.
5. **Progress over perfection.** "Push now, polish later" applies to every session.
6. **Celebrate contributions.** Every time someone pushes to the repo, acknowledge it.
7. **Buddy system is real.** Enforce it in Sessions 3-6. It prevents one stuck person from derailing the group.
8. **Cheat sheets are lifelines.** Print them. Hand them out. People will use them more than your slides.
9. **Use your own experience.** You've been using Claude Code for 2 months. Your real examples are more convincing than any script. When in doubt, show something you actually built.
10. **Parking lot is trust.** When you write a question on the parking lot and follow up next week, participants trust you more than if you'd guessed an answer.
