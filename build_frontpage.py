#!/usr/bin/env python3
"""Build the front page for Sunday, 29 November 2026 (make.fun news-image-20261129).

Renders two drafts (A: classic broadsheet, B: split lead) from the same
verified content. All text is laid out in code so names, numbers and
spelling stay exact. Run: python3 build_frontpage.py
Outputs: drafts/draft-a.png, drafts/draft-b.png (1024x1024 each).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ILLU = os.path.join(HERE, "assets", "spain-votes-illustration.png")

W = H = 1024
MARGIN = 36
PAPER = (250, 245, 233)
INK = (17, 17, 17)
NAVY = (20, 42, 92)
RED = (176, 30, 36)
GREY = (90, 86, 78)
RULE_LIGHT = (201, 194, 180)

F_SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
F_SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
F_SERIF_IT = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def hline(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def masthead(draw):
    f_mast = font(F_SERIF_BLACK, 58)
    draw.text((MARGIN, 26), "THE WORLD TODAY", font=f_mast, fill=INK)
    f_date = font(F_SANS_BOLD, 19)
    draw.text((MARGIN, 96), "SUNDAY, 29 NOVEMBER 2026", font=f_date, fill=RED)
    f_right = font(F_SANS, 19)
    right = "ALL TIMES UTC"
    draw.text((W - MARGIN - draw.textlength(right, font=f_right), 96),
              right, font=f_right, fill=GREY)
    hline(draw, MARGIN, W - MARGIN, 126, width=3)
    hline(draw, MARGIN, W - MARGIN, 132, width=1)


def footer(draw, y):
    hline(draw, MARGIN, W - MARGIN, y, fill=RULE_LIGHT, width=1)
    f = font(F_SANS, 15)
    txt = "Sources: Reuters, Formula 1, ATP Tour, Premier League, AP, ESPNcricinfo  ·  All times UTC"
    draw.text((MARGIN, y + 8), txt, font=f, fill=GREY)


LEAD_KICKER = "MADRID  —  GENERAL ELECTION"
LEAD_HEAD = "PP wins Spain as Vox surge delivers an absolute majority"
LEAD_STAND = ("With about 96% of votes counted, the PP takes 133 seats and Vox 52 — "
              "185 together, past the 176 needed for a majority. Sánchez concedes; "
              "Feijóo must now govern with Vox.")
LEAD_CAPTION = ("Voters queue at a polling station in Madrid. The PP finished first; "
                "Vox rose to 52.")

SUPPORTING = [
    ("BOLOGNA, ITALY",
     "Italy beat Spain 2-1 for a fourth straight Davis Cup title, winning the deciding doubles 6-2, 7-5."),
    ("LUSAIL, QATAR",
     "Antonelli wins the Qatar Grand Prix by 31 seconds from Russell in a Mercedes one-two; Piastri is third."),
    ("LONDON, ENGLAND",
     "Arsenal twice come back to draw 2-2 with Man City and stay six points clear; Everton hold Liverpool 1-1."),
    ("TEL AVIV, ISRAEL",
     "Netanyahu–Eisenkot unity talks end without a deal; no further meetings planned."),
    ("SYDNEY, AUSTRALIA",
     "England win the fourth T20 by seven runs — Marsh's 119 in vain — and seal the series 3-1."),
]

TIMETABLE = [
    ("08:15", "England win 4th T20 by 7 runs"),
    ("12:00", "Everton 1–1 Liverpool"),
    ("14:00", "Italy win Davis Cup 2–1"),
    ("16:00", "Antonelli wins Qatar GP"),
    ("16:30", "Arsenal 2–2 Man City"),
    ("19:00", "Spain polls close"),
    ("20:00", "First Spain results: PP leads"),
]


def section_header(draw, y, text):
    f = font(F_SANS_BOLD, 20)
    draw.text((MARGIN, y), text, font=f, fill=INK)
    hline(draw, MARGIN, W - MARGIN, y + 30, fill=INK, width=2)
    return y + 42


def support_item(draw, x, y, max_w, label, sentence, label_size=19, body_size=21):
    f_lab = font(F_SANS_BOLD, label_size)
    draw.text((x, y), label, font=f_lab, fill=RED)
    y += label_size + 8
    f_body = font(F_SANS, body_size)
    y = draw_wrapped(draw, x, y, sentence, f_body, max_w, leading=int(body_size * 1.25))
    return y


def draft_a():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    illu = Image.open(ILLU).convert("RGB")
    iw, ih = W - 2 * MARGIN, 300
    illu = illu.resize((iw, ih), Image.LANCZOS)
    img.paste(illu, (MARGIN, 148))
    d.rectangle([MARGIN, 148, MARGIN + iw, 148 + ih], outline=INK, width=2)
    y = 148 + ih + 10
    f_cap = font(F_SERIF_IT, 18)
    y = draw_wrapped(d, MARGIN, y, LEAD_CAPTION, f_cap, iw, fill=GREY, leading=22)
    y += 8
    f_kick = font(F_SANS_BOLD, 21)
    d.text((MARGIN, y), LEAD_KICKER, font=f_kick, fill=RED)
    y += 32
    f_head = font(F_SERIF_BLACK, 54)
    y = draw_wrapped(d, MARGIN, y, LEAD_HEAD, f_head, iw, leading=60)
    y += 6
    f_stand = font(F_SERIF, 22)
    y = draw_wrapped(d, MARGIN, y, LEAD_STAND, f_stand, iw, leading=28)
    y += 12
    y = section_header(d, y, "AROUND THE WORLD")
    col_w = (W - 2 * MARGIN - 56) // 3
    col_y = [y, y, y]
    for i, (lab, sent) in enumerate(SUPPORTING):
        cx = MARGIN + (i % 3) * (col_w + 28)
        col_y[i % 3] = support_item(d, cx, col_y[i % 3], col_w, lab, sent,
                                    label_size=17, body_size=19)
        col_y[i % 3] += 14
    footer(d, 988)
    return img


def draft_b():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    left_w = 540
    right_x = MARGIN + left_w + 24
    right_w = W - MARGIN - right_x
    y = 150
    f_kick = font(F_SANS_BOLD, 20)
    d.text((MARGIN, y), LEAD_KICKER, font=f_kick, fill=RED)
    y += 32
    f_head = font(F_SERIF_BLACK, 52)
    y = draw_wrapped(d, MARGIN, y, LEAD_HEAD, f_head, left_w, leading=58)
    y += 6
    f_stand = font(F_SERIF, 22)
    y = draw_wrapped(d, MARGIN, y, LEAD_STAND, f_stand, left_w, leading=28)
    y += 10
    # numbers strip
    hline(d, MARGIN, MARGIN + left_w, y, fill=RULE_LIGHT, width=1)
    y += 10
    f_num = font(F_SANS_BOLD, 30)
    f_numlab = font(F_SANS, 16)
    nums = [("38.6M", "voters"), ("350", "seats"), ("176", "to win")]
    nx = MARGIN
    for val, lab in nums:
        d.text((nx, y), val, font=f_num, fill=NAVY)
        d.text((nx, y + 36), lab, font=f_numlab, fill=GREY)
        nx += 175
    y += 62
    hline(d, MARGIN, MARGIN + left_w, y, fill=RULE_LIGHT, width=1)
    y += 10
    f_cap = font(F_SERIF_IT, 18)
    y = draw_wrapped(d, MARGIN, y, LEAD_CAPTION, f_cap, left_w, fill=GREY, leading=22)
    # illustration right
    illu = Image.open(ILLU).convert("RGB")
    ih = 430
    illu = illu.resize((right_w, ih), Image.LANCZOS)
    d.rectangle([right_x, 150, right_x + right_w, 150 + ih], outline=INK, width=2)
    img.paste(illu, (right_x, 150))
    y2 = section_header(d, max(y, 150 + ih) + 16, "AROUND THE WORLD")
    col_w = (W - 2 * MARGIN - 56) // 3
    col_y = [y2, y2, y2]
    for i, (lab, sent) in enumerate(SUPPORTING):
        cx = MARGIN + (i % 3) * (col_w + 28)
        col_y[i % 3] = support_item(d, cx, col_y[i % 3], col_w, lab, sent,
                                    label_size=17, body_size=19)
        col_y[i % 3] += 14
    # timetable as the 6th cell
    cx = MARGIN + 2 * (col_w + 28)
    yy = col_y[2]
    f_tt = font(F_SANS_BOLD, 17)
    d.text((cx, yy), "TODAY IN UTC", font=f_tt, fill=INK)
    yy += 22
    for t, what in TIMETABLE:
        d.text((cx, yy), t, font=font(F_SANS_BOLD, 14), fill=RED)
        d.text((cx + 50, yy), what, font=font(F_SANS, 14), fill=INK)
        yy += 18
    footer(d, 984)
    return img


if __name__ == "__main__":
    import shutil
    a = draft_a()
    a.save(os.path.join(HERE, "drafts", "draft-a.png"))
    b = draft_b()
    b.save(os.path.join(HERE, "drafts", "draft-b.png"))
    # Draft A won the 320 px test: its lead (big illustration + two-line
    # headline) is grasped fastest. It is the final entry image.
    shutil.copyfile(os.path.join(HERE, "drafts", "draft-a.png"),
                    os.path.join(HERE, "assets", "entry.png"))
    print("drafts written; draft A copied to assets/entry.png")
