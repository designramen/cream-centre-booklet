"""
Generate the client-facing AI ad production storyboard PDF for
Cream Centre Hyderabad - "The Dishes Are Talking" buffet film.

Run:
    python3 ad-production/build_storyboard.py
Output:
    ad-production/cream-centre-ai-ad-storyboard.pdf
"""

from fpdf import FPDF
from pathlib import Path

OUT = Path(__file__).parent / "cream-centre-ai-ad-storyboard.pdf"

# Cream Centre brand palette
BRAND_RED = (196, 30, 58)        # signature red
BRAND_CREAM = (255, 248, 235)    # warm cream
BRAND_DARK = (38, 24, 18)        # deep cocoa
BRAND_GOLD = (212, 165, 76)      # accent gold
BRAND_GREY = (110, 100, 92)      # soft grey
WHITE = (255, 255, 255)

PAGE_W = 297  # A4 landscape
PAGE_H = 210


class Storyboard(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        # Top bar
        self.set_fill_color(*BRAND_RED)
        self.rect(0, 0, PAGE_W, 10, "F")
        self.set_fill_color(*BRAND_GOLD)
        self.rect(0, 10, PAGE_W, 1.2, "F")
        self.set_y(3)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*WHITE)
        self.cell(0, 4, "CREAM CENTRE  -  HYDERABAD", align="L")
        self.set_y(3)
        self.set_font("Helvetica", "", 9)
        self.cell(0, 4, "AI AD PRODUCTION  /  BUFFET FILM STORYBOARD", align="R")

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-12)
        self.set_draw_color(*BRAND_GOLD)
        self.set_line_width(0.3)
        self.line(15, self.get_y(), PAGE_W - 15, self.get_y())
        self.set_y(-10)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*BRAND_GREY)
        self.cell(0, 5, "Cream Centre  -  India's Iconic Veg Restaurant Since 1958", align="L")
        self.set_y(-10)
        self.cell(0, 5, f"Page {self.page_no() - 1} / 8", align="R")


pdf = Storyboard(orientation="L", unit="mm", format="A4")
pdf.set_auto_page_break(auto=False)
pdf.set_margins(15, 18, 15)


# ---------------------------------------------------------------- COVER
pdf.add_page()
pdf.set_fill_color(*BRAND_DARK)
pdf.rect(0, 0, PAGE_W, PAGE_H, "F")

# decorative diagonal cream wedge
pdf.set_fill_color(*BRAND_CREAM)
pdf.polygon(
    [(0, PAGE_H), (PAGE_W * 0.55, PAGE_H), (0, PAGE_H * 0.45)],
    style="F",
)

# red accent stripe
pdf.set_fill_color(*BRAND_RED)
pdf.rect(0, 28, 90, 4, "F")
pdf.set_fill_color(*BRAND_GOLD)
pdf.rect(0, 33.2, 60, 1.5, "F")

# top label
pdf.set_xy(15, 18)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(*BRAND_GOLD)
pdf.cell(0, 5, "AI AD PRODUCTION  /  CLIENT PITCH DECK")

# title
pdf.set_xy(15, 44)
pdf.set_font("Helvetica", "B", 44)
pdf.set_text_color(*WHITE)
pdf.cell(0, 18, "The Dishes Are Talking")

pdf.set_xy(15, 64)
pdf.set_font("Helvetica", "", 22)
pdf.set_text_color(*BRAND_GOLD)
pdf.cell(0, 10, "A 30-second buffet film for Cream Centre Hyderabad")

# concept line
pdf.set_xy(15, 86)
pdf.set_font("Helvetica", "I", 14)
pdf.set_text_color(*BRAND_CREAM)
pdf.multi_cell(
    180,
    7,
    "Every dish on the buffet has a personality - and they are all\n"
    "fighting for space on the guest's plate.",
)

# bottom block on cream wedge
pdf.set_xy(15, 150)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*BRAND_RED)
pdf.cell(0, 6, "CLIENT")
pdf.set_xy(15, 156)
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(*BRAND_DARK)
pdf.cell(0, 7, "Cream Centre - Hyderabad")

pdf.set_xy(80, 150)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*BRAND_RED)
pdf.cell(0, 6, "FORMAT")
pdf.set_xy(80, 156)
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(*BRAND_DARK)
pdf.cell(0, 7, "30s  -  9:16  &  16:9")

pdf.set_xy(140, 150)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*BRAND_RED)
pdf.cell(0, 6, "PRODUCTION")
pdf.set_xy(140, 156)
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(*BRAND_DARK)
pdf.cell(0, 7, "100% AI Generated")

# right side hero panel
pdf.set_fill_color(*BRAND_RED)
pdf.rect(205, 0, 92, PAGE_H, "F")
pdf.set_fill_color(*BRAND_GOLD)
pdf.rect(205, 0, 1.2, PAGE_H, "F")

pdf.set_xy(212, 30)
pdf.set_font("Helvetica", "B", 60)
pdf.set_text_color(*WHITE)
pdf.cell(0, 60, "699")
pdf.set_xy(212, 88)
pdf.set_font("Helvetica", "B", 14)
pdf.cell(0, 6, "RUPEES  /  UNLIMITED BUFFET")

pdf.set_xy(212, 110)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*BRAND_CREAM)
pdf.cell(0, 5, "HERO LINE")
pdf.set_xy(212, 116)
pdf.set_font("Helvetica", "I", 13)
pdf.set_text_color(*WHITE)
pdf.multi_cell(80, 6, '"At just Rs 699...\nevery dish wants your attention."')

pdf.set_xy(212, 175)
pdf.set_font("Helvetica", "", 9)
pdf.set_text_color(*BRAND_CREAM)
pdf.cell(0, 4, "Prepared by  -  Design Ramen Studio")
pdf.set_xy(212, 180)
pdf.cell(0, 4, "Storyboard v1.0  -  For client review")


# ---------------------------------------------------------------- PAGE 2: CONCEPT
pdf.add_page()
pdf.set_text_color(*BRAND_DARK)

pdf.set_xy(15, 22)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(*BRAND_RED)
pdf.cell(0, 4, "01  /  THE BIG IDEA")

pdf.set_xy(15, 30)
pdf.set_font("Helvetica", "B", 32)
pdf.set_text_color(*BRAND_DARK)
pdf.cell(0, 12, "Every dish has a personality.")
pdf.set_xy(15, 42)
pdf.cell(0, 12, "And an ego.")

pdf.set_xy(15, 62)
pdf.set_font("Helvetica", "", 13)
pdf.set_text_color(*BRAND_DARK)
pdf.multi_cell(
    160,
    6.5,
    "We turn the Cream Centre buffet into a playful, cinematic\n"
    "argument between the dishes themselves. Paneer Butter Masala,\n"
    "Biryani, Crispy Corn, Pani Puri, Mojito, Kabab, Butter Naan,\n"
    "Gulab Jamun and Ice Cream all believe they are the reason\n"
    "guests come back - and they say it out loud.\n"
    "\n"
    "The film is fully AI-generated: hero food shots, character\n"
    "performance, lip-sync, sound design and grading - delivered\n"
    "in days, not weeks, at a fraction of a live shoot.",
)

# right card - why this works
pdf.set_fill_color(*BRAND_CREAM)
pdf.rect(180, 22, 102, 165, "F")
pdf.set_fill_color(*BRAND_GOLD)
pdf.rect(180, 22, 102, 1.5, "F")

pdf.set_xy(186, 28)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(*BRAND_RED)
pdf.cell(0, 4, "WHY THIS WORKS")

pdf.set_xy(186, 36)
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(*BRAND_DARK)
pdf.cell(0, 7, "Sells variety without")
pdf.set_xy(186, 43)
pdf.cell(0, 7, "a single voiceover line.")

bullets = [
    ("Tone", "Playful, cinematic, family-safe humour."),
    ("Hook", "Talking dishes are scroll-stopping on Reels & YT Shorts."),
    ("Coverage", "9 hero dishes featured in 30 seconds."),
    ("Recall", "Rs 699 price point lands in the final 3 seconds."),
    ("Scale", "Re-cut into 6s, 10s and 15s edits for paid media."),
]
y = 56
for label, text in bullets:
    pdf.set_xy(186, y)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*BRAND_RED)
    pdf.cell(20, 5, label.upper())
    pdf.set_xy(186, y + 5)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_DARK)
    pdf.multi_cell(92, 5, text)
    y += 18


# ---------------------------------------------------------------- SCENE PAGES
SCENES = [
    {
        "no": "SCENE 01",
        "time": "0 - 4 sec",
        "shot": "Buffet table reveal",
        "camera": "Slow dolly-in across a steaming buffet line. Soft top light, shallow depth.",
        "mood": "Anticipation. Warm and inviting.",
        "sfx": "Gentle restaurant ambience  -  cutlery, distant chatter.",
        "lines": [
            ("Paneer Butter Masala", "Guys... looks like another hungry table is coming."),
            ("Biryani", "Relax. They always come for me first."),
        ],
        "note": "Establish the world. Two confident dishes set up the rivalry.",
    },
    {
        "no": "SCENE 02",
        "time": "4 - 9 sec",
        "shot": "Crispy Corn & Pani Puri close-ups",
        "camera": "Two quick macro shots. Steam rising off corn, puri cracking on cue.",
        "mood": "Cheeky, competitive.",
        "sfx": "Crowd cheering swells on the Pani Puri reveal.",
        "lines": [
            ("Crispy Corn", "Please... one bite of me and they forget everyone else."),
            ("Pani Puri", "Until I enter the table."),
        ],
        "note": "Escalation. Starters jump into the argument.",
    },
    {
        "no": "SCENE 03",
        "time": "9 - 15 sec",
        "shot": "Mojito pour + starters being served",
        "camera": "Top-down mojito pour with mint splash, then a hand placing a kabab platter.",
        "mood": "Refreshing, energetic.",
        "sfx": "Ice clink, fizz, soft sitar-electronica bed kicks in.",
        "lines": [
            ("Mint Mojito", "Can we all agree? I'm the reason dinner starts."),
            ("Hara Bhara Kabab", "Cute. But I'm the reason plates get refilled."),
        ],
        "note": "Beverages vs starters - first peak of the argument.",
    },
    {
        "no": "SCENE 04",
        "time": "15 - 22 sec",
        "shot": "Naan dipped into curry + biryani steam hero",
        "camera": "Slow-mo naan tear and dip. Cut to overhead biryani lid lift, steam billows.",
        "mood": "Comfort, hero food moment.",
        "sfx": "Sizzle, low warm bass note.",
        "lines": [
            ("Butter Naan", "Without me, these curries are incomplete."),
            ("Paneer Butter Masala", "Fair enough, partner."),
        ],
        "note": "Truce moment - mains and breads team up. Emotional anchor of the film.",
    },
    {
        "no": "SCENE 05",
        "time": "22 - 27 sec",
        "shot": "Gulab Jamun & ice cream close-up",
        "camera": "Spoon cracks a gulab jamun, syrup oozes. Ice cream scoop lands beside it.",
        "mood": "Indulgent, climactic.",
        "sfx": "Soft chime + playful sting on the punchline.",
        "lines": [
            ("Gulab Jamun", "Move aside everyone... I'm the finale."),
            ("Ice Cream", "Only because I make you cooler."),
        ],
        "note": "Dessert wins the last laugh.",
    },
    {
        "no": "SCENE 06",
        "time": "27 - 30 sec",
        "shot": "Full buffet spread - pull back to wide",
        "camera": "Crane pull-back revealing the entire spread, logo lockup fades in.",
        "mood": "Triumphant, abundant.",
        "sfx": "Music resolves. Single warm chime on the price reveal.",
        "lines": [
            ("VO", '"At just Rs 699... every dish wants your attention."'),
            ("On-screen text", "Unlimited Buffet Now Live  -  Bring Your Hunger."),
        ],
        "note": "Price + CTA + logo. Lock the offer in the viewer's head.",
    },
]


def scene_page(scene):
    pdf.add_page()

    # Scene header
    pdf.set_xy(15, 22)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*BRAND_RED)
    pdf.cell(0, 4, f"{scene['no']}  -  {scene['time']}")

    pdf.set_xy(15, 30)
    pdf.set_font("Helvetica", "B", 26)
    pdf.set_text_color(*BRAND_DARK)
    pdf.cell(0, 10, scene["shot"])

    # Left: storyboard frame placeholder
    frame_x, frame_y, frame_w, frame_h = 15, 50, 150, 90
    pdf.set_fill_color(*BRAND_DARK)
    pdf.rect(frame_x, frame_y, frame_w, frame_h, "F")
    pdf.set_fill_color(*BRAND_GOLD)
    pdf.rect(frame_x, frame_y, frame_w, 1.2, "F")
    pdf.rect(frame_x, frame_y + frame_h - 1.2, frame_w, 1.2, "F")

    # corner ticks
    pdf.set_draw_color(*BRAND_GOLD)
    pdf.set_line_width(0.4)
    tick = 4
    for cx, cy in [
        (frame_x, frame_y),
        (frame_x + frame_w, frame_y),
        (frame_x, frame_y + frame_h),
        (frame_x + frame_w, frame_y + frame_h),
    ]:
        pdf.line(cx - tick, cy, cx + tick, cy)
        pdf.line(cx, cy - tick, cx, cy + tick)

    pdf.set_xy(frame_x + 6, frame_y + 6)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*BRAND_GOLD)
    pdf.cell(0, 4, "AI-GENERATED FRAME  /  REFERENCE")

    pdf.set_xy(frame_x, frame_y + frame_h / 2 - 6)
    pdf.set_font("Helvetica", "I", 12)
    pdf.set_text_color(*BRAND_CREAM)
    pdf.cell(frame_w, 6, scene["shot"], align="C")
    pdf.set_xy(frame_x, frame_y + frame_h / 2 + 2)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_GOLD)
    pdf.cell(frame_w, 5, scene["time"], align="C")

    # Camera + mood + sfx block (below the frame)
    meta_y = frame_y + frame_h + 6
    pdf.set_xy(frame_x, meta_y)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*BRAND_RED)
    pdf.cell(28, 4, "CAMERA")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_DARK)
    pdf.multi_cell(122, 4.5, scene["camera"])

    pdf.set_xy(frame_x, pdf.get_y() + 1)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*BRAND_RED)
    pdf.cell(28, 4, "MOOD")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_DARK)
    pdf.multi_cell(122, 4.5, scene["mood"])

    pdf.set_xy(frame_x, pdf.get_y() + 1)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*BRAND_RED)
    pdf.cell(28, 4, "SFX")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_DARK)
    pdf.multi_cell(122, 4.5, scene["sfx"])

    # Right column: dialogue card
    dx, dy, dw, dh = 175, 50, 107, 140
    pdf.set_fill_color(*BRAND_CREAM)
    pdf.rect(dx, dy, dw, dh, "F")
    pdf.set_fill_color(*BRAND_RED)
    pdf.rect(dx, dy, dw, 12, "F")

    pdf.set_xy(dx + 5, dy + 3)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(*WHITE)
    pdf.cell(0, 6, "DIALOGUE  /  VOICE")

    y_line = dy + 18
    for speaker, line in scene["lines"]:
        pdf.set_xy(dx + 5, y_line)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(*BRAND_RED)
        pdf.cell(0, 5, speaker)
        pdf.set_xy(dx + 5, y_line + 6)
        pdf.set_font("Helvetica", "I", 11)
        pdf.set_text_color(*BRAND_DARK)
        pdf.multi_cell(dw - 10, 5.5, f'"{line}"')
        y_line = pdf.get_y() + 5

    # director's note
    pdf.set_xy(dx + 5, dy + dh - 32)
    pdf.set_draw_color(*BRAND_GOLD)
    pdf.set_line_width(0.3)
    pdf.line(dx + 5, dy + dh - 34, dx + dw - 5, dy + dh - 34)

    pdf.set_xy(dx + 5, dy + dh - 30)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*BRAND_RED)
    pdf.cell(0, 4, "DIRECTOR'S NOTE")
    pdf.set_xy(dx + 5, dy + dh - 24)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_DARK)
    pdf.multi_cell(dw - 10, 4.5, scene["note"])


for scene in SCENES:
    scene_page(scene)


# ---------------------------------------------------------------- FINAL: DELIVERABLES
pdf.add_page()

pdf.set_xy(15, 22)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(*BRAND_RED)
pdf.cell(0, 4, "08  /  DELIVERABLES & NEXT STEPS")

pdf.set_xy(15, 30)
pdf.set_font("Helvetica", "B", 30)
pdf.set_text_color(*BRAND_DARK)
pdf.cell(0, 12, "What you get.")

# Left column - deliverables list
items = [
    ("Master film", "30s 16:9 + 9:16 vertical cut, 4K, with subtitles."),
    ("Social cut-downs", "15s, 10s and 6s versions for Reels, Shorts, Meta and YouTube paid."),
    ("Stills pack", "9 hero food stills (1 per dish), 5 lifestyle stills - all AI-generated."),
    ("Sound design", "Custom music bed, character VO, foley and final mix at -14 LUFS."),
    ("Source files", "Project files, prompts, upscaled renders and editable captions."),
]

y = 55
for title, desc in items:
    pdf.set_xy(15, y)
    pdf.set_fill_color(*BRAND_RED)
    pdf.rect(15, y + 2, 3, 3, "F")
    pdf.set_xy(22, y)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*BRAND_DARK)
    pdf.cell(0, 5, title)
    pdf.set_xy(22, y + 6)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(*BRAND_GREY)
    pdf.multi_cell(140, 5, desc)
    y += 18

# Right column - timeline card
tx, ty, tw, th = 180, 50, 102, 140
pdf.set_fill_color(*BRAND_DARK)
pdf.rect(tx, ty, tw, th, "F")
pdf.set_fill_color(*BRAND_GOLD)
pdf.rect(tx, ty, tw, 1.5, "F")

pdf.set_xy(tx + 6, ty + 8)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*BRAND_GOLD)
pdf.cell(0, 5, "PRODUCTION TIMELINE")

pdf.set_xy(tx + 6, ty + 16)
pdf.set_font("Helvetica", "B", 18)
pdf.set_text_color(*WHITE)
pdf.cell(0, 8, "10 working days")

timeline = [
    ("Day 1-2",  "Lock script, voices, dish list."),
    ("Day 3-5",  "AI shot generation + selects."),
    ("Day 6-7",  "Edit, lip-sync, grade."),
    ("Day 8",    "Sound design + mix."),
    ("Day 9",    "Client review round."),
    ("Day 10",   "Final delivery, all cuts."),
]
y2 = ty + 34
for label, text in timeline:
    pdf.set_xy(tx + 6, y2)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*BRAND_GOLD)
    pdf.cell(22, 5, label)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*BRAND_CREAM)
    pdf.cell(0, 5, text)
    y2 += 8

# CTA strip at bottom
pdf.set_fill_color(*BRAND_RED)
pdf.rect(15, 175, 160, 15, "F")
pdf.set_xy(20, 178)
pdf.set_font("Helvetica", "B", 13)
pdf.set_text_color(*WHITE)
pdf.cell(0, 5, "Ready to go to camera (without a camera)?")
pdf.set_xy(20, 184)
pdf.set_font("Helvetica", "", 10)
pdf.cell(0, 4, "Approve this storyboard and we start AI generation tomorrow.")


pdf.output(str(OUT))
print(f"Wrote {OUT}  ({OUT.stat().st_size // 1024} KB)")
