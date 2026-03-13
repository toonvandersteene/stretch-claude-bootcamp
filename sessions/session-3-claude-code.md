# Session 3 — Claude Code + Terminal

**Duration:** 45 minutes
**Format:** Install walkthrough + hands-on growth tasks
**What you need:** Laptop with Terminal access, internet connection

---

## Recap + Goal (2 min)

Last week: everyone can write good prompts with RTCF.

**Goal for today:** install Claude Code and use it for growth tasks. Claude Code = Claude in your terminal, working with your files.

---

## Concept + Demo (8 min)

### What is Claude Code

Same Claude, but running in your terminal. It can:
- Read files on your computer
- Create and edit files
- Run commands
- Connect to external tools (Notion, Gmail, databases)

### When to use Console vs. Code

| Console (claude.ai) | Claude Code (terminal) |
|---------------------|----------------------|
| Quick one-off questions | Working with local files and folders |
| Simple drafts | Multi-file / multi-step tasks |
| No setup needed | Connecting to other tools (Notion, Gmail, etc.) |
| Brainstorming | Building reusable skills |

**Rule of thumb:** if you need Claude to work with YOUR stuff (files, folders, tools), use Claude Code. If you just need a quick answer or draft, use Console.

### Terminal 101

A terminal is a text-based way to talk to your computer. That is all.

**How to open it:** Cmd+Space, type "Terminal", press Enter.

**Three commands you need:**

| Command | What it does | Example |
|---------|-------------|---------|
| `pwd` | Shows which folder you are in | `pwd` → `/Users/yourname` |
| `ls` | Lists files in the current folder | `ls` → shows files |
| `cd [path]` | Moves to a different folder | `cd ~/Projects` |

That is enough. Claude Code handles the rest.

### Live demo

1. Open Terminal
2. `cd` to a project folder
3. Start Claude Code
4. Ask it to analyze a CSV file
5. Show it generating a performance report and saving it to a file

**Facilitator note:** use a real (anonymized) dataset. Show that Claude Code reads the file, processes it, and writes output — all from one conversation.

---

## Guided Exercise (15 min) — Install + First Growth Task

### Step-by-step install

Facilitator screen-shares. Everyone follows along.

```bash
# Step 1: Check if Node.js is installed
node --version
```

If you see a version number (e.g., `v20.11.0`), you are good. If you see "command not found":
- Go to [nodejs.org](https://nodejs.org)
- Download the LTS version
- Install it
- Close and reopen Terminal
- Try `node --version` again

```bash
# Step 2: Install Claude Code
npm install -g @anthropic-ai/claude-code

# Step 3: Navigate to the bootcamp folder
cd ~/Projects/stretch-claude-bootcamp

# Step 4: Start Claude Code
claude

# Step 5: Authenticate when prompted (follow the on-screen instructions)
```

### Buddy system

Pair up. If your neighbor is stuck, help them. Installation issues are normal — do not let them derail you.

### First task

Once Claude Code is running, try ONE of these:

1. **Orientation:** "Read the README.md and tell me what this repo is about"
2. **Content generation:** "Draft a 5-email cold outreach sequence for [describe your ICP] and save it to a file called outreach-sequence.md"
3. **Brief writing:** "I have this hypothesis: [describe it]. Generate an experiment brief and save it to a file"

### If install fails

Facilitator troubleshoots live. Common fixes:
- Node.js not installed → install from nodejs.org
- Permission error → run `sudo npm install -g @anthropic-ai/claude-code`
- Authentication issue → follow the login prompts carefully

**Fallback:** If Claude Code absolutely will not install, use VS Code with the Claude extension as an alternative for this session.

---

## Open Challenge (12 min) — Explore

Try 3 different growth tasks in Claude Code:

1. **Landing page copy:** "Draft landing page copy for a client's lead magnet about [topic]. Save it to a file."
2. **Funnel analysis:** "Here is a pirate funnel: [paste numbers]. Analyze it and identify the weakest conversion step."
3. **Channel mix:** "Generate a channel mix recommendation for a [budget] budget targeting [ICP]."

**What to notice:** Claude Code can:
- Save files to your computer
- Work with multiple files in one conversation
- Build on previous context (ask a follow-up and it remembers what you discussed)

This is the difference from Console. Claude Code works WITH your files, not just in a chat window.

---

## Show & Share (5 min)

1-2 people show what they generated in Claude Code.

**Questions to ask:**
- What was different from using Console?
- What felt easier? What felt harder?

---

## Close (3 min)

### Takeaway

Claude Code = Claude that works with your files and tools. Everything from here builds on this. We will use Claude Code in every remaining session.

### Homework

Open Claude Code once this week. Do one growth task. Screenshot the result.

### Verification

Quick hands up: does everyone have Claude Code working?

Anyone stuck → we will do a 15-minute troubleshooting slot before Session 4 starts. Let the facilitator know now so we can prepare.
