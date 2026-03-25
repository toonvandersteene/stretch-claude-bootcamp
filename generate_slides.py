"""
Generate branded slide decks for Claude Bootcamp — 8 sessions.
Stretch Innovation branding + Minto Pyramid Principle structure.
Trainer's notes in speaker notes section of each slide.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# --- Brand constants ---
BLACK_PEARL = RGBColor(0x06, 0x09, 0x1D)
AQUAMARINE = RGBColor(0x9F, 0xFF, 0xDC)
INDIGO = RGBColor(0x5F, 0x6B, 0xD3)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xEB, 0xEF, 0xF4)
DARK_ACCENT = RGBColor(0x17, 0x1F, 0x50)
FONT = "Inter"
LOGO_WHITE = os.path.expanduser(
    "~/Downloads/Brandbook/Stretch - Branding/Logo/Full Logo/png/stretch_logo_full_white.png"
)
LOGO_BLACK = os.path.expanduser(
    "~/Downloads/Brandbook/Stretch - Branding/Logo/Full Logo/png/stretch_logo_full_black.png"
)
OUTPUT_DIR = os.path.expanduser("~/Projects/stretch-claude-bootcamp/slides")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


def new_prs():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    return prs


def add_dark_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = BLACK_PEARL


def add_white_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = WHITE


def add_light_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_GRAY


def add_accent_bar(slide, color=AQUAMARINE):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.08), SLIDE_HEIGHT
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def add_bottom_bar(slide, color=AQUAMARINE):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.1), SLIDE_WIDTH, Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def add_logo(slide, dark_bg=True):
    logo = LOGO_WHITE if dark_bg else LOGO_BLACK
    if os.path.exists(logo):
        slide.shapes.add_picture(logo, Inches(10.5), Inches(6.7), Inches(2.2))


def set_text(tf, text, size=18, color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name=FONT):
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return p


def add_paragraph(tf, text, size=18, color=WHITE, bold=False, space_before=Pt(6), space_after=Pt(6), font_name=FONT):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.space_before = space_before
    p.space_after = space_after
    return p


def add_notes(slide, text):
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text


# --- Slide types ---

def title_slide(prs, session_num, title, subtitle, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    add_dark_bg(slide)
    add_bottom_bar(slide)
    add_logo(slide, dark_bg=True)

    # Session number
    txBox = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(10), Inches(1))
    tf = txBox.text_frame
    set_text(tf, f"SESSION {session_num}", size=16, color=AQUAMARINE, bold=True)

    # Title
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.2), Inches(10), Inches(2))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, title.upper(), size=40, color=WHITE, bold=True)

    # Subtitle
    txBox = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(1.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, subtitle, size=20, color=LIGHT_GRAY, bold=False)

    if notes:
        add_notes(slide, notes)
    return slide


def scr_slide(prs, situation, complication, resolution, notes=""):
    """Minto SCR slide — sets up the session logic."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_bg(slide)
    add_accent_bar(slide)
    add_logo(slide, dark_bg=True)

    # Header
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(10), Inches(0.6))
    tf = txBox.text_frame
    set_text(tf, "WHERE WE ARE", size=14, color=AQUAMARINE, bold=True)

    y = 1.3
    for label, text, color in [
        ("SITUATION", situation, WHITE),
        ("COMPLICATION", complication, AQUAMARINE),
        ("RESOLUTION", resolution, WHITE),
    ]:
        # Label
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(y), Inches(2.5), Inches(0.5))
        tf = txBox.text_frame
        set_text(tf, label, size=13, color=INDIGO, bold=True)

        # Text
        txBox = slide.shapes.add_textbox(Inches(3.2), Inches(y), Inches(9), Inches(1.2))
        tf = txBox.text_frame
        tf.word_wrap = True
        set_text(tf, text, size=20, color=color, bold=False)
        y += 1.8

    if notes:
        add_notes(slide, notes)
    return slide


def content_slide(prs, action_title, bullets, notes="", dark=True):
    """Standard content slide with Minto action title + supporting bullets."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    if dark:
        add_dark_bg(slide)
        add_accent_bar(slide)
        add_logo(slide, dark_bg=True)
        title_color = WHITE
        bullet_color = LIGHT_GRAY
    else:
        add_white_bg(slide)
        add_accent_bar(slide, color=INDIGO)
        add_logo(slide, dark_bg=False)
        title_color = BLACK_PEARL
        bullet_color = BLACK_PEARL

    # Action title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(11.5), Inches(1.2))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, action_title.upper(), size=28, color=title_color, bold=True)

    # Bullets
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.0), Inches(11.5), Inches(4.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    first = True
    for bullet in bullets:
        if first:
            set_text(tf, f"  {bullet}", size=20, color=bullet_color)
            first = False
        else:
            add_paragraph(tf, f"  {bullet}", size=20, color=bullet_color, space_before=Pt(12))

    if notes:
        add_notes(slide, notes)
    return slide


def table_slide(prs, action_title, headers, rows, notes="", dark=True):
    """Slide with action title + table."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    if dark:
        add_dark_bg(slide)
        add_accent_bar(slide)
        add_logo(slide, dark_bg=True)
        title_color = WHITE
    else:
        add_white_bg(slide)
        add_accent_bar(slide, color=INDIGO)
        add_logo(slide, dark_bg=False)
        title_color = BLACK_PEARL

    # Action title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(11.5), Inches(1))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, action_title.upper(), size=28, color=title_color, bold=True)

    # Table
    cols = len(headers)
    tbl_rows = len(rows) + 1
    left = Inches(0.5)
    top = Inches(1.8)
    width = Inches(12)
    height = Inches(0.5 * tbl_rows)

    table_shape = slide.shapes.add_table(tbl_rows, cols, left, top, width, height)
    table = table_shape.table

    # Style header row
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(14)
            paragraph.font.bold = True
            paragraph.font.name = FONT
            paragraph.font.color.rgb = BLACK_PEARL if not dark else BLACK_PEARL
        cell.fill.solid()
        cell.fill.fore_color.rgb = AQUAMARINE

    # Style data rows
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = table.cell(r + 1, c)
            cell.text = str(val)
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.size = Pt(14)
                paragraph.font.name = FONT
                paragraph.font.color.rgb = WHITE if dark else BLACK_PEARL
            cell.fill.solid()
            cell.fill.fore_color.rgb = (
                RGBColor(0x0E, 0x12, 0x30) if dark else RGBColor(0xF5, 0xF5, 0xF5)
            ) if r % 2 == 0 else (
                RGBColor(0x14, 0x19, 0x40) if dark else WHITE
            )

    if notes:
        add_notes(slide, notes)
    return slide


def exercise_slide(prs, title, instructions, notes=""):
    """Exercise instruction slide — light background for visibility."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_light_bg(slide)
    add_accent_bar(slide, color=INDIGO)
    add_logo(slide, dark_bg=False)

    # Label
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(4), Inches(0.5))
    tf = txBox.text_frame
    set_text(tf, "EXERCISE", size=14, color=INDIGO, bold=True)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.9), Inches(11.5), Inches(1))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, title, size=26, color=BLACK_PEARL, bold=True)

    # Instructions
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(11.5), Inches(4.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    first = True
    for inst in instructions:
        if first:
            set_text(tf, f"  {inst}", size=18, color=BLACK_PEARL)
            first = False
        else:
            add_paragraph(tf, f"  {inst}", size=18, color=BLACK_PEARL, space_before=Pt(10))

    if notes:
        add_notes(slide, notes)
    return slide


def close_slide(prs, takeaway, homework="", notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_dark_bg(slide)
    add_bottom_bar(slide, color=INDIGO)
    add_logo(slide, dark_bg=True)

    # Label
    txBox = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(4), Inches(0.5))
    tf = txBox.text_frame
    set_text(tf, "TAKEAWAY", size=14, color=AQUAMARINE, bold=True)

    # Main takeaway
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.2), Inches(10), Inches(2))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, takeaway, size=28, color=WHITE, bold=True)

    if homework:
        txBox = slide.shapes.add_textbox(Inches(1), Inches(4.8), Inches(10), Inches(1.5))
        tf = txBox.text_frame
        tf.word_wrap = True
        set_text(tf, "HOMEWORK", size=14, color=INDIGO, bold=True)
        add_paragraph(tf, homework, size=18, color=LIGHT_GRAY, space_before=Pt(8))

    if notes:
        add_notes(slide, notes)
    return slide


# ============================================================
# SESSION 1 — How Claude Thinks + Why It Matters
# ============================================================
def build_session_1():
    prs = new_prs()

    title_slide(prs, 1,
        "How Claude Thinks + Why It Matters",
        "By the end of today, everyone has used Claude for a real growth task\nand understands why it works the way it does.",
        notes="TRAINER'S NOTES: Welcome everyone warmly. Set the tone: this is hands-on, not a lecture. "
              "Acknowledge range of experience levels. Key message: understanding how Claude thinks "
              "changes how you use it. Ask: 'Who has used ChatGPT or Claude before?' — calibrate to the room."
    )

    scr_slide(prs,
        "AI tools are available to everyone on the team — Claude, ChatGPT, Copilot, and more.",
        "Most teams use AI generically: 'write me an email,' 'summarize this.' They get generic output and conclude AI isn't that useful.",
        "Understand how Claude actually works — token prediction, context, no memory — and you can use it specifically for growth work.",
        notes="TRAINER'S NOTES: Don't dwell on this slide. It sets context in 30 seconds. "
              "The complication should feel real — most people have tried AI and been underwhelmed. "
              "Transition: 'Let me show you WHY that happens and how to fix it.'"
    )

    content_slide(prs,
        "How Claude reasons — token prediction, not thinking",
        [
            "Claude predicts the next word based on everything before it. That's it.",
            "Context window: Claude can only see what's in the current conversation.",
            "No memory: when you start a new chat, Claude knows nothing about you.",
            "Hallucination: Claude will confidently generate plausible but wrong information.",
            "",
            "Mental model: Claude is a CPU. Your input is RAM. You are the operating system.",
            "The OS decides what to load, what to run, and what to trust.",
        ],
        notes="TRAINER'S NOTES: The CPU/RAM/OS metaphor is the anchor for the whole bootcamp. "
              "Say it once, write it on the whiteboard, and reference it all session. "
              "Hallucination example: 'Claude will say a market grew 34% — and make that number up.' "
              "Let that land. Then: 'That's why Principle 1 is You Are Responsible.'"
    )

    table_slide(prs,
        "Claude Chat vs. Cowork vs. Code — three tools, different jobs",
        ["Tool", "What it is", "Use when"],
        [
            ["Claude Chat", "Browser-based conversation (claude.ai)", "Quick questions, brainstorming, one-off drafts"],
            ["Claude Cowork", "Claude working alongside you in a project", "Longer tasks with documents and iteration"],
            ["Claude Code", "Claude in your terminal, working with your files", "Multi-step workflows, file operations, tool connections"],
        ],
        notes="TRAINER'S NOTES: Simple framing: 'Chat is for quick stuff. Cowork is for project work. "
              "Code is for power users — that's where we're headed by Session 3.' "
              "Today everyone uses Chat. Don't overwhelm with Code yet — just plant the seed."
    )

    content_slide(prs,
        "9 principles will guide everything we build in this bootcamp",
        [
            "These come from real teams that have shipped AI workflows.",
            "We won't memorize them today — we'll practice each one across 8 sessions.",
            "Keep the reference card. When something goes wrong, a principle usually explains why.",
        ],
        notes="TRAINER'S NOTES: This is a framing slide. Don't lecture on each principle — "
              "the next slide shows all 9, then you move on. Say: 'These will become second nature. "
              "By Session 8 you'll have used every single one.' Hand out the printed reference card now."
    )

    table_slide(prs,
        "The 9 AI-first principles — your operating system for AI work",
        ["#", "Principle", "In plain language"],
        [
            ["1", "You Are Responsible", "Your name on it = your responsibility"],
            ["2", "Build for Yourself First", "Test on your own work before sharing"],
            ["3", "Narrow Scope", "Solve one problem at a time"],
            ["4", "Speak the Right Language", "Match your input to the task"],
            ["5", "Don't Be Stingy on Input", "More detail in = better output"],
            ["6", "Stick to the Point", "Focused instructions, not everything at once"],
            ["7", "Start with a Plan", "Plan before building"],
            ["8", "Start with a Clean Slate", "Reset conversations when switching tasks"],
            ["9", "Don't Build Your Own Agent", "Use Claude directly when it solves the problem"],
        ],
        notes="TRAINER'S NOTES: Walk through the three clusters quickly: "
              "Mindset (1-3): 'These are about YOUR role.' "
              "Input quality (4-6): 'These are about what you GIVE Claude.' "
              "Workflow (7-9): 'These are about HOW you work with Claude.' "
              "Don't explain each one in detail — they'll experience them. "
              "Highlight Principle 1 as the most important: 'Everything else follows from this.'"
    )

    content_slide(prs,
        "Live demo: watch how input quality changes output quality",
        [
            "Watch: I'll run the same task twice in Claude Chat.",
            "",
            "Round 1: vague prompt, no context — see what comes back.",
            "Round 2: specific role, real context, clear format — see the difference.",
            "",
            "The model didn't change. The input did.",
            "This is Principle 5 in action: Don't Be Stingy on Input.",
        ],
        notes="TRAINER'S NOTES: This is the 'aha' moment. Use a real (anonymized) growth task. "
              "Run the vague prompt first — let the room see the generic output. "
              "Then run the detailed version. The contrast should be dramatic. "
              "Say: 'Same Claude. Different input. That's the entire skill.'"
    )

    exercise_slide(prs,
        "Guided exercise: pick one growth task and run it (10 min)",
        [
            "Open claude.ai. Pick ONE real task from your current work:",
            "",
            "Examples: draft a client update, analyze campaign numbers,",
            "build an ICP, write experiment hypotheses, structure a messy brief.",
            "",
            "Run it. Then iterate once: ask Claude to improve one specific thing.",
            "",
            "Notice: the second output is better. That's the core skill — iteration.",
        ],
        notes="TRAINER'S NOTES: Walk around. Help people who are stuck with what to try. "
              "Common blocker: people don't have a task handy. Have 2-3 anonymized briefs ready to share. "
              "After 7 minutes, prompt: 'Now iterate — ask Claude to improve one thing.' "
              "This is Principle 5 in action. Debrief: 'What changed in the second output?'"
    )

    exercise_slide(prs,
        "Prompt Battle: same scenario, different prompts (8 min)",
        [
            "Everyone gets the same scenario:",
            "  B2B SaaS company selling to mid-market CFOs.",
            "  Product: forecasting tool. You need a value proposition.",
            "",
            "Rules:",
            "  1. Write your own prompt (3 min)",
            "  2. Generate the value proposition with Claude",
            "  3. Share your best output",
            "  4. Group votes: whose value prop is most compelling?",
            "",
            "Debrief: what did the winning prompt do differently?",
        ],
        notes="TRAINER'S NOTES: This is competitive and fun — lean into it. "
              "Time the 3 minutes strictly. After outputs are shared, do a quick hand-raise vote. "
              "In the debrief, connect to the mental model: the winner loaded better context into RAM. "
              "The CPU (Claude) was the same for everyone. The OS (the person) made the difference."
    )

    close_slide(prs,
        "Better input = better output. Every time.\nYou are the operating system — Claude is the CPU.",
        "Use Claude once this week for a real task. Screenshot the result — we share next week.",
        notes="TRAINER'S NOTES: Quick close. Remind them of the 9 principles card and the CPU/RAM/OS model. "
              "Run the confidence pulse: 'Rate 1-5: how confident are you using AI for growth work?' "
              "Record responses — this is the baseline we compare against in Session 8. "
              "End on energy: 'Next week we learn to make every prompt consistently great.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-1-claude-basics.pptx"))
    print("Session 1 done")


# ============================================================
# SESSION 2 — Prompt Engineering + Repeatable Prompts
# ============================================================
def build_session_2():
    prs = new_prs()

    title_slide(prs, 2,
        "Prompt Engineering + Repeatable Prompts",
        "Learn to write prompts that get consistently good output,\nthen save them so you never start from scratch again.",
        notes="TRAINER'S NOTES: Start with homework check: 'Who used Claude this week? What did you try?' "
              "Get 2-3 quick shares. Then transition: 'Today we learn WHY some prompts work and others don't — "
              "and how to save the good ones so you never rewrite them.'"
    )

    scr_slide(prs,
        "Last week everyone used Claude and saw it can produce useful output when you give it good input.",
        "But the output quality was inconsistent — some prompts got great results, others got generic fluff. And every time you start a new chat, you start from zero.",
        "Today: the RTCF framework for consistent prompts, context engineering to make output specific, and custom instructions so Claude always knows who you are.",
        notes="TRAINER'S NOTES: The complication resonates because they experienced it last week. "
              "Some people got great output, some got generic stuff. The 'start from zero' point "
              "sets up custom instructions later in the session."
    )

    content_slide(prs,
        "A bad prompt gets bad output — let's see why",
        [
            'Bad prompt: "Write me some LinkedIn ad copy"',
            "Result: generic, unusable, sounds like every other ad.",
            "",
            "The prompt gave Claude nothing to work with.",
            "No audience. No value prop. No format. No tone.",
            "",
            "Remember: Claude is a CPU. This prompt loaded empty RAM.",
            "Garbage in, garbage out.",
        ],
        notes="TRAINER'S NOTES: Actually run this prompt live. Show the mediocre output. "
              "Let the room see it and react. Callback to Session 1: 'Remember the CPU/RAM/OS model? "
              "This prompt loaded almost nothing into RAM.' Then: 'Now watch what happens with RTCF.'"
    )

    table_slide(prs,
        "RTCF: four elements that make every prompt work",
        ["Letter", "Meaning", "What to include"],
        [
            ["R", "Role", "Who is Claude in this task? (growth strategist, analyst, copywriter)"],
            ["T", "Task", "What exactly should it produce? Be specific."],
            ["C", "Context", "Background: ICP, client brief, data, constraints"],
            ["F", "Format", "What should the output look like? (table, bullets, max length)"],
        ],
        notes="TRAINER'S NOTES: This is the key framework. Walk through each letter with the LinkedIn ad example: "
              "R = 'You are a performance marketer' "
              "T = 'Write 3 LinkedIn ad variants' "
              "C = 'ICP: Heads of Marketing at scale-ups, 50-200 employees. Value prop: [specific]' "
              "F = 'Headline max 70 chars + body max 150 chars + CTA' "
              "Then run the improved prompt live. The difference should be dramatic."
    )

    content_slide(prs,
        "Context engineering — callback to CPU/RAM/OS",
        [
            "Session 1: Claude is a CPU. Your input is RAM. You are the OS.",
            "",
            "Context engineering = deciding what to load into RAM.",
            "Paste the brief. Describe the ICP. Include the data. Set constraints.",
            "",
            "The more relevant context you load, the more specific the output.",
            "Same CPU, better RAM, dramatically different result.",
        ],
        notes="TRAINER'S NOTES: This is a deliberate callback to Session 1. The metaphor should already be familiar. "
              "Demo: run the exact same prompt twice — once with a pasted document, once without. "
              "The with-context version will be dramatically more specific. Let the room react. "
              "Say: 'You just upgraded the RAM. That's context engineering.'"
    )

    content_slide(prs,
        "Custom Instructions — Claude remembers who you are",
        [
            "Problem: every new chat starts from zero. Claude doesn't know your role, your style, or your work.",
            "",
            "Custom Instructions fix this. They load automatically in every conversation.",
            "Find them: claude.ai > Settings > Custom Instructions",
            "",
            "What to put in:",
            "  Your role and domain (e.g., 'I'm a growth strategist at a B2B consultancy')",
            "  Your preferences (e.g., 'tables over prose, direct language, no fluff')",
            "  Your constraints (e.g., 'always use metric system, European market context')",
            "",
            "Preview: in Session 3, we'll create CLAUDE.md — the power-user version of this.",
        ],
        notes="TRAINER'S NOTES: Show the Custom Instructions screen in claude.ai. "
              "Walk through where to find it. Show a real example — your own, if possible. "
              "Key point: 'This is the simplest way to stop repeating yourself.' "
              "The CLAUDE.md preview is a teaser — don't explain it yet, just plant the seed."
    )

    exercise_slide(prs,
        "Before/After: rewrite a bad prompt with RTCF (12 min)",
        [
            "Step 1: Write a deliberately bad prompt for a task you do weekly. Run it.",
            "Step 2: See the generic output.",
            "Step 3: Rewrite with RTCF — add Role, sharpen Task, load Context, specify Format.",
            "Step 4: Run the improved version. Compare side by side.",
            "",
            "Examples to try:",
            '  Bad: "Write an experiment brief"',
            '  Good: "You are a growth engineer. Write an experiment brief for: hypothesis [X],',
            '         targeting [ICP], measuring [metric]. Format: hypothesis, test design,',
            '         success criteria, duration, risks."',
        ],
        notes="TRAINER'S NOTES: Walk around. Most people struggle with R (Role) — they forget to set it. "
              "Coach them: 'What role would you give to a freelancer doing this task? Say that.' "
              "After 8 min: 'Now compare your two outputs side by side. What changed?' "
              "Debrief: the improved version loaded better context into RAM."
    )

    content_slide(prs,
        "Save your best prompts — you'll reuse them every week",
        [
            "A good prompt is an asset. Don't retype it every time.",
            "",
            "Template format:",
            "  # [Task Name]",
            "  Role: [who Claude is]",
            "  Task: [what to produce]",
            "  Context: [paste your brief / data here]",
            "  Format: [output structure]",
            "",
            "Save as a text file, a Notion page, or a note. Whatever you'll actually find again.",
            "In Session 5, we turn these into one-command skills.",
        ],
        notes="TRAINER'S NOTES: Show a real saved prompt template on screen. "
              "The format doesn't matter — what matters is they save it somewhere findable. "
              "Say: 'The prompts you save this week become the raw material for skills in Session 5. "
              "The better your prompts now, the better your skills later.'"
    )

    exercise_slide(prs,
        "Context Loading Test: same prompt, with vs. without a document (5 min)",
        [
            "Upload a real client brief or project document to Claude.",
            "Run your RTCF prompt WITH the document attached.",
            "",
            "Then run the SAME prompt WITHOUT the document.",
            "",
            "Compare: how much more specific is the output with context loaded?",
            "This is context engineering in action — better RAM, better output.",
        ],
        notes="TRAINER'S NOTES: Quick exercise to reinforce the concept. If people don't have a document handy, "
              "provide 2-3 anonymized briefs. The difference should be obvious. "
              "In the debrief, ask: 'Would you send the no-context version to a client?' The answer is always no."
    )

    close_slide(prs,
        "RTCF + context + custom instructions =\nconsistently better output without starting from scratch.",
        "Save 3 RTCF prompts for tasks you do weekly. Set up Custom Instructions in claude.ai.",
        notes="TRAINER'S NOTES: Two concrete homework items. Emphasize both. "
              "Quick show: 1-2 people share their before/after comparison. "
              "End with: 'Next week we install Claude Code and create CLAUDE.md — "
              "the power-user version of Custom Instructions.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-2-prompt-engineering.pptx"))
    print("Session 2 done")


# ============================================================
# SESSION 3 — Claude Code: Setup + CLAUDE.md
# ============================================================
def build_session_3():
    prs = new_prs()

    title_slide(prs, 3,
        "Claude Code — Setup + CLAUDE.md",
        "Install Claude Code, learn the terminal basics,\nand create the file that makes Claude work the way you want.",
        notes="TRAINER'S NOTES: This is the highest-risk session — installs can fail. "
              "Have a backup plan: VS Code with Claude extension. Buddy system starts now. "
              "Arrive 10 min early to test your own setup. Have the install commands ready on screen."
    )

    scr_slide(prs,
        "Everyone can write good prompts with RTCF and has Custom Instructions set up in Claude Chat.",
        "But Chat is limited — it can't read your files, save outputs, or run multi-step workflows. And Custom Instructions only work in the browser. For real work, you need Claude in your terminal with persistent configuration.",
        "Today: install Claude Code, learn 3 terminal commands, choose the right model, and create CLAUDE.md — the file that tells Claude exactly how to work with you.",
        notes="TRAINER'S NOTES: Keep this brief. The room wants to install, not listen. "
              "Callback: 'Remember Custom Instructions from last week? CLAUDE.md is the power-user version.' "
              "Transition quickly: 'Let me show you what Claude Code can do, then we install.'"
    )

    table_slide(prs,
        "Console is for quick tasks. Claude Code is for real work.",
        ["Console (claude.ai)", "Claude Code (terminal)"],
        [
            ["Quick one-off questions", "Working with local files and folders"],
            ["Simple drafts", "Multi-file / multi-step tasks"],
            ["Custom Instructions (browser only)", "CLAUDE.md + memory.md (persistent, portable)"],
            ["No setup needed", "Connecting to tools (Notion, Gmail) via MCPs"],
        ],
        notes="TRAINER'S NOTES: Simple rule: 'If you need Claude to work with YOUR stuff — files, folders, tools — "
              "use Claude Code. If you just need a quick answer, use Chat.' "
              "Highlight the CLAUDE.md row: 'This is the upgrade path from Custom Instructions.'"
    )

    content_slide(prs,
        "Terminal 101 — you only need three commands",
        [
            "pwd — shows which folder you're in (Print Working Directory)",
            "  Example: /Users/yourname/Projects",
            "",
            "ls — lists files in the current folder",
            "  Example: README.md, skills/, prompts/",
            "",
            "cd [path] — moves to a different folder (Change Directory)",
            "  Example: cd ~/Projects/stretch-claude-bootcamp",
            "",
            "That's it. Claude Code handles everything else.",
        ],
        notes="TRAINER'S NOTES: Don't teach more terminal than this. People will feel overwhelmed. "
              "Demo each one live. Say: 'Three commands. That's your entire terminal education for today.' "
              "Write them on the whiteboard so people can reference during the install."
    )

    exercise_slide(prs,
        "Install Claude Code — step by step (15 min)",
        [
            "Follow along with the screen. Buddy system: help your neighbor.",
            "",
            "Step 1:  node --version          (check if Node.js is installed)",
            "Step 2:  npm install -g @anthropic-ai/claude-code",
            "Step 3:  cd ~/Projects/stretch-claude-bootcamp",
            "Step 4:  claude                   (start Claude Code)",
            "Step 5:  Authenticate when prompted",
            "",
            "First task: 'Read the README.md and tell me what this repo is about'",
            "",
            "Stuck? Ask your buddy first, then the facilitator.",
        ],
        notes="TRAINER'S NOTES: Screen-share every step. Wait for the room. "
              "Common issues: Node.js not installed (download from nodejs.org), "
              "permission errors (try: sudo npm install -g @anthropic-ai/claude-code), "
              "auth issues (follow prompts carefully). "
              "If someone is completely stuck after 5 min, pair them with a buddy and move on. "
              "VS Code with Claude extension is the fallback."
    )

    table_slide(prs,
        "Choose the right model for the job",
        ["Model", "Best for", "Speed", "Cost"],
        [
            ["Haiku", "Quick edits, formatting, simple lookups", "Fastest", "Cheapest"],
            ["Sonnet", "Most tasks: drafting, analysis, building skills", "Fast", "Medium"],
            ["Opus", "Complex reasoning, multi-step strategy, nuanced writing", "Slower", "Highest"],
        ],
        notes="TRAINER'S NOTES: Simple rule: 'Start with Sonnet. Switch to Haiku for quick stuff, "
              "Opus when you need deep thinking.' Show how to switch models in Claude Code. "
              "Don't overthink this — Sonnet is the default and covers 80% of work."
    )

    content_slide(prs,
        "Plan mode + token management — work smart from day one",
        [
            "/clear — wipes the conversation. Use when switching tasks.",
            "/compact — compresses context but keeps working. Use in long sessions.",
            "Shift+Tab — activates Plan mode. Claude shows what it will do BEFORE doing it.",
            "",
            "Why this matters:",
            "  Planning is cheaper than rebuilding (Principle 7: Start with a Plan)",
            "  Clean slates prevent confused output (Principle 8: Start with a Clean Slate)",
            "  Tokens cost money — treat them like a shared resource",
        ],
        notes="TRAINER'S NOTES: Demo each command live after install. "
              "Type a complex request, press Shift+Tab, show the plan Claude proposes. "
              "Say: 'Think of tokens like electricity. You don't panic about the bill, but you turn off the lights. "
              "/plan and /clear are your two biggest cost-savers.'"
    )

    content_slide(prs,
        "CLAUDE.md — the file that tells Claude how to work with you",
        [
            "CLAUDE.md is a markdown file that loads automatically every time you start Claude Code.",
            "",
            "What to put in it:",
            "  Who you are and what you do",
            "  Your preferences (tables over prose, direct tone, specific formats)",
            "  Rules and constraints (e.g., 'always use RTCF,' 'never assume I know git')",
            "  Project context (what you're working on, key terminology)",
            "",
            "Where it lives: in the root of your project folder, or in ~/.claude/ for global settings.",
            "Think of it as Custom Instructions — but persistent, portable, and version-controlled.",
        ],
        notes="TRAINER'S NOTES: Show a real CLAUDE.md on screen — your own, if possible. "
              "Walk through section by section. Callback: 'Remember Custom Instructions from Session 2? "
              "This is the same idea, but it lives in a file you control. It travels with your project. "
              "And it works in Claude Code, not just the browser.'"
    )

    content_slide(prs,
        "memory.md — what Claude learns about you over time",
        [
            "memory.md is auto-generated by Claude Code as it learns your preferences.",
            "",
            "Key difference from CLAUDE.md:",
            "  CLAUDE.md = you write it. Your instructions to Claude.",
            "  memory.md = Claude writes it. What Claude has learned about you.",
            "",
            "Examples of what ends up in memory.md:",
            "  'Toon prefers tables over prose'",
            "  'Always use Belgian market context for comp benchmarks'",
            "  'Two GitHub accounts: personal vs. work'",
            "",
            "You can read and edit memory.md — it's just a file.",
        ],
        notes="TRAINER'S NOTES: Keep this brief. The distinction is simple: "
              "'CLAUDE.md is your instructions. memory.md is Claude's notes about you.' "
              "Show where memory.md lives (~/.claude/). Open one and scroll through. "
              "Say: 'Over time, Claude gets better at working with you. This is how.'"
    )

    exercise_slide(prs,
        "Create your CLAUDE.md (10 min)",
        [
            "In Claude Code, say:",
            '  "Create a CLAUDE.md file for me. I am a [role] at [company].',
            "   My preferences: [list 3-5 things].",
            '   Rules: [list 2-3 constraints]."',
            "",
            "Or write it yourself — it's just a markdown file.",
            "",
            "Minimum sections:",
            "  Who I am + what I do",
            "  Output preferences (format, tone, length)",
            "  Rules (what Claude should always/never do)",
            "",
            "Test it: start a new Claude Code session and see if it follows your instructions.",
        ],
        notes="TRAINER'S NOTES: Walk around. Help people who are stuck on what to include. "
              "Coach them: 'What do you always have to repeat to Claude? Put that in CLAUDE.md.' "
              "After 7 min: 'Start a fresh session with /clear. Ask Claude something. "
              "Does the output match your preferences now?' That's the verification."
    )

    close_slide(prs,
        "Claude Code is installed. CLAUDE.md is set up.\nFrom here, everything builds on this foundation.",
        "Refine your CLAUDE.md this week — add rules as you notice things you keep repeating. Use Claude Code for one real task.",
        notes="TRAINER'S NOTES: Quick verification: 'Hands up if Claude Code is working. "
              "Hands up if you have a CLAUDE.md.' Anyone stuck → schedule a 15-min troubleshooting slot "
              "before Session 4. Key message: 'From now on, we use Claude Code every session.' "
              "Next week: GitHub + the shared repo."
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-3-claude-code.pptx"))
    print("Session 3 done")


# ============================================================
# SESSION 4 — GitHub + The Shared Repo
# ============================================================
def build_session_4():
    prs = new_prs()

    title_slide(prs, 4,
        "GitHub + The Shared Repo",
        "Connect to the shared repo. By the end, everyone has pushed something to it.",
        notes="TRAINER'S NOTES: GitHub can feel intimidating. Key message: 'This is a shared folder with a safety net.' "
              "Have GitHub Desktop installed as a backup for anyone who can't use the terminal. "
              "The goal is NOT to teach git — it's to get everyone contributing to the shared repo."
    )

    scr_slide(prs,
        "Everyone has Claude Code running and can do growth tasks locally.",
        "But everyone's work is isolated on their own machine. There's no way to share prompts, templates, or skills across the team.",
        "Today: connect to the shared repo so the team builds a library together. One place, everyone contributes, nothing gets lost.",
        notes="TRAINER'S NOTES: Emphasize the 'team library' angle. Say: 'Imagine every good prompt anyone on the team writes, "
              "available to everyone. That's what we're building.'"
    )

    content_slide(prs,
        "GitHub is a shared folder with version history — nothing more",
        [
            "Repository (repo): the shared folder",
            "Clone: download a copy to your computer",
            "Commit: save a snapshot of your changes",
            "Push: upload your changes so everyone can see them",
            "Pull: download everyone else's latest changes",
            "",
            "That's 5 words. You don't need more to start.",
        ],
        notes="TRAINER'S NOTES: Keep this minimal. People shut down when git gets complicated. "
              "Use the metaphor: 'Clone = download, push = upload, pull = refresh.' "
              "Don't mention branches, merge conflicts, or anything advanced."
    )

    exercise_slide(prs,
        "Clone the repo + add your name (15 min)",
        [
            "Step 1:  git clone https://github.com/toonvandersteene/stretch-claude-bootcamp.git",
            "Step 2:  cd stretch-claude-bootcamp",
            "",
            "Step 3: Open Claude Code and say:",
            '  "Add my name to CONTRIBUTORS.md — Name: [you], Role: [role], Specialty: [yours]"',
            "",
            "Step 4:  git add .",
            '         git commit -m "Add [your name] to contributors"',
            "         git push",
            "",
            "Check: does everyone see each other's names appearing on GitHub?",
        ],
        notes="TRAINER'S NOTES: Screen-share every step. After each person pushes, refresh GitHub in the browser "
              "and show their name appearing. This is the payoff moment — 'Look, your name is live.' "
              "If someone gets a git error, have them pull first (git pull) then try again. "
              "Don't troubleshoot complex merge issues — just help them get one commit through."
    )

    exercise_slide(prs,
        "Create a reusable prompt template and push it (12 min)",
        [
            "Pick a growth task you do at least once a week.",
            "Write a reusable prompt template using RTCF (from Session 2).",
            "",
            "Ask Claude Code:",
            '  "Create a prompt template for [task] and save it as prompts/strategy/[name].md"',
            "  (or prompts/execution/, prompts/data/, prompts/client-comms/)",
            "",
            "Then push:  git add . && git commit -m 'Add [template] template' && git push",
            "",
            "Goal: one template per person in the repo by end of session.",
        ],
        notes="TRAINER'S NOTES: Walk around. Help people pick the right prompts/ subfolder. "
              "If someone is stuck on what to write, suggest: 'What task did you do last week where Claude helped? "
              "Turn that prompt into a template.' Check the repo periodically to celebrate contributions."
    )

    close_slide(prs,
        "The shared repo is now live.\nEvery template you add makes the whole team better.",
        "Browse the repo. Read 3 templates other people pushed. Think about which you'd use.",
        notes="TRAINER'S NOTES: Show the repo on screen — 'Look at what we built in 45 minutes.' "
              "1-2 people walk through their template. End with: 'Next week, we turn templates into one-click skills.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-4-github.pptx"))
    print("Session 4 done")


# ============================================================
# SESSION 5 — Skills: Using + Building
# ============================================================
def build_session_5():
    prs = new_prs()

    title_slide(prs, 5,
        "Skills: Using + Building",
        "Turn your best prompts into one-command workflows\nthat anyone on the team can run.",
        notes="TRAINER'S NOTES: This is the 'level up' session. People go from writing prompts to packaging them. "
              "Start with: 'Remember the templates you pushed to the repo last week? Today we turn them into commands.' "
              "Have /icp-builder and /experiment-brief pre-loaded and tested before the session."
    )

    scr_slide(prs,
        "You pushed prompt templates to the shared repo — reusable starting points for growth tasks.",
        "Re-typing the same prompt every time is inefficient. You copy, paste, fill in blanks, adjust format. People stop using templates when they're not effortless.",
        "Package your best prompts into skills — one command, consistent output, shareable with the whole team.",
        notes="TRAINER'S NOTES: Quick transition — 30 seconds max. Say: 'Last week you saved templates. "
              "This week you make them into commands. Type /skill-name and it runs. That's the whole idea.'"
    )

    content_slide(prs,
        "A skill is a folder with a SKILL.md file — no code, just markdown instructions",
        [
            "skills/experiment-brief/SKILL.md = the /experiment-brief command",
            "",
            "No code. No config files. Just plain markdown instructions that Claude follows.",
            "",
            "How it works:",
            "  You type /experiment-brief in Claude Code",
            "  Claude reads the SKILL.md file",
            "  Claude follows the instructions and generates the output",
            "",
            "The more specific the instructions, the more consistent the output.",
        ],
        notes="TRAINER'S NOTES: Show the folder structure on screen: skills/ > experiment-brief/ > SKILL.md. "
              "Open the SKILL.md file so they see it's just text. Say: 'This is a text file with instructions. "
              "That's it. No programming. No setup. You already know how to write instructions — that's the skill.'"
    )

    table_slide(prs,
        "Instructions handle creative work, tool scripts handle exact work",
        ["Type", "Good for", "Reliability"],
        [
            ["Instructions (SKILL.md)", "Creative tasks: drafting, analysis, strategy", "~80% consistent"],
            ["Tool scripts", "Exact tasks: formatting, counting, filtering", "100% consistent"],
        ],
        notes="TRAINER'S NOTES: Important distinction but keep it brief. Say: 'Instructions are what you build today. "
              "They handle creative work — drafting, analysis, strategy. About 80% consistent. "
              "Tool scripts are code — 100% reliable but need a developer. If your skill gives inconsistent output, "
              "make the instructions more specific FIRST. 90% of the time, better instructions fix it.'"
    )

    exercise_slide(prs,
        "Use two pre-loaded skills — then look under the hood (10 min)",
        [
            "Skill 1: /icp-builder",
            '  Input: "B2B SaaS platform automating accounts payable for mid-market companies"',
            "  Look at the output. Then open skills/icp-builder/SKILL.md and read the instructions.",
            "",
            "Skill 2: /experiment-brief",
            '  Input: "Adding social proof to landing page will increase demo requests"',
            "  Look at the output. Then open skills/experiment-brief/SKILL.md.",
            "",
            "Compare: how do the instructions map to the output sections?",
        ],
        notes="TRAINER'S NOTES: Let people explore both skills. The key moment is when they open the SKILL.md "
              "and see 'oh, THAT instruction created THAT section.' Walk around and point this out. "
              "After 8 min, ask: 'Who can see how the instructions connect to the output?' Brief group share."
    )

    exercise_slide(prs,
        "Use a teammate's skill (5 min)",
        [
            "Step 1: Pull the latest from the repo:  git pull",
            "Step 2: Browse the skills/ folder — what did your teammates push?",
            "Step 3: Pick one skill and run it with your own input",
            "",
            "After running it:",
            "  Did it produce useful output?",
            "  What would you change about the instructions?",
            "  Tell the skill author one improvement suggestion.",
        ],
        notes="TRAINER'S NOTES: This exercise builds the team feedback loop. If nobody has pushed skills yet, "
              "use the pre-loaded ones. The value is in the conversation: 'What would you change?' "
              "This teaches people to iterate on SKILL.md files, not just write them once."
    )

    exercise_slide(prs,
        "Build your first skill (15 min)",
        [
            "Pick a task you do at least once a week. Build a skill for it.",
            "",
            "Steps:",
            '  1. Tell Claude Code: "Create a skill called [name] in the skills/ folder.',
            '     It should [describe what it produces, what sections, what format]"',
            "  2. Review the SKILL.md Claude generates — is it specific enough?",
            "  3. Test it: type /your-skill-name and give it real input",
            "  4. Iterate: refine instructions based on the output",
            '  5. Push: git add . && git commit -m "Add [name] skill" && git push',
        ],
        notes="TRAINER'S NOTES: Circulate actively. Most common issue: vague instructions that produce vague output. "
              "Coach them: 'What sections do you want in the output? What format? How long?' "
              "At 10 min: 'If you haven't tested yet, test now.' At 13 min: 'Push your skill.' "
              "If someone finishes early, have them test a teammate's skill and suggest improvements."
    )

    close_slide(prs,
        "Skills turn your expertise into reusable commands.\nEvery skill you build makes the whole team faster.",
        "Use your skill for real client work this week. If the output isn't useful enough, refine the SKILL.md.",
        notes="TRAINER'S NOTES: 1-2 people demo their skill live. Quick group feedback. "
              "End with: 'Next week we connect Claude to your tools — Notion, Gmail, Calendar — "
              "and we cover the safety rules for working with AI agents. That's when skills become workflows.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-5-skills.pptx"))
    print("Session 5 done")


# ============================================================
# SESSION 6 — MCPs + Guardrails
# ============================================================
def build_session_6():
    prs = new_prs()

    title_slide(prs, 6,
        "MCPs + Guardrails",
        "Connect Claude to your tools and learn the safety rules\nfor working with AI agents.",
        notes="TRAINER'S NOTES: This session has two halves: MCPs (connecting tools) and guardrails (staying safe). "
              "MCP setup is pre-configured. Test all three MCPs before the session. "
              "The guardrails section should feel practical, not scary — real examples, real defenses."
    )

    scr_slide(prs,
        "You can build and share skills — reusable commands that generate growth deliverables.",
        "Skills only generate text. They can't read your Notion, draft your emails, or check your calendar. And as workflows get more powerful, they get riskier.",
        "MCPs connect Claude to your tools. Guardrails keep you safe. Together, they turn Claude into a real workflow tool.",
        notes="TRAINER'S NOTES: Two key ideas in 30 seconds. 'Skills tell Claude WHAT to do. "
              "MCPs give Claude access to WHERE your data lives. Guardrails define what Claude should NOT do.' "
              "Transition: 'Let me show you what MCPs can do, then we'll cover the safety rules.'"
    )

    table_slide(prs,
        "MCPs let Claude read, write, and act in your tools",
        ["MCP", "What Claude can do"],
        [
            ["Notion", "Read pages, create entries, update databases"],
            ["Gmail", "Read inbox, draft emails, send messages"],
            ["Google Calendar", "Check availability, create events, find open slots"],
        ],
        notes="TRAINER'S NOTES: Don't explain the protocol. Say: 'MCP is a plugin. Claude can now talk to your tools. "
              "You approve every action — Claude always asks permission first.' Keep it simple, then demo."
    )

    table_slide(prs,
        "Three AI risks every consultant needs to know",
        ["Risk", "What happens", "Real example"],
        [
            ["Hallucination", "Claude invents facts, data, or sources", "'The market grew 34%' — made up entirely"],
            ["Infinite loops", "Claude retries the same failure over and over", "Tries to fix a file 15 times, burns tokens, produces nothing"],
            ["Unintended actions", "Claude does something you didn't ask for", "You say 'handle the update' — Claude sends the email instead of drafting it"],
        ],
        notes="TRAINER'S NOTES: Give each example and let it land. These are not theoretical — they happen. "
              "Say: 'The hallucination one is the most dangerous for consultants. A made-up number in a client deck "
              "destroys credibility.' Transition: 'Here's how you prevent each one.'"
    )

    content_slide(prs,
        "The Sorcerer's Apprentice — define what Claude should NOT do",
        [
            "The apprentice told the broom to carry water. Didn't say when to stop.",
            "Same with Claude: it optimizes for the goal. It doesn't know your boundaries.",
            "",
            "Your safety net:",
            "  Define what NOT to do: 'Draft but do NOT send'",
            "  Use Plan mode before risky actions — Shift+Tab, review the plan",
            "  Claude drafts, you decide — always review before approving",
            "  Least privilege — only approve the permissions Claude asks for",
        ],
        notes="TRAINER'S NOTES: The Sorcerer's Apprentice metaphor sticks with people. "
              "Demo: type a request, press Shift+Tab, show the plan Claude proposes. "
              "Say: 'This is your preview. If you don't like the plan, change it before Claude acts.' "
              "Key message: defining constraints is as important as defining the task."
    )

    content_slide(prs,
        "What to share with Claude — and what to keep out",
        [
            "OK to share:",
            "  Public company info, your own frameworks, anonymized data",
            "  Draft copy, general market research, project briefs",
            "",
            "NOT OK to share:",
            "  Client revenue or financials under NDA",
            "  Raw prospect lists with personal data (PII)",
            "  Competitive intel under agreement",
            "  API keys, passwords, tokens — NEVER",
            "",
            "When in doubt: anonymize first.",
        ],
        notes="TRAINER'S NOTES: Don't read every line. Say: 'Left side = safe. Right side = never. "
              "The simple rule: if it's under NDA or contains personal data, anonymize it first.' "
              "Reference the GUIDELINES.md in the repo for the full list. Move on — don't dwell."
    )

    content_slide(prs,
        "Live demo: Notion recommendations to Gmail draft — three tools, one conversation",
        [
            "Step 1: 'Pull the project brief for [client] from Notion'",
            "  Claude reads the Notion page",
            "",
            "Step 2: 'Generate growth recommendations based on this brief'",
            "  Claude generates specific recommendations using the Notion content",
            "",
            "Step 3: 'Draft a follow-up email to the client — do NOT send it'",
            "  Claude creates a Gmail draft. You review before sending.",
            "",
            "Three MCPs, one conversation, explicit guardrail on the send action.",
        ],
        notes="TRAINER'S NOTES: This is the big demo. Run it live, step by step. "
              "Pause after each step so people see what happened. Emphasize the 'do NOT send' constraint — "
              "that's the guardrail in action. After the draft appears: 'See? Claude drafted it. I decide whether to send.' "
              "Principle 1: You Are Responsible."
    )

    exercise_slide(prs,
        "Your first MCP task (10 min)",
        [
            "MCP settings are pre-configured. Pick ONE path:",
            "",
            "Path A — Notion:",
            "  'Pull the project page for [client] from Notion and summarize the status'",
            "",
            "Path B — Gmail:",
            "  'Draft an outreach email to a [role] at [company type] about [topic] — do NOT send'",
            "",
            "Path C — Calendar:",
            "  'Check my calendar for next week and find 3 open 30-minute slots'",
            "",
            "When Claude asks for MCP authorization: approve it.",
        ],
        notes="TRAINER'S NOTES: Walk around. Most common issue: MCP not connecting — check the settings file. "
              "If someone's MCP doesn't work, pair them with a neighbor whose does. "
              "The goal: everyone gets at least one MCP working and sees the result."
    )

    exercise_slide(prs,
        "Combine an MCP with a skill (10 min)",
        [
            "Chain a tool connection with a skill you've already built or used:",
            "",
            "  'Pull [client] data from Notion → run /icp-builder → save results back to Notion'",
            "",
            "  'Run /experiment-brief → draft an email proposing this experiment (do NOT send)'",
            "",
            "  'Check calendar for open slots → draft a meeting invite for [person]'",
            "",
            "This is the power move: Skills + MCPs = automated growth workflows.",
        ],
        notes="TRAINER'S NOTES: This exercise shows the full vision. If someone chains Notion + skill + Gmail, celebrate it. "
              "If people are stuck, help with a simpler version: one MCP + one prompt, no skill needed. "
              "Watch for anyone sending emails without review — reinforce the guardrail."
    )

    close_slide(prs,
        "Claude is now a workflow tool — connected to your data,\nconstrained by your rules.",
        "Use Claude + one MCP for a real task this week. Next week: Capstone Build Session — build your Demo Day deliverable.",
        notes="TRAINER'S NOTES: 1-2 people show their MCP + skill combination. "
              "Preview next week: 'You now have everything — prompts, skills, MCPs, guardrails. "
              "Next week you build one workflow that saves you 30 minutes a week. Then we demo it in Session 8.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-6-mcps-guardrails.pptx"))
    print("Session 6 done")


# ============================================================
# SESSION 7 — Capstone Build Session
# ============================================================
def build_session_7():
    prs = new_prs()

    title_slide(prs, 7,
        "Capstone Build Session",
        "Build something real for Demo Day.\nOne skill or workflow that saves you 30 minutes every week.",
        notes="TRAINER'S NOTES: This is a working session. Minimal slides, maximum build time. "
              "Your job: circulate, unblock, coach. Everyone should leave with something pushed to the repo "
              "and a 3-minute demo rehearsed. Arrive early, have the repo open, know who might need extra help."
    )

    scr_slide(prs,
        "You've learned how Claude reasons, how to write prompts, how to use Claude Code, GitHub, skills, and MCPs.",
        "Tools are only useful if you use them for real work. Knowing how to build a skill is different from having built one that actually saves you time.",
        "Build one skill or workflow that saves you 30 minutes every week. Demo it next week.",
        notes="TRAINER'S NOTES: Keep this to 30 seconds. Say: 'You have all the tools. Today you use them. "
              "By the end of this session, you have something real — pushed, tested, demo-ready.' "
              "Transition straight to the demo format so people know what they're building toward."
    )

    table_slide(prs,
        "Demo Day format — this is what you're building toward",
        ["Time", "What you show"],
        [
            ["0:00 - 0:30", "State the problem: 'Every week I have to...'"],
            ["0:30 - 1:30", "Run the skill or workflow live"],
            ["1:30 - 3:00", "Show the output. Explain what you'd do with it."],
            ["3:00 - 4:00", "One piece of feedback + one question from the group"],
        ],
        notes="TRAINER'S NOTES: Show this format and leave it visible throughout the session. "
              "Say: 'This is what next week looks like. Four minutes, four blocks. "
              "Your job today is to have something ready to run in that 0:30 - 1:30 window.'"
    )

    content_slide(prs,
        "Build something boring that saves you 30 minutes a week",
        [
            "Don't build something impressive but useless.",
            "Build something boring that you'll actually use on Monday.",
            "",
            "Good examples:",
            "  A skill that generates client status updates from your notes",
            "  A workflow that pulls Notion data and drafts a follow-up email",
            "  A skill that creates experiment briefs in your team's format",
            "",
            "The test: would you run this next week for a real client?",
            "If yes, build it. If no, pick a different task.",
        ],
        notes="TRAINER'S NOTES: This is the most important coaching point. People want to build impressive demos. "
              "Push them toward useful ones. Say: 'The winning demo next week won't be the fanciest — "
              "it'll be the one someone actually uses on Monday.' Give 1-2 concrete examples from the team's work."
    )

    table_slide(prs,
        "Build steps — follow this sequence",
        ["Step", "Time", "What to do"],
        [
            ["1. Pick your task", "3 min", "Choose a recurring task you do weekly — be specific"],
            ["2. Write SKILL.md", "12 min", "Use Claude Code to create the skill. Specify sections, format, output length."],
            ["3. Test + iterate", "8 min", "Run the skill with real input. Refine instructions based on output."],
            ["4. Push to repo", "3 min", "git add . && git commit -m 'Add [name] skill' && git push"],
            ["5. Workflow doc (optional)", "5 min", "If your skill uses MCPs, document the full workflow"],
            ["6. Prepare demo", "4 min", "Practice your 3-min pitch: problem, run it, show output, explain value"],
        ],
        notes="TRAINER'S NOTES: Walk through the table quickly. Say: 'Six steps, 35 minutes. "
              "The most important step is 3 — testing. If you skip testing, your demo will fail next week.' "
              "Point out step 5 is optional — only for people who are combining skills with MCPs."
    )

    exercise_slide(prs,
        "Build time (35 min)",
        [
            "Follow the build steps. Use Claude Code to help you.",
            "",
            "Checklist:",
            "  [ ] Task chosen — specific, recurring, real",
            "  [ ] SKILL.md written — clear instructions, defined output sections",
            "  [ ] Tested — ran with real input, output is useful",
            "  [ ] Pushed — in the shared repo, visible to the team",
            "  [ ] Demo prepared — can explain problem + show output in 3 minutes",
            "",
            "Stuck? Ask your buddy first, then the facilitator.",
        ],
        notes="TRAINER'S NOTES: Set a visible timer. Announce check-ins: "
              "At 10 min: 'Everyone should have a task picked and be writing their SKILL.md.' "
              "At 20 min: 'You should be testing now. Run your skill, see what comes out.' "
              "At 30 min: 'Push your work. Start practicing your demo pitch.' "
              "Circulate constantly. Most common issue: vague SKILL.md instructions. Coach specificity."
    )

    exercise_slide(prs,
        "Buddy demo practice (8 min)",
        [
            "Pair up with your buddy.",
            "",
            "Round 1 (3 min): You demo to your buddy. Full run: problem, skill, output, value.",
            "Round 2 (3 min): Your buddy demos to you.",
            "Round 3 (2 min): Each person gives one specific improvement suggestion.",
            "",
            "Focus on: Is the problem clear? Does the output look useful?",
            "Would you actually use this for client work?",
        ],
        notes="TRAINER'S NOTES: Time this strictly. The buddy practice catches issues before Demo Day. "
              "Common feedback: 'Your problem statement isn't clear enough' or 'The output needs one more section.' "
              "If someone doesn't have a buddy, pair them with you or create a group of three."
    )

    close_slide(prs,
        "Push before you leave. Demo Day is next week.\nPractice your 3-minute demo once more tonight.",
        "Refine your SKILL.md based on buddy feedback. Run it one more time with fresh input. Come ready.",
        notes="TRAINER'S NOTES: Final check: 'Hands up if your skill is pushed to the repo.' "
              "Anyone who hasn't pushed — help them do it now, before they leave. "
              "End with energy: 'Next week you show what you built. You have everything you need. "
              "Practice once more and come ready to run it live.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-7-build.pptx"))
    print("Session 7 done")


# ============================================================
# SESSION 8 — Demo Day
# ============================================================
def build_session_8():
    prs = new_prs()

    title_slide(prs, 8,
        "Demo Day",
        "Show what you built. Vote on the best.\nCelebrate what the team created in 8 weeks.",
        notes="TRAINER'S NOTES: No theory today. Energy should be high from the start. "
              "Have the repo open on screen. Set up a visible timer (4 min max per person). "
              "Prepare voting — hand-raise or anonymous poll. Celebrate loudly at the end."
    )

    scr_slide(prs,
        "Eight weeks of learning and building — from 'what is AI?' to reusable growth workflows.",
        "The bootcamp ends today. The question is whether the team keeps building or lets the skills gather dust.",
        "Demo your work, celebrate what you built, and set up the team to keep going.",
        notes="TRAINER'S NOTES: Keep this to 20 seconds. The room wants to demo, not listen. "
              "Transition immediately: 'Let's see what you built.'"
    )

    table_slide(prs,
        "Demo format: 4 minutes per person — keep it tight",
        ["Time", "What you show"],
        [
            ["0:00 - 0:30", "State the problem: 'Every week I have to...'"],
            ["0:30 - 1:30", "Run the skill or workflow live"],
            ["1:30 - 3:00", "Show the output. Explain what you'd do with it."],
            ["3:00 - 4:00", "One piece of feedback + one question from the group"],
        ],
        notes="TRAINER'S NOTES: Time strictly. Use a visible timer on screen. "
              "If someone goes over, give a 30-second warning at 3:30. "
              "After each demo, ask the group: 'One thing you'd use or steal from this?' "
              "Keep energy up between demos. Applaud each one."
    )

    content_slide(prs,
        "Voting: Most Useful for Client Work + Most Creative Workflow",
        [
            "After all demos, two votes:",
            "",
            "Most Useful for Client Work",
            "  Which skill or workflow would you actually use tomorrow?",
            "  This is about practical value — boring is good.",
            "",
            "Most Creative Workflow",
            "  Which one surprised you? Which connected tools in a way you didn't expect?",
            "",
            "Vote by hand-raise or anonymous poll. Winners get bragging rights.",
        ],
        notes="TRAINER'S NOTES: Set up the voting before demos start so people know what to watch for. "
              "Hand-raise is faster and more fun. Anonymous poll (Slack/Teams) if the group is shy. "
              "Announce winners with energy. If you have small prizes (stickers, tokens), this is the moment."
    )

    table_slide(prs,
        "What we built in 8 weeks",
        ["Session", "What you learned"],
        [
            ["1", "How Claude Thinks"],
            ["2", "Prompt Engineering + Custom Instructions"],
            ["3", "Claude Code + CLAUDE.md"],
            ["4", "GitHub + Shared Repo"],
            ["5", "Skills: Using + Building"],
            ["6", "MCPs + Guardrails"],
            ["7", "Capstone Build Session"],
            ["8", "Demo Day"],
        ],
        notes="TRAINER'S NOTES: Walk through this quickly. Say: 'Look at the distance. Session 1 you were asking "
              "Claude to write emails. Now you're building reusable workflows that connect to your tools.' "
              "Run the confidence pulse: 'Rate 1-5: how confident are you using AI for growth work?' "
              "Compare to Session 1 baseline — show the numbers side by side. That's the payoff."
    )

    content_slide(prs,
        "What's next — the bootcamp ends, the building doesn't",
        [
            "Keep using skills in daily work — they're in the repo, ready to go",
            "Add new skills whenever you build something reusable",
            "Share discoveries in the team channel — what worked, what didn't",
            "",
            "Assign a repo maintainer:",
            "  One person who reviews, organizes, and merges monthly",
            "  Volunteer or nominate — decide now",
            "",
            "Final question: what's the one thing you'll use from this bootcamp next week?",
        ],
        notes="TRAINER'S NOTES: Walk through the repo on screen one last time. "
              "'Look at what the team built in 8 weeks.' Assign the repo maintainer — ask for a volunteer, "
              "or nominate someone. Go around the room: each person says one sentence about what they'll use. "
              "This closes the loop and creates commitment."
    )

    close_slide(prs,
        "You built real tools for real work.\nKeep building. Keep sharing. Keep pushing each other.",
        "",
        notes="TRAINER'S NOTES: Thank everyone by name if the group is small enough. "
              "Mention the repo URL one more time. Share follow-up resources if applicable (Anthropic Academy, team channel). "
              "End on energy: 'Eight sessions. Real skills. A shared library you built together. Well done.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-8-demo-day.pptx"))
    print("Session 8 done")


# ============================================================
# RUN ALL
# ============================================================
if __name__ == "__main__":
    build_session_1()
    build_session_2()
    build_session_3()
    build_session_4()
    build_session_5()
    build_session_6()
    build_session_7()
    build_session_8()
    print(f"\nAll 8 slide decks saved to: {OUTPUT_DIR}/")
