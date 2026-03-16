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
# SESSION 1 — What is Claude + Why It Matters for Growth
# ============================================================
def build_session_1():
    prs = new_prs()

    title_slide(prs, 1,
        "What is Claude + Why It Matters for Growth",
        "By the end of today, everyone has used Claude for a real growth task\nand sees where it fits in their work.",
        notes="TRAINER'S NOTES: Welcome everyone warmly. Set the tone: this is hands-on, not a lecture. "
              "Acknowledge range of experience levels. Key message: AI is a tool, not magic. "
              "We're here to learn how to use it specifically for growth work. "
              "Ask: 'Who has used ChatGPT or Claude before?' — calibrate to the room."
    )

    scr_slide(prs,
        "AI tools are available to everyone, but most growth teams use them for basic tasks — or not at all.",
        "The teams that figure out how to use AI for growth-specific work (ICP building, funnel analysis, campaign optimization) will move faster than those that don't.",
        "Today: we get hands-on with Claude for growth tasks and establish 9 principles that will guide everything we build.",
        notes="TRAINER'S NOTES: Don't dwell on this slide. It sets context in 30 seconds. "
              "The complication should feel real — most people use AI for generic tasks. "
              "Transition: 'Let me show you what Claude can actually do for growth work.'"
    )

    content_slide(prs,
        "Claude excels at the work you already do — just faster",
        [
            "Research synthesis and competitive analysis",
            "Drafting copy, proposals, briefs, and frameworks",
            "Structuring messy information into tables and deliverables",
            "Analyzing data you paste in (CSV, campaign results, funnel numbers)",
            "Brainstorming variants and alternatives",
        ],
        notes="TRAINER'S NOTES: Go through quickly. For each bullet, give a one-line example: "
              "'Research synthesis — paste 5 articles, get a summary in 30 seconds.' "
              "Don't oversell. Be matter-of-fact. Then show the limits slide."
    )

    table_slide(prs,
        "Know the boundaries — Claude is powerful but not omniscient",
        ["What Claude does well", "What Claude does NOT do"],
        [
            ["Research synthesis", "Real-time / live data"],
            ["Drafting (copy, briefs, emails)", "Guaranteed accuracy"],
            ["Analysis (campaigns, funnels)", "Access your internal tools (yet)"],
            ["Structuring messy information", "Remember past conversations"],
            ["Brainstorming and ideation", "Make decisions for you"],
        ],
        notes="TRAINER'S NOTES: Emphasize 'not guaranteed accuracy' — this is Principle 1 (You Are Responsible). "
              "If Claude says a market grew 34%, verify it. Claude is a drafter, not a source of truth. "
              "The 'yet' on internal tools is a teaser for Sessions 5-6 (Skills + MCPs)."
    )

    # 9 AI-First Principles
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

    # Live demo
    content_slide(prs,
        "Live demo: from messy brief to structured ICP in 30 seconds",
        [
            "Watch: I paste a real client brief into Claude",
            "Ask: 'Generate a structured ICP with demographics, pain points, and buying triggers'",
            "Result: specific, structured, usable output — in seconds",
            "",
            "Notice: the quality depends on what I put in (Principle 5: Don't Be Stingy on Input)",
        ],
        notes="TRAINER'S NOTES: This is the 'wow' moment. Use a real (anonymized) brief. "
              "Paste it, ask for the ICP, let the room see the output appear. "
              "Don't rush — let people read the output. Then say: 'Your turn.'"
    )

    exercise_slide(prs,
        "Guided exercise: use Claude for a real growth task (15 min)",
        [
            "Open claude.ai. Pick ONE task — use a real client or project if possible:",
            "",
            "1. ICP generator — paste a client brief, ask for demographics + pain points + triggers",
            "2. Competitive landscape — describe a market, ask for positioning and gaps",
            "3. Campaign analysis — paste results, ask for what's working and recommendations",
            "",
            "Then iterate once: 'Make the pain points more specific' or 'Add channel recommendations'",
            "",
            "The second output will be better than the first. That's the core skill: iteration.",
        ],
        notes="TRAINER'S NOTES: Walk around. Help people who are stuck with what to paste. "
              "Common blocker: people don't have a brief handy. Have 2-3 anonymized briefs ready to share. "
              "After 10 minutes, prompt: 'Now iterate — ask Claude to improve one thing.' "
              "This is Principle 5 in action."
    )

    exercise_slide(prs,
        "Prompt battle: who writes the best value proposition? (12 min)",
        [
            "Scenario: B2B SaaS company selling to mid-market CFOs.",
            "Product: a new forecasting tool. You need a value proposition.",
            "",
            "Rules:",
            "  1. Write your own prompt (3 minutes)",
            "  2. Generate the value proposition with Claude",
            "  3. Share your best output",
            "  4. Group votes: whose value prop is most compelling?",
            "",
            "After voting: which of the 9 principles did the winning prompt follow?",
            "(Hint: look at Principles 4 and 5)",
        ],
        notes="TRAINER'S NOTES: This is competitive and fun — lean into it. "
              "Time the 3 minutes strictly. After outputs are shared, do a quick hand-raise vote. "
              "In the debrief, connect to principles: the winner probably gave more context (P4) "
              "and more detail (P5). This makes the principles concrete, not theoretical."
    )

    close_slide(prs,
        "Claude is useful for growth work right now.\nThe key is what you put in.",
        "Use Claude once this week for a real growth task. Screenshot the result — we share next week.",
        notes="TRAINER'S NOTES: Quick close. Remind them of the 9 principles card. "
              "Run the confidence pulse: 'Rate 1-5: how confident are you using AI for growth work?' "
              "Record responses — this is the baseline we compare against in Session 8. "
              "End on energy: 'Next week we learn to make every prompt consistently great.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-1-claude-basics.pptx"))
    print("Session 1 done")


# ============================================================
# SESSION 2 — Prompt + Context Engineering
# ============================================================
def build_session_2():
    prs = new_prs()

    title_slide(prs, 2,
        "Prompt + Context Engineering",
        "Learn to write prompts that get consistently good output,\nand understand why context changes everything.",
        notes="TRAINER'S NOTES: Start with homework check: 'Who used Claude this week? What did you try?' "
              "Get 2-3 quick shares. Then transition: 'Today we learn WHY some prompts work and others don't.'"
    )

    scr_slide(prs,
        "Last week everyone used Claude for a growth task and saw it can be useful.",
        "But the output quality was inconsistent — some prompts got great results, others got generic fluff. The difference wasn't Claude. It was the prompt.",
        "Today: the RTCF framework for writing prompts that consistently deliver, plus context engineering to make output specific.",
        notes="TRAINER'S NOTES: The complication resonates because they experienced it last week. "
              "Some people got great output, some got generic stuff. That's the hook."
    )

    # Bad vs good prompt
    content_slide(prs,
        "A bad prompt gets bad output — the problem is never Claude",
        [
            'Bad prompt: "Write me some LinkedIn ad copy"',
            "Result: generic, unusable, sounds like every other ad",
            "",
            "The prompt gave Claude nothing to work with.",
            "No audience. No value prop. No format. No tone.",
            "",
            "Principle 5: Don't Be Stingy on Input.",
        ],
        notes="TRAINER'S NOTES: Actually run this prompt live. Show the mediocre output. "
              "Let the room see it. Then say: 'Now watch what happens when we give Claude what it needs.'"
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
        "Context engineering: the LLM is a CPU, context is RAM, you are the OS",
        [
            "Claude doesn't know your client, your market, or your goals — unless you tell it.",
            "",
            "The more relevant context you load, the more specific the output.",
            "Paste the brief. Describe the ICP. Include the data.",
            "",
            "Demo: same prompt WITH a client brief vs. WITHOUT.",
            "Watch the difference in specificity.",
        ],
        notes="TRAINER'S NOTES: The CPU/RAM/OS metaphor sticks with people. Say it once, don't belabor it. "
              "The live demo is critical: run the exact same prompt twice — once with a pasted document, once without. "
              "The with-context version will be dramatically more specific. Let the room react."
    )

    exercise_slide(prs,
        "Before/after: rewrite a bad prompt with RTCF (15 min)",
        [
            "Step 1: Write a deliberately bad prompt for a growth task you do weekly. Run it.",
            "Step 2: See the generic output.",
            "Step 3: Rewrite with RTCF. Run the improved version.",
            "Step 4: Compare. How much better is the output?",
            "",
            "Examples to try:",
            '  Bad: "Write an experiment brief"',
            '  Good: "You are a growth engineer. Write an experiment brief for: hypothesis [X],',
            '         targeting [ICP], measuring [metric]. Format: hypothesis, test design,',
            '         success criteria, duration, risks."',
        ],
        notes="TRAINER'S NOTES: Walk around. Most people struggle with R (Role) — they forget to set it. "
              "Coach them: 'What role would you give to a freelancer doing this task? Say that.' "
              "After 10 min: 'Now compare your two outputs side by side. What changed?'"
    )

    exercise_slide(prs,
        "Context loading test: same prompt, with vs. without a document (12 min)",
        [
            "Upload a real client brief or project document to Claude.",
            "Ask Claude to generate GTM recommendations WITH the document.",
            "",
            "Then try the SAME prompt WITHOUT the document.",
            "",
            "Compare: how much more specific is the output with context?",
            "This is Principle 4 (Speak the Right Language) and 5 (Don't Be Stingy) in action.",
        ],
        notes="TRAINER'S NOTES: If people don't have a document handy, provide 2-3 anonymized briefs. "
              "The difference should be obvious. In the debrief, ask: 'Would you send the no-context version "
              "to a client?' The answer is always no."
    )

    close_slide(prs,
        "RTCF + context = consistently better output.\nThe prompt IS the skill.",
        "Write 3 RTCF prompts for tasks you do weekly. Save them — we'll use them later.",
        notes="TRAINER'S NOTES: Emphasize: the prompts they save this week become the raw material for "
              "skills in Session 5. 'The better your prompts now, the better your skills later.' "
              "Quick show: 1-2 people share their before/after comparison."
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-2-prompt-engineering.pptx"))
    print("Session 2 done")


# ============================================================
# SESSION 3 — Claude Code + Terminal
# ============================================================
def build_session_3():
    prs = new_prs()

    title_slide(prs, 3,
        "Claude Code + Terminal",
        "Install Claude Code and use it for growth tasks.\nClaude Code = Claude in your terminal, working with your files.",
        notes="TRAINER'S NOTES: This is the highest-risk session — installs can fail. "
              "Have a backup plan: VS Code with Claude extension. Buddy system starts now. "
              "Arrive 10 min early to test your own setup. Have the install commands ready on screen."
    )

    scr_slide(prs,
        "Everyone can write good prompts with RTCF and understands context engineering.",
        "But Claude Console is limited to chat — it can't read your files, save outputs, or connect to your tools. For real growth workflows, you need Claude working with your actual project files.",
        "Today: install Claude Code, learn the essential terminal commands, and use Plan mode + context management from day one.",
        notes="TRAINER'S NOTES: Keep this brief. The room wants to install, not listen. "
              "Transition quickly: 'Let me show you what Claude Code can do, then we install.'"
    )

    table_slide(prs,
        "Console is for quick tasks. Claude Code is for real work.",
        ["Console (claude.ai)", "Claude Code (terminal)"],
        [
            ["Quick one-off questions", "Working with local files and folders"],
            ["Simple drafts", "Multi-file / multi-step tasks"],
            ["No setup needed", "Connecting to tools (Notion, Gmail)"],
            ["Brainstorming", "Building reusable skills"],
        ],
        notes="TRAINER'S NOTES: Simple rule: 'If you need Claude to work with YOUR stuff — files, folders, tools — "
              "use Claude Code. If you just need a quick answer, use Console.' Don't overthink this."
    )

    table_slide(prs,
        "You only need three terminal commands — Claude Code handles the rest",
        ["Command", "What it does", "Example"],
        [
            ["pwd", "Shows which folder you're in", "/Users/yourname/Projects"],
            ["ls", "Lists files in the current folder", "README.md, skills/, prompts/"],
            ["cd [path]", "Moves to a different folder", "cd ~/Projects/stretch-claude-bootcamp"],
        ],
        notes="TRAINER'S NOTES: Don't teach more terminal than this. People will feel overwhelmed. "
              "Say: 'These three commands are all you need. Claude Code does everything else.' "
              "Demo each one live before the install."
    )

    content_slide(prs,
        "Plan mode prevents wasted time and tokens (Principle 7)",
        [
            "Before complex tasks, press Shift+Tab (or type /plan).",
            "Claude shows you what it will do BEFORE doing it.",
            "You review, adjust, then approve.",
            "",
            "Why this matters:",
            "  Planning is cheaper than rebuilding.",
            "  You catch mistakes before they happen.",
            "  Principle 7: Start with a Plan.",
        ],
        notes="TRAINER'S NOTES: Demo this live after install. Type a complex request, press Shift+Tab, "
              "show the plan Claude proposes. Then approve and let it run. "
              "Say: 'Every time you ask Claude to build something with more than 2 steps, plan first.'"
    )

    table_slide(prs,
        "Keep your sessions clean with two commands (Principle 8)",
        ["Command", "When to use", "What it does"],
        [
            ["/clear", "Switching to a different task", "Wipes the conversation — fresh start"],
            ["/compact", "Long conversation, same task", "Compresses context, keeps working"],
            ["/plan or Shift+Tab", "Before complex tasks", "Shows plan before executing"],
        ],
        notes="TRAINER'S NOTES: The /clear and /compact commands prevent the most common frustration: "
              "'Claude is forgetting what I said' or giving weird outputs. "
              "Long conversations get noisy. Say: 'When in doubt, /clear and start fresh.' "
              "Also mention token cost: clearing between tasks saves money."
    )

    content_slide(prs,
        "Tokens cost money — be mindful like a shared budget",
        [
            "Claude Code uses tokens (units of processing). More complex = more tokens = more cost.",
            "",
            "Rules of thumb:",
            "  Use /plan before big builds — planning is cheaper than rebuilding",
            "  Use /clear when switching tasks — don't carry irrelevant context",
            "  Simple tasks (draft a brief, analyze a table) cost very little",
            "  Complex multi-step tasks cost more",
            "  Your company covers the cost, but treat it like a shared resource",
        ],
        notes="TRAINER'S NOTES: Don't scare people about costs — just set the expectation. "
              "Say: 'Think of it like electricity. You don't panic about the bill, but you turn off the lights.' "
              "/plan and /clear are the two biggest cost-savers."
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
            "Then try Plan mode: press Shift+Tab before your next request.",
        ],
        notes="TRAINER'S NOTES: Screen-share every step. Wait for the room. "
              "Common issues: Node.js not installed (download from nodejs.org), "
              "permission errors (try: sudo npm install -g @anthropic-ai/claude-code), "
              "auth issues (follow prompts carefully). "
              "If someone is completely stuck after 5 min, pair them with a buddy and move on. "
              "VS Code with Claude extension is the fallback."
    )

    exercise_slide(prs,
        "Explore: try 3 growth tasks in Claude Code (12 min)",
        [
            "Before each task, type /clear to reset. Notice the clean start.",
            "",
            "1. 'Draft landing page copy for a lead magnet about [topic]. Save it to a file.'",
            "2. 'Here's a pirate funnel: [paste numbers]. Identify the weakest stage.'",
            "3. 'Generate a channel mix for a [budget] budget targeting [ICP].'",
            "",
            "What to notice: Claude Code saves files, works with multiple files,",
            "and builds on context — all things Console can't do.",
        ],
        notes="TRAINER'S NOTES: Walk around. Help people who are typing commands wrong. "
              "Key coaching moment: if someone's output is vague, remind them of RTCF from last week. "
              "After 10 min: 'Use /clear between tasks. Did it feel different?'"
    )

    close_slide(prs,
        "Claude Code = Claude that works with your files and tools.\nEverything from here builds on this.",
        "Open Claude Code once this week. Do one growth task. Screenshot.",
        notes="TRAINER'S NOTES: Quick verification: 'Hands up if Claude Code is working.' "
              "Anyone stuck → schedule a 15-min troubleshooting slot before Session 4. "
              "Key message: 'From now on, we use Claude Code every session.' "
              "Remind them: Plan mode + /clear are their two new best friends."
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
        "Turn your best prompts into reusable one-click commands\nthat anyone on the team can run.",
        notes="TRAINER'S NOTES: This session is a 'level up' moment. People go from writing prompts to packaging them. "
              "Start with: 'Remember the templates you pushed last week? Today we turn them into commands.' "
              "Have the two pre-loaded skills tested and ready to demo."
    )

    scr_slide(prs,
        "The team has a shared repo with prompt templates — reusable but still require copy-pasting.",
        "Copying a template, pasting it, filling in the blanks every time creates friction. People stop using templates when they're not effortless.",
        "Today: package your best prompts as Skills — one command, consistent output, shareable with the whole team.",
        notes="TRAINER'S NOTES: Quick transition. Say: 'Last week you wrote templates. "
              "Today you make them into commands. Type /skill-name and it runs. That simple.'"
    )

    content_slide(prs,
        "A skill is just a markdown file that Claude follows when you type a command",
        [
            "skills/experiment-brief/SKILL.md = the /experiment-brief command",
            "",
            "No code. No config. Just clear instructions in markdown.",
            "",
            "Why this matters:",
            "  Consistent output every time you run it",
            "  Anyone on the team can use your skill",
            "  The more skills in the repo, the more powerful the team gets",
        ],
        notes="TRAINER'S NOTES: Show the folder structure on screen. Open a SKILL.md file. "
              "Say: 'This is literally a text file with instructions. Nothing technical.'"
    )

    table_slide(prs,
        "Instructions handle creative work, tool scripts handle exact work",
        ["Type", "Good for", "Reliability", "This bootcamp?"],
        [
            ["Instructions (SKILL.md)", "Creative tasks: drafting, analysis, strategy", "~80% consistent", "Yes — this is what you build"],
            ["Tool scripts", "Exact tasks: formatting, counting, filtering", "100% consistent", "Later — next-level skill"],
        ],
        notes="TRAINER'S NOTES: Important distinction but keep it brief. "
              "Key message: 'If your skill gives inconsistent output, make the instructions more specific FIRST. "
              "Don't assume you need a script. 90% of the time, better instructions fix it.' "
              "This is a Nice-to-Know, not a blocker."
    )

    content_slide(prs,
        "Live demo: from one-line hypothesis to full experiment brief",
        [
            "Watch: I type /experiment-brief",
            'Input: "Adding a pricing calculator to the landing page will increase demo requests by 15%"',
            "",
            "Claude generates: hypothesis, metrics, test design, success criteria, duration, risks",
            "",
            "Now: open the SKILL.md file — see how instructions map to output sections",
            "Everything Claude just did came from that one file.",
        ],
        notes="TRAINER'S NOTES: Run the demo live. Let the output generate while people watch. "
              "Then open the SKILL.md and point: 'See this instruction? That's why the output has that section.' "
              "This is the bridge from 'magic' to 'I can build this.'"
    )

    exercise_slide(prs,
        "Run two pre-loaded skills — then look under the hood (15 min)",
        [
            "Skill 1: /icp-builder",
            '  Input: "B2B SaaS platform automating accounts payable for mid-market companies"',
            "  Look at output. Then: 'Show me skills/icp-builder/SKILL.md'",
            "",
            "Skill 2: /experiment-brief",
            '  Input: "Adding social proof to landing page will increase demo requests"',
            "  Look at output. Then: 'Show me skills/experiment-brief/SKILL.md'",
            "",
            "Debrief: How specific were the instructions vs. the output?",
            "Is it instructions (creative judgment) or could parts be tool scripts?",
        ],
        notes="TRAINER'S NOTES: Let people explore. After running each skill, make sure they "
              "open the SKILL.md and connect instructions to output. "
              "The debrief question about instructions vs. tools reinforces the distinction from earlier."
    )

    exercise_slide(prs,
        "Build your first skill (12 min)",
        [
            "Pick a recurring growth deliverable from your role:",
            "  Strategists: GTM planner, competitive analysis, funnel auditor, value prop generator",
            "  Engineers: ad copy generator, cold outreach sequence, landing page scaffold, CRO checklist",
            "",
            "Steps:",
            '  1. Ask Claude Code: "Create a skill called [name] in skills/ folder. It should [describe it]"',
            "  2. Review the SKILL.md Claude generates",
            "  3. Test: type /your-skill-name",
            "  4. Iterate if needed",
            '  5. Push: git add . && git commit -m "Add [name] skill" && git push',
        ],
        notes="TRAINER'S NOTES: Circulate. Most common issue: people write vague instructions. "
              "Coach them: 'What output sections do you want? What format? How many items in each section?' "
              "If someone finishes early, have them test someone else's skill and give feedback."
    )

    close_slide(prs,
        "Skills turn your expertise into reusable commands.\nEvery skill you build makes the whole team faster.",
        "Use your skill once for real client work this week. Refine based on whether the output was actually useful.",
        notes="TRAINER'S NOTES: 1-2 people demo their skill live. Quick feedback from the group. "
              "End with: 'Next week, we connect Claude to your other tools — Notion, Gmail, Calendar. "
              "That's when it becomes a real workflow tool.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-5-skills.pptx"))
    print("Session 5 done")


# ============================================================
# SESSION 6 — MCPs: Connecting Claude to Your Tools
# ============================================================
def build_session_6():
    prs = new_prs()

    title_slide(prs, 6,
        "MCPs: Connecting Claude to Your Tools",
        "Connect Claude Code to Notion, Gmail, and Calendar.\nClaude goes from text tool to workflow tool.",
        notes="TRAINER'S NOTES: MCP setup is pre-configured. This session should feel like magic: "
              "'Claude can now read your Notion, draft your emails, check your calendar.' "
              "Have the settings files ready. Test all three MCPs before the session."
    )

    scr_slide(prs,
        "Everyone can build skills — reusable commands that generate growth deliverables from Claude Code.",
        "But the skills work in isolation. To do real work, you need Claude to pull from Notion, draft in Gmail, and check Calendar — not just generate text in a vacuum.",
        "Today: connect Claude to your tools. Skills + MCPs = automated growth workflows.",
        notes="TRAINER'S NOTES: The key insight: 'Skills tell Claude WHAT to do. MCPs give Claude access to WHERE your data lives.' "
              "Demo the full chain: Notion → Claude generates → Gmail draft. Let them see the end-to-end."
    )

    content_slide(prs,
        "MCPs are plugins that let Claude talk to your external tools",
        [
            "MCP = Model Context Protocol — think of it as a translator between Claude and your apps.",
            "",
            "Available today:",
            "  Notion: read pages, create entries, update databases",
            "  Gmail: read, draft, and send emails",
            "  Google Calendar: check availability, create events",
            "",
            "Claude asks for permission before accessing any tool. You approve each action.",
        ],
        notes="TRAINER'S NOTES: Don't explain the protocol. Say: 'It's a plugin. Claude can now read and write "
              "to your tools. You approve every action.' Then demo."
    )

    content_slide(prs,
        "Live demo: from Notion page to client email in 60 seconds",
        [
            "Step 1: 'Pull the project brief for [client] from Notion'",
            "  Claude reads the Notion page",
            "",
            "Step 2: 'Generate growth recommendations based on this brief'",
            "  Claude generates specific recommendations using the Notion content",
            "",
            "Step 3: 'Draft a follow-up email to the client with these recommendations'",
            "  Claude creates a Gmail draft",
            "",
            "All without leaving Claude Code.",
        ],
        notes="TRAINER'S NOTES: This is the big demo. Run it live, step by step. "
              "The room should see: Notion content pulled in → recommendations generated → email drafted. "
              "Pause after each step so people can see what happened. "
              "Principle 1 applies: review the email before sending."
    )

    exercise_slide(prs,
        "Set up one MCP and run your first connected task (15 min)",
        [
            "MCP settings are pre-configured. Pick ONE to start:",
            "",
            "Notion: 'Pull the project page for [client] from Notion",
            "         and summarize the current status with next steps'",
            "",
            "Gmail: 'Draft a personalized outreach email to a [role] at a [company type]",
            "        about [topic]'",
            "",
            "Calendar: 'Check my calendar for next week and find 3 open 30-min slots'",
            "",
            "When Claude asks for MCP authorization: approve it.",
        ],
        notes="TRAINER'S NOTES: Walk around. Most common issue: MCP not connecting. "
              "Check the settings file. If it doesn't work, pair them with someone whose does. "
              "The goal is everyone gets at least one MCP working."
    )

    exercise_slide(prs,
        "Combine your MCP with a skill (12 min)",
        [
            "Now chain them together:",
            "",
            "  'Pull [client] data from Notion → run /icp-builder → save back to Notion'",
            "",
            "  'Run /experiment-brief → draft an email proposing this experiment'",
            "",
            "  'Run /cold-outreach-sequence → create Gmail drafts for each email'",
            "",
            "This is the power move: Skills + MCPs = automated growth workflows.",
        ],
        notes="TRAINER'S NOTES: This exercise shows the full vision. If someone manages to chain "
              "a Notion pull + skill + Gmail draft, celebrate it. "
              "If people are stuck, help them with the simpler version: just one MCP + one prompt."
    )

    close_slide(prs,
        "Skills + MCPs = automated growth workflows.\nClaude is now a workflow tool, not just a text tool.",
        "Use Claude + MCP once this week for real work. Note what worked and what didn't.",
        notes="TRAINER'S NOTES: 1-2 people show their MCP + skill combination. "
              "End with: 'Next week is the build session. You'll create your Demo Day deliverable. "
              "Think about what recurring task you want to automate — you now have the tools to do it.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-6-mcps.pptx"))
    print("Session 6 done")


# ============================================================
# SESSION 7 — Guardrails + Build Session
# ============================================================
def build_session_7():
    prs = new_prs()

    title_slide(prs, 7,
        "AI Safety, Guardrails + Build Session",
        "Practical safety rules for growth work with AI agents,\nthen build your Demo Day deliverable.",
        notes="TRAINER'S NOTES: Two blocks: 10 min safety (don't lecture — make it practical), "
              "then 27 min of build time. Your job during build time: circulate, help, unblock. "
              "Everyone should leave with something demo-ready."
    )

    scr_slide(prs,
        "Everyone can build skills, connect MCPs, and push to the shared repo.",
        "As AI workflows get more powerful, they also get riskier. Claude can hallucinate facts, loop on failed tasks, or take actions you didn't intend. Growth consultants need to know where the guardrails are.",
        "Today: 10 min on practical AI safety, then full build time for Demo Day.",
        notes="TRAINER'S NOTES: Don't make safety scary. Make it practical. "
              "Say: 'You've been using Claude safely for 6 weeks. Now let's make that explicit.'"
    )

    table_slide(prs,
        "Three things go wrong with AI — learn to spot and prevent each one",
        ["Risk", "What happens", "Your defense"],
        [
            ["Hallucination", "Claude invents facts, data, or sources", "Verify numbers and claims before sharing with clients"],
            ["Infinite loops", "Claude retries the same failure over and over", "Cancel and rephrase if Claude is stuck"],
            ["Unintended actions", "Claude does something you didn't ask for", "Use Plan mode. Review before approving."],
        ],
        notes="TRAINER'S NOTES: Give a real example for each: "
              "Hallucination: 'Claude says your client's market grew 34% — but it made that up.' "
              "Loops: 'Claude tries to fix a file 15 times, burning tokens, producing nothing.' "
              "Unintended actions: 'You say handle the update, Claude sends the email instead of drafting it.' "
              "These are not theoretical — they happen."
    )

    content_slide(prs,
        "The Sorcerer's Apprentice: define what Claude should NOT do",
        [
            "When you say 'automate X,' Claude optimizes for the goal.",
            "It doesn't know your boundaries unless you state them.",
            "",
            "Bad: 'Handle the client update'",
            "Good: 'Draft a client update but do NOT send it'",
            "",
            "Your safety net:",
            "  1. Plan mode before risky actions (Principle 7)",
            "  2. Claude drafts, you decide (Principle 1)",
            "  3. Only approve the permissions Claude asks for",
        ],
        notes="TRAINER'S NOTES: The Sorcerer's Apprentice metaphor sticks. "
              "Say: 'The apprentice told the broom to carry water. Didn't say when to stop. Same with Claude.' "
              "Emphasize: defining constraints is as important as defining the task."
    )

    table_slide(prs,
        "What to share and what to keep out — practical rules for consultants",
        ["OK to share", "NOT OK to share"],
        [
            ["Public company info", "Client revenue/financials under NDA"],
            ["Your own frameworks and templates", "Raw prospect lists with PII"],
            ["Anonymized campaign data", "Competitive intel under agreement"],
            ["Draft copy and messaging", "Unpublished client pricing"],
            ["General market research", "API keys, passwords, tokens — NEVER"],
        ],
        notes="TRAINER'S NOTES: Don't read this slide. Say: 'Quick reference. Left column = safe. "
              "Right column = never. When in doubt, anonymize. Full details in GUIDELINES.md.' Move on."
    )

    content_slide(prs,
        "Capstone: build one skill that saves you real time every week",
        [
            "Minimum: one skill OR one workflow, pushed to the shared repo",
            "",
            "Demo format (3-4 min per person):",
            "  0:00 - 0:30  State the problem: 'Every week I have to...'",
            "  0:30 - 1:30  Run the skill or workflow live",
            "  1:30 - 3:00  Show output, explain what you'd do with it",
            "  3:00 - 4:00  Group feedback + question",
            "",
            "Pick something you actually do every week. If it saves 30 min, that's the demo.",
        ],
        notes="TRAINER'S NOTES: Be direct: 'Don't build something impressive but useless. "
              "Build something boring but saves you 30 minutes every week.' "
              "Show the build checklist. Then release them to build."
    )

    exercise_slide(prs,
        "Build time: create your Demo Day deliverable (27 min)",
        [
            "1. Pick your task (2 min) — what growth task do you do most often?",
            "2. Write or refine your SKILL.md (10 min) — use Claude Code to help",
            "3. Test it (5 min) — run it, see the output, iterate",
            "4. Push to repo (3 min) — git add . && git commit && git push",
            "5. Practice your demo (5 min) — problem, run it, show output, explain value",
            "",
            "Checklist: task chosen / SKILL.md written / tested / pushed / demo prepared",
            "",
            "Stuck? Ask your buddy first, then the facilitator.",
        ],
        notes="TRAINER'S NOTES: Set a timer. Check in at 10 min: 'Everyone should have a SKILL.md by now.' "
              "At 20 min: 'Testing time — run your skill, see what happens.' "
              "At 25 min: 'Push and practice your demo pitch.' "
              "Common coaching: people write vague SKILL.md files. Push them to be specific about output sections."
    )

    close_slide(prs,
        "Polish your skill. Practice your 3-minute demo.\nNext week is Demo Day.",
        "Refine your SKILL.md based on test runs. Come ready to show what you built.",
        notes="TRAINER'S NOTES: Quick check: 'Hands up if you have something pushed to the repo.' "
              "Anyone who doesn't → help them push before they leave. "
              "End with energy: 'Next week, we show what we built. You've earned it.'"
    )

    prs.save(os.path.join(OUTPUT_DIR, "session-7-guardrails-build.pptx"))
    print("Session 7 done")


# ============================================================
# SESSION 8 — Demo Day
# ============================================================
def build_session_8():
    prs = new_prs()

    title_slide(prs, 8,
        "Demo Day",
        "Show what you built. Vote on the best. Ship the shared repo.",
        notes="TRAINER'S NOTES: No theory today. Energy should be high. "
              "Have the repo open on screen. Keep time strictly — 4 min max per person. "
              "Set up voting (hand-raise or anonymous). Celebrate at the end."
    )

    scr_slide(prs,
        "Over 7 sessions, the team went from 'what is AI?' to building reusable growth workflows in Claude Code.",
        "The question is no longer whether AI is useful for growth work — it's whether the team will keep using and building on what they've learned.",
        "Today: everyone demos their work, we ship the shared repo, and we set up what happens next.",
        notes="TRAINER'S NOTES: Keep this to 30 seconds. The room wants to demo, not listen. "
              "Transition: 'Let's see what you built.'"
    )

    table_slide(prs,
        "Demo format: 3-4 minutes per person — keep it tight",
        ["Time", "What you show"],
        [
            ["0:00 - 0:30", "State the problem: 'Every week I have to...'"],
            ["0:30 - 1:30", "Run the skill or workflow live"],
            ["1:30 - 3:00", "Show the output. Explain what you'd do with it."],
            ["3:00 - 4:00", "One piece of feedback + one question from the group"],
        ],
        notes="TRAINER'S NOTES: Time strictly. Use a visible timer. "
              "If someone goes over, give them a 30-second warning. "
              "After each demo, ask the group: 'One thing you'd use or steal from this?' "
              "Keep energy up between demos."
    )

    exercise_slide(prs,
        "Demos (40 min)",
        [
            "Each person presents their skill or workflow.",
            "",
            "After all demos:",
            "  Vote: 'Most Useful for Client Work' — which would you actually use tomorrow?",
            "  Vote: 'Most Creative Workflow' — which surprised you?",
            "",
            "Then:",
            "  Merge all contributions to main branch",
            "  Final confidence pulse: 1-5 'How confident are you using AI for growth work?'",
            "  Compare to Session 1 baseline",
        ],
        notes="TRAINER'S NOTES: If the group is large (8+), consider splitting into two groups "
              "for demos to keep time. Voting can be hand-raise or anonymous (Slack poll). "
              "The confidence pulse comparison is the payoff — show the Session 1 numbers and today's side by side. "
              "If someone didn't build anything, have them walk through a skill they used and how they'd improve it."
    )

    content_slide(prs,
        "The repo is a living tool — the bootcamp ends, the building doesn't",
        [
            "What's next:",
            "  Keep using skills in daily work — they're in the repo, ready to go",
            "  Add new skills whenever you build something reusable",
            "  Share discoveries in the team channel",
            "",
            "Assign a repo maintainer — one person who reviews and organizes monthly",
            "",
            "Final question: what's the one thing you'll use from this bootcamp next week?",
        ],
        notes="TRAINER'S NOTES: Walk through the repo on screen one last time. "
              "'Look at what 8 people built in 8 weeks.' Assign the repo maintainer (volunteer or nominate). "
              "Go around the room: each person says one sentence about what they'll use. "
              "End on a high note. Celebrate. This was real work."
    )

    close_slide(prs,
        "You went from 'what is AI?' to building reusable growth workflows.\nKeep building. Keep sharing.",
        "",
        notes="TRAINER'S NOTES: Thank everyone. Mention the repo URL one more time. "
              "If applicable, mention follow-up resources (Anthropic Academy, team channel). "
              "Final energy: 'Eight sessions. Real skills. A shared library. Well done.'"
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
