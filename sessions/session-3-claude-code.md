# Session 3 — Claude Code + CLAUDE.md

**Duration:** 50 minutes
**Format:** Install walkthrough + CLAUDE.md creation
**What you need:** Laptop with Terminal access, internet connection

---

## Recap + Goal (2 min)

You can write good prompts and you've set up custom instructions. Today we move from Claude Chat to Claude Code.

**Goal for today:** install Claude Code, understand token management, and create your own CLAUDE.md file.

---

## Why Claude Code (5 min)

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

---

## Terminal 101 (3 min)

A terminal is a text-based way to talk to your computer. That is all.

**How to open it:** Cmd+Space, type "Terminal", press Enter.

**Three commands you need:**

| Command | What it does | Example |
|---------|-------------|---------|
| `pwd` | Shows which folder you are in | `pwd` → `/Users/yourname` |
| `ls` | Lists files in the current folder | `ls` → shows files |
| `cd [path]` | Moves to a different folder | `cd ~/Projects` |

That is enough. Claude Code handles the rest.

---

## Step-by-Step Install (15 min)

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

### If install fails

Facilitator troubleshoots live. Common fixes:
- Node.js not installed → install from nodejs.org
- Permission error → run `sudo npm install -g @anthropic-ai/claude-code`
- Authentication issue → follow the login prompts carefully

**Fallback:** If Claude Code absolutely will not install, use VS Code with the Claude extension as an alternative for this session.

---

## Working Efficiently: Models, Plan Mode + Token Management (5 min)

### Choosing your model

Claude comes in different models. Think of them as different levels of effort:

| Model | Best for | Speed | Cost |
|-------|----------|-------|------|
| **Haiku** | Quick tasks, simple questions, formatting | Fastest | Lowest |
| **Sonnet** | Most daily work, drafting, analysis | Fast | Medium |
| **Opus** | Complex reasoning, multi-step plans, deep analysis | Slower | Highest |

**In Claude Chat:** click the model name at the top of the conversation to switch.

**In Claude Code:** type `/model` to change, or press **Shift+Tab** to use plan mode which defaults to deeper thinking.

**Rule of thumb:** start with Sonnet for most tasks. Switch to Opus when you need Claude to think harder (strategy, complex analysis). Use Haiku for quick formatting or simple lookups.

### Plan mode — think before you build

Before asking Claude Code to do something complex, press **Shift+Tab**. This enters Plan mode:
- Claude outlines what it will do before doing it
- You review the plan, adjust if needed, then approve
- Saves time, tokens, and prevents rework

**This is Principle 7: Start with a Plan.** Use it whenever you ask Claude to build, create, or restructure something.

### Token management

Tokens = units of processing. More complex tasks = more tokens = more cost. Three tools for efficiency:

| Command | When to use | What it does |
|---------|-------------|-------------|
| `/clear` | Switching to a different task | Wipes the conversation, fresh start |
| `/compact` | Conversation getting long, same task | Compresses context, keeps working |

**Rules of thumb:**
- Use plan mode before big builds — planning is cheaper than rebuilding
- Use `/clear` when you switch tasks — don't carry irrelevant context
- Simple tasks (drafting a brief, analyzing a table) cost very little
- Complex multi-step tasks (building skills, generating many files) cost more

Treat it like a shared budget — be mindful, not paranoid.

---

## CLAUDE.md + memory.md (8 min)

### CLAUDE.md — Your project instructions file

What it is: a markdown file in your project folder that Claude Code reads automatically at the start of every conversation. Think of it as custom instructions (from Session 2), but for Claude Code.

How it works: when you start Claude Code in a folder that has a CLAUDE.md file, Claude reads it before you say anything. Every conversation starts with these instructions already loaded.

**What to put in it:**
- Your role and context: "I am a growth strategist at Stretch Innovation"
- Output preferences: "Use tables over prose. Be direct."
- Project-specific rules: "All client names must be anonymized" or "Output in Dutch when generating client-facing content"
- Tools and systems you use: "We use Notion for project management, Gmail for client communication"
- What NOT to do: "Never send emails without my explicit approval"

**Where it lives:** in the root of your project folder. One CLAUDE.md per project.

**Example:**

```markdown
# Growth Team — Stretch Innovation

## Who I Am
Growth strategist at a B2B consultancy. Non-technical.

## Output Rules
- Tables over prose
- Be direct, no filler
- Always include next steps

## Project Context
- Clients are typically scale-ups, 50-200 employees
- We use RTCF for prompt structure

## Safety
- Never send emails without explicit approval
- Anonymize all client names in examples
```

### memory.md — Persistent memory across conversations

What it is: a file where Claude stores things it learns about you across conversations. Unlike CLAUDE.md (which you write), memory builds up over time as you work with Claude.

How it works: Claude can save notes to memory (preferences, decisions, context). Next conversation, it reads the memory and picks up where it left off.

**What gets stored:** your preferences, recurring patterns, things you've told Claude to remember.

**You can read and edit it.** It is just a file. You can open it, change it, delete things.

**Key difference:** CLAUDE.md = instructions you write. memory.md = notes Claude accumulates. Both make Claude smarter about your work over time.

---

## Guided Exercise (10 min)

### 1. Install Claude Code (if not done yet)

If you did not finish installation during the install block, do it now. Use the buddy system.

### 2. First command

Once Claude Code is running, type:

> "Read the README.md and tell me what this repo is about"

### 3. Create your CLAUDE.md

In Claude Code, type:

> "Create a CLAUDE.md file in this folder. Include: my role (growth [strategist/engineer] at Stretch Innovation), my output preferences (tables over prose, direct, no filler), and one project-specific rule."

Claude will create the file for you. Read what it wrote. Edit if needed.

### 4. Test it

Type `/clear` to reset the conversation. Then ask Claude a question — anything related to your work.

Notice how it already knows your role and preferences without you repeating them. That is CLAUDE.md working.

---

## Close (2 min)

### Verification

Quick hands up: does everyone have Claude Code working?

Anyone stuck → we will do a 15-minute troubleshooting slot before Session 4 starts. Let the facilitator know now so we can prepare.

### Homework

Open Claude Code once this week. Do one growth task. Notice how CLAUDE.md shapes the output.

### Next session

Next week: we connect to each other with GitHub.
