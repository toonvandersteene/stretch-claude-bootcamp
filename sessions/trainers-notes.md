# Claude Bootcamp — Trainer's Notes

Complete facilitator guide for all 8 sessions. These notes are also embedded in the speaker notes of each slide deck (`slides/session-X.pptx`).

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

## Session 1 — What is Claude + Why It Matters for Growth

**Duration:** 49 min | **Vibe:** Energetic, low-pressure, hands-on from minute 10

### Opening (2 min)
- Welcome warmly. Set the tone: hands-on, not a lecture.
- Ask: "Who has used ChatGPT or Claude before?" — calibrate to the room.
- Say: "By the end of this hour, everyone will have used Claude for a real growth task."

### Concept + Demo (12 min)
- **AI in 2 min:** Don't over-explain. "Claude is a language model. It processes text. Very good at reading, writing, structuring, reasoning. Not magic."
- **Good at / Not good at table:** Go through quickly. For each bullet, give a one-line example. Don't oversell. Be matter-of-fact.
- **9 AI-First Principles (4 min):** Don't lecture on each principle. Present the three clusters (Mindset, Input quality, Workflow). Hand out the reference card. Say: "These become second nature. By Session 8 you'll have used every single one."
- **Live demo:** Paste a real (anonymized) brief. Ask for an ICP. Let the room see the output. This is the "wow" moment. Don't rush — let people read.

### Guided Exercise (15 min)
- Walk around. Help people who don't have content to paste — provide anonymized briefs.
- Common blocker: people don't know what to ask. Give them the exact prompts from the cheat sheet.
- After 10 min, prompt: "Now iterate — ask Claude to improve one thing."
- This is Principle 5 (Don't Be Stingy on Input) in action.

### Prompt Battle (12 min)
- Competitive and fun. Lean into it.
- Time the 3 minutes strictly.
- After outputs are shared, do a quick hand-raise vote.
- Debrief: "Which of the 9 principles did the winning prompt follow best?" The winner probably gave more context (P4) and more detail (P5). This makes principles concrete.

### Close (3 min)
- Run the confidence pulse: "Rate 1-5: how confident are you using AI for growth work?"
- Record responses — this is the baseline for Session 8 comparison.
- Homework: use Claude once this week, screenshot the result.

### Watch For
- People comparing Claude to ChatGPT — redirect: "Both are tools. We're learning to use this one."
- Skeptics — let the output speak. Don't argue the value proposition, demonstrate it.
- Over-enthusiasts — temper expectations early: "Useful, not magical."

---

## Session 2 — Prompt + Context Engineering

**Duration:** 45 min | **Vibe:** Analytical, before/after comparisons, aha moments

### Opening (2 min)
- Homework check: "Who used Claude this week? What did you try?" Get 2-3 quick shares.
- Transition: "Today we learn WHY some prompts work and others don't."

### Concept + Demo (8 min)
- **Bad prompt demo:** Actually run "Write me some LinkedIn ad copy" live. Show the mediocre output. Let the room see it.
- **RTCF framework:** Walk through each letter with the LinkedIn ad example. R = "You are a performance marketer." T = "Write 3 LinkedIn ad variants." C = "ICP: Heads of Marketing at scale-ups." F = "Headline max 70 chars + body max 150 chars + CTA."
- **Run the improved prompt live.** The difference should be dramatic.
- **Context engineering:** "The LLM is a CPU, context is RAM, you are the OS." Say it once, don't belabor it.
- **Demo:** Same prompt WITH a client brief vs. WITHOUT. Let the room react to the difference.

### Before/After Exercise (15 min)
- Walk around. Most people struggle with R (Role). Coach them: "What role would you give to a freelancer doing this task? Say that."
- After 10 min: "Now compare your two outputs side by side. What changed?"

### Context Loading Test (12 min)
- If people don't have a document, provide anonymized briefs.
- The difference should be obvious. Ask: "Would you send the no-context version to a client?" The answer is always no.

### Close (3 min)
- Emphasize: the prompts they save this week become the raw material for skills in Session 5.
- 1-2 people share their before/after.

### Watch For
- People who write "good" prompts that are actually still vague — push them to add specifics.
- Confusion about R vs. C — Role is WHO Claude is, Context is WHAT Claude knows.

---

## Session 3 — Claude Code + Terminal

**Duration:** 50 min | **Vibe:** Hands-on, patient, supportive — highest-risk session

### Pre-Session (10 min before start)
- Test your own Claude Code install.
- Have the install commands visible on screen before anyone arrives.
- Have VS Code with Claude extension as backup.

### Opening (2 min)
- Quick: "Last week, RTCF. Today, install Claude Code and use it."
- Acknowledge: "Installs can be frustrating. Buddy system: help your neighbor."

### Concept + Demo (13 min)
- **Console vs. Code table:** Simple rule: "If you need Claude to work with YOUR stuff, use Claude Code."
- **Terminal 101:** Three commands only. Don't teach more. "These three are all you need."
- **Plan mode (Shift+Tab):** Demo it live. Type a complex request, show the plan, approve it. Say: "Every time you ask Claude to build something complex, plan first." (Principle 7)
- **Context management (/clear, /compact):** Show both. Explain when to use each. Connect to Principle 8.
- **Token cost:** Don't scare people. "Think of it like electricity. You don't panic about the bill, but you turn off the lights."

### Install + First Task (15 min)
- Screen-share every step. Wait for the room at each step.
- Common issues:
  - Node.js not installed → nodejs.org, LTS version
  - Permission error → `sudo npm install -g @anthropic-ai/claude-code`
  - Auth issues → follow prompts carefully, try again
- If someone is stuck after 5 min, pair them with a buddy.
- Once running, first task: "Read the README.md." Then: try Plan mode (Shift+Tab).

### Explore (12 min)
- Remind them: "/clear between tasks."
- Walk around. Help people with command formatting.
- If output is vague: "Remember RTCF from last week."

### Close (3 min)
- Verification: "Hands up if Claude Code is working."
- Anyone stuck → 15-min troubleshooting slot before Session 4.

### Watch For
- Frustration during install — stay calm, stay supportive.
- People who installed but don't know what to ask — give them exact prompts from the cheat sheet.
- The buddy system is critical this session. Enforce it.

---

## Session 4 — GitHub + The Shared Repo

**Duration:** 45 min | **Vibe:** Collaborative, celebratory (first shared contributions)

### Opening (2 min)
- "Everyone has Claude Code. Now we connect to each other."

### Concept + Demo (8 min)
- Keep git minimal. Five words: clone, commit, push, pull, repo.
- Metaphor: "Clone = download, push = upload, pull = refresh."
- Don't mention branches, merge conflicts, or anything advanced.
- Demo: clone → edit → commit → push → refresh GitHub in browser.

### Clone + Add Name (15 min)
- Screen-share every step. After each person pushes, refresh GitHub and show their name.
- This is the payoff: "Look, your name is live."
- If someone gets a git error: `git pull` first, then try again.
- Don't troubleshoot complex merge issues. Help them get one commit through.

### Create Template (12 min)
- Help people pick the right prompts/ subfolder (strategy, execution, data, client-comms).
- If stuck: "What task did you do last week where Claude helped? Turn that prompt into a template."
- Check the repo periodically. Celebrate contributions.

### Close (3 min)
- Show the repo on screen: "Look at what we built in 45 minutes."
- 1-2 people walk through their template.

### Watch For
- Git errors — most are solved by `git pull` first.
- People afraid to push "bad" content — reassure: "Everything can be changed. Push first, improve later."
- Have GitHub Desktop installed as a fallback GUI.

---

## Session 5 — Skills: Using + Building

**Duration:** 48 min | **Vibe:** Level-up moment — from users to builders

### Opening (2 min)
- "Remember the templates you pushed last week? Today we turn them into commands."

### Concept + Demo (8 min)
- Show the folder structure. Open a SKILL.md. "This is a text file with instructions. Nothing technical."
- **Instructions vs. Tools distinction:** Brief. Key message: "If output is inconsistent, make instructions more specific FIRST. Don't assume you need a script."
- **Live demo:** Run /experiment-brief. Let output generate. Then open the SKILL.md and point: "See this instruction? That's why the output has that section."

### Run Pre-loaded Skills (15 min)
- Let people explore. After running each skill, make sure they open the SKILL.md.
- Debrief: "How specific were the instructions vs. the output?"

### Build Your First Skill (12 min)
- Circulate. Most common issue: vague SKILL.md files.
- Coach: "What output sections do you want? What format? How many items per section?"
- If someone finishes early: test someone else's skill and give feedback.

### Close (3 min)
- 1-2 live demos. Quick feedback.
- "Next week: Claude connects to your tools."

### Watch For
- Overly ambitious skills — coach: "Start narrow. One deliverable. You can always add more."
- People who generate a SKILL.md with Claude Code but don't test it — push them to run it.

---

## Session 6 — MCPs: Connecting Claude to Your Tools

**Duration:** 45 min | **Vibe:** Magic moment — Claude reads your Notion, drafts your emails

### Pre-Session
- Test ALL three MCPs on your machine.
- Have settings files ready to distribute.
- Know the common error messages and fixes.

### Opening (2 min)
- "Skills tell Claude WHAT to do. MCPs give Claude access to WHERE your data lives."

### Concept + Demo (8 min)
- Don't explain the protocol. "It's a plugin."
- **Full chain demo:** Notion → recommendations → Gmail draft. Run it live, step by step. Pause after each step.
- Principle 1 applies: "Review the email before sending."

### Set Up + First Task (15 min)
- Walk around. Most common issue: MCP not connecting.
- Check settings files. If it doesn't work, pair with someone whose does.
- Goal: everyone gets at least one MCP working.

### Combine MCP + Skill (12 min)
- If someone chains Notion + skill + Gmail, celebrate it.
- If people are stuck: simpler version — one MCP + one prompt.

### Close (3 min)
- "Next week: build session. Think about what recurring task you want to automate."

### Watch For
- Auth prompts confusing people — explain: "Claude is asking permission. Say yes."
- MCPs that connect but return nothing useful — help them phrase the request better.

---

## Session 7 — AI Safety, Guardrails + Build Session

**Duration:** 50 min | **Vibe:** Practical safety (not a lecture), then focused building

### Opening (2 min)
- "10 min on safety. Then you build."

### AI Safety (10 min)
- **Three risks:** Give a real example for each. Hallucination: "Claude says market grew 34% — made it up." Loops: "Claude tries to fix a file 15 times." Unintended actions: "Claude sends instead of drafts."
- **Sorcerer's Apprentice:** "The apprentice told the broom to carry water. Didn't say when to stop."
- **What to share / not share:** Don't read the slide. "Left column safe, right column never."
- Move on. Don't dwell.

### Capstone Brief (3 min)
- "Build something boring that saves you 30 minutes every week."
- Show the demo format. Release them to build.

### Build Time (27 min)
- Timer visible. Check-ins:
  - 10 min: "Everyone should have a SKILL.md by now."
  - 20 min: "Testing time — run your skill."
  - 25 min: "Push and practice your demo."
- Common coaching: vague SKILL.md files. Push specificity.

### Close (2 min)
- "Hands up if you have something pushed." Anyone who doesn't → help them push before they leave.

### Watch For
- People paralyzed by choice — give them ONE suggestion based on what they've done in previous sessions.
- People polishing instead of pushing — "Push now, polish later. Done beats perfect."

---

## Session 8 — Demo Day

**Duration:** 45 min | **Vibe:** Celebration, pride, energy

### Setup
- Repo open on screen.
- Timer visible (4 min per person).
- Voting mechanism ready (hand-raise or Slack poll).
- Session 1 confidence scores ready for comparison.

### Demos (40 min)
- Time strictly. 30-second warning at 3:30.
- After each demo: "One thing you'd use or steal from this?"
- If someone didn't build anything: walk through a skill they used and how they'd improve it.
- If group is 8+: consider splitting into two groups.

### Voting
- "Most Useful for Client Work" — which would you actually use tomorrow?
- "Most Creative Workflow" — which surprised you?
- Celebrate the winners. Celebrate everyone.

### Confidence Pulse
- Show Session 1 numbers side by side with today's. Let the delta speak.

### Close (5 min)
- Walk through the repo one last time: "Look at what 8 people built in 8 weeks."
- Assign repo maintainer (volunteer or nominate).
- Go around the room: one sentence about what they'll use next week.
- End on energy: "Eight sessions. Real skills. A shared library. Well done."

### Watch For
- Demos going long — be strict on time. It's respectful to everyone.
- Energy dipping — keep transitions fast.
- People who are proud of what they built — amplify that energy.

---

## Cross-Session Facilitator Principles

1. **Never talk for more than 10 minutes straight.** If you're talking, they're not building.
2. **Demo first, explain second.** Show the output, then explain how it happened.
3. **Real work only.** Every exercise should use real (anonymized) client data, not made-up scenarios.
4. **Name the principle.** When something works or fails, tie it to one of the 9 AI-First Principles. This builds the mental model.
5. **Progress over perfection.** "Push now, polish later" applies to every session.
6. **Celebrate contributions.** Every time someone pushes to the repo, acknowledge it. The repo is the shared achievement.
7. **Buddy system is real.** Enforce it in Sessions 3-6. It prevents one stuck person from derailing the group.
8. **Cheat sheets are lifelines.** Print them. Hand them out. People will use them more than your slides.
