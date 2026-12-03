"""Render the 3 December 2026 edition from the local copy desk file."""

from collections import Counter
from dataclasses import dataclass
from datetime import date, time
from functools import cache
from itertools import combinations
from math import hypot
from pathlib import Path
import re

from PIL import Image, ImageColor, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
FONT_ROOT = Path("/usr/share/fonts/truetype")
FONTS = {
    "serif": "liberation/LiberationSerif-Bold.ttf",
    "bold": "liberation/LiberationSans-Bold.ttf",
    "sans": "liberation/LiberationSans-Regular.ttf",
    "number": "dejavu/DejaVuSans-Bold.ttf",
}
SIZE = 1024
MARGIN = 24
RIGHT = SIZE - MARGIN
EDITION = date(2026, 12, 3)
REPORT_DATE = "3 DEC"
PAPER = "#F6F1E3"
INK = "#191919"
RED = "#A61E1E"
BLUE = "#1D4E89"
TEAL = "#0F6B5C"
GOLD = "#B8860B"
RULE = "#C9C2AE"
MUTED = "#49453D"
COLUMNS = (
    ("Europe",),
    ("East Asia", "Middle East"),
    ("South & Southeast Asia",),
    ("Africa", "Americas", "Space & Science"),
    ("Markets",),
)
PLACES = {
    # City, longitude, latitude, and label offset from the exact map point.
    1: ("Kyiv", 30.52, 50.45, (-5, -17)),
    2: ("Beijing", 116.41, 39.90, (10, -14)),
    3: ("Beirut", 35.50, 33.89, (20, -2)),
    4: ("Sumatra (Aceh)", 96.21, 4.70, (16, 22)),
    5: ("Colombo", 79.86, 6.93, (-9, 22)),
    6: ("Surat Thani", 99.33, 9.14, (28, 1)),
    7: ("Yangon", 96.17, 16.87, (4, -8)),
    8: ("Nouakchott", -15.98, 18.07, (-21, -5)),
    9: ("Washington", -77.04, 38.91, (0, 12)),
    10: ("Gaza", 34.47, 31.50, (2, 16)),
    11: ("Ankara", 32.85, 39.93, (-21, 0)),
    12: ("New Delhi", 77.21, 28.61, (2, -24)),
    13: ("Moscow", 37.62, 55.76, (15, -13)),
    14: ("Islamabad", 73.05, 33.68, (-20, -15)),
}
CONTINENTS = (
    # North America, Greenland, South America, Africa, Eurasia, and Oceania.
    ((-167, 65), (-158, 72), (-139, 70), (-128, 71), (-121, 75), (-106, 73),
     (-95, 76), (-81, 73), (-75, 65), (-85, 61), (-79, 54), (-62, 58),
     (-56, 51), (-65, 45), (-71, 43), (-74, 37), (-81, 31), (-80, 25),
     (-88, 29), (-95, 28), (-97, 23), (-88, 21), (-87, 16), (-81, 9),
     (-78, 9), (-79, 6), (-85, 9), (-94, 16), (-103, 21), (-112, 29),
     (-117, 32), (-124, 40), (-124, 49), (-134, 56), (-147, 58), (-162, 54),
     (-166, 59), (-155, 62)),
    ((-73, 77), (-62, 82), (-30, 81), (-17, 75), (-22, 68), (-44, 60), (-57, 64)),
    ((-81, 9), (-74, 11), (-61, 10), (-49, 4), (-35, -6), (-38, -14), (-47, -25),
     (-52, -30), (-57, -38), (-67, -55), (-74, -53), (-74, -44), (-72, -35),
     (-74, -23), (-77, -13), (-81, -5)),
    ((-17, 14), (-16, 23), (-10, 30), (0, 36), (11, 37), (16, 32), (23, 33),
     (33, 31), (39, 17), (43, 12), (51, 11), (44, 1), (40, -13), (35, -20),
     (32, -27), (27, -34), (17, -34), (11, -23), (12, -17), (7, -5),
     (9, 3), (3, 6), (-5, 5), (-13, 8)),
    ((-10, 36), (-9, 43), (1, 44), (-5, 48), (6, 54), (12, 57), (7, 62),
     (19, 71), (28, 71), (31, 66), (42, 67), (51, 69), (59, 68), (65, 73),
     (80, 74), (102, 77), (119, 73), (139, 73), (156, 71), (176, 67),
     (170, 61), (159, 58), (163, 52), (155, 54), (153, 59), (140, 57),
     (136, 49), (128, 42), (129, 35), (122, 38), (120, 33), (122, 28),
     (116, 22), (108, 21), (108, 16), (106, 9), (102, 13), (100, 8),
     (104, 2), (100, 4), (96, 12), (94, 17), (91, 22), (88, 21), (83, 17),
     (80, 8), (76, 9), (72, 19), (66, 24), (61, 25), (57, 24), (58, 19),
     (50, 14), (45, 12), (39, 18), (35, 27), (34, 31), (36, 36), (29, 37),
     (24, 35), (21, 39), (16, 43), (17, 39), (12, 43), (9, 44), (4, 43),
     (0, 40), (-6, 36)),
    ((112, -23), (118, -18), (126, -14), (133, -12), (140, -17), (143, -10),
     (149, -19), (154, -27), (151, -34), (144, -39), (135, -35),
     (128, -31), (117, -35), (113, -30)),
    ((-10, 50), (-5, 59), (0, 53), (2, 51), (-4, 50)),
    ((-25, 63), (-22, 66), (-14, 66), (-13, 64)),
    ((48, -13), (50, -17), (47, -25), (43, -25), (44, -18)),
    ((129, 32), (136, 34), (140, 41), (146, 44), (145, 40), (142, 36), (136, 33)),
    ((95, 6), (101, 3), (106, -6), (102, -5), (98, -1)),
    ((105, -5), (116, -8), (115, -9), (106, -8)),
    ((109, 0), (112, 5), (118, 7), (117, 1), (116, -4), (110, -2)),
    ((121, 18), (124, 12), (126, 6), (122, 9), (119, 15)),
    ((131, -1), (142, -2), (151, -9), (146, -9), (135, -5)),
    ((167, -46), (170, -41), (178, -37), (175, -42), (171, -47)),
    ((80, 9), (82, 7), (80, 5), (79, 7)),
    ((-85, 23), (-78, 23), (-74, 20), (-79, 21)),
)


@dataclass(frozen=True)
class Story:
    number: int
    section: str
    region: str
    headline: str
    summary: str
    source: str
    brief: str


@dataclass(frozen=True)
class Event:
    story: int
    utc: time | None
    label: str


def source_name(markdown):
    return re.sub(r"\[([^\]]+)\]\[[^\]]+\]", r"\1", markdown)


def read_content(path):
    stories, events = {}, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        fields = [part.strip() for part in line.strip("|").split("|")]
        if not fields[0].isdigit():
            continue
        number = int(fields[0])
        if len(fields) == 8:
            _, section, region, edition_date, headline, summary, source, brief = fields
            if number in stories or not all(fields):
                raise ValueError(f"Duplicate or incomplete story {number}")
            if edition_date != EDITION.isoformat():
                raise ValueError(f"Story {number} must carry the {EDITION} edition date")
            if section not in {name for column in COLUMNS for name in column}:
                raise ValueError(f"Unknown section for story {number}: {section}")
            stories[number] = Story(
                number, section, region, headline, summary, source_name(source), brief
            )
        elif len(fields) == 4 and all(fields):
            _, utc, label, _ = fields
            if utc != "All day" and not re.fullmatch(r"[0-2]\d:[0-5]\d", utc):
                raise ValueError(f"Invalid UTC time for story {number}: {utc}")
            events.append(Event(number, None if utc == "All day" else time.fromisoformat(utc), label))
        else:
            raise ValueError(f"Malformed content row for story {number}")
    if set(stories) != set(range(1, len(stories) + 1)) or not PLACES.keys() <= stories.keys():
        raise ValueError("Stories must be numbered consecutively and include all map references")
    if not 6 <= len(events) <= 8 or len({event.story for event in events}) != len(events):
        raise ValueError("The timeline needs six to eight distinct events")
    for event in events:
        if event.story not in stories:
            raise ValueError(f"Timeline story {event.story} is missing")
    return stories, sorted(events, key=lambda event: (event.utc or time.min, event.story))


@cache
def face(kind, size):
    return ImageFont.truetype(str(FONT_ROOT / FONTS[kind]), size)


class Page:
    def __init__(self):
        self.image = Image.new("RGB", (SIZE, SIZE), PAPER)
        self.draw = ImageDraw.Draw(self.image)
        self.text_boxes = []

    def label(self, x, y, value, size, *, kind="sans", fill=INK, anchor="lt", width=None):
        font = face(kind, size)
        box = self.draw.textbbox((x, y), value, font=font, anchor=anchor)
        left, top, right, bottom = box
        if left < 0 or top < 0 or right > SIZE or bottom > SIZE:
            raise ValueError(f"Text outside the page: {value!r} at {box}")
        if width is not None and right - left > width:
            raise ValueError(f"Text exceeds its {width}px column: {value!r} ({right - left}px)")
        self.text_boxes.append((value, box))
        self.draw.text((x, y), value, font=font, fill=fill, anchor=anchor)

    def check_text_overlap(self):
        for index, (label, (left, top, right, bottom)) in enumerate(self.text_boxes):
            for other, (other_left, other_top, other_right, other_bottom) in self.text_boxes[:index]:
                if max(left, other_left) < min(right, other_right) and max(top, other_top) < min(bottom, other_bottom):
                    raise ValueError(f"Text overlap: {label!r} and {other!r}")


def wrap(value, kind, size, width):
    font = face(kind, size)
    lines = []
    line = ""
    for word in value.split():
        candidate = f"{line} {word}" if line else word
        if line and font.getlength(candidate) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def kyiv_scene(draw):
    draw.rectangle((0, 0, 383, 119), fill="#22394B")
    for top, bottom, color in ((26, 49, "#374C59"), (50, 77, "#58646A"), (78, 97, "#7B6E67")):
        draw.rectangle((0, top, 383, bottom), fill=color)
    for i, y in enumerate((18, 25, 35, 37, 48, 64, 65, 71)):
        draw.line((0, y, 383, y + (i % 3)), fill="#52616A")
    draw.ellipse((289, 7, 321, 39), fill="#E7B788")
    for x, y, w, h in ((12, 68, 27, 20), (39, 76, 21, 22), (67, 65, 27, 27), (255, 72, 17, 20),
                        (278, 62, 26, 36), (311, 69, 26, 27), (336, 55, 24, 38), (359, 70, 26, 27)):
        draw.rectangle((x, y, x + w, y + h), fill="#263744")
        for window_x in range(x + 4, x + w - 1, 6):
            draw.line((window_x, y + 5, window_x, y + 8), fill="#A6866E")
    for smoke in (
        [(20, 110), (32, 92), (50, 74), (47, 60), (59, 49), (86, 40), (105, 27),
         (131, 25), (113, 40), (90, 48), (81, 66), (91, 77), (61, 98), (59, 110)],
        [(304, 108), (310, 89), (330, 75), (319, 63), (330, 52), (354, 45),
         (378, 27), (383, 33), (374, 52), (352, 63), (360, 78), (344, 101), (337, 109)],
    ):
        draw.polygon(smoke, fill="#424B50")
        draw.line(smoke[2:8], fill="#676963", width=2)
    # The opera house is a stylised silhouette with a central dome and colonnade.
    draw.rectangle((70, 91, 273, 100), fill="#172630")
    draw.rectangle((111, 66, 233, 94), fill="#172630")
    draw.pieslice((151, 38, 196, 86), 180, 360, fill="#172630")
    draw.rectangle((169, 36, 179, 52), fill="#172630")
    draw.line((174, 29, 174, 38), fill="#172630", width=2)
    draw.polygon(((106, 67), (172, 51), (238, 67)), fill="#263943", outline="#9D866F")
    draw.line((109, 69, 235, 69), fill="#C3A687", width=2)
    for x in range(118, 228, 12):
        draw.rectangle((x, 72, x + 3, 87), fill="#A48B73")
    draw.line((109, 90, 235, 90), fill="#BEA187", width=2)
    draw.rectangle((0, 100, 383, 119), fill="#172830")
    draw.line((0, 112, 383, 112), fill="#887265", width=1)
    for x, y in ((46, 101), (315, 102)):
        draw.polygon(((x-26, y+6), (x-23, y-3), (x-11, y-3), (x-3, y-12),
                      (x+15, y-12), (x+25, y-3), (x+31, y), (x+31, y+6)),
                     fill="#24333A", outline="#AC8A73")
        draw.ellipse((x-17, y+3, x-7, y+12), fill="#10191E")
        draw.ellipse((x+16, y+3, x+26, y+12), fill="#10191E")
        draw.polygon(((x-3, y+1), (x-12, y-10), (x-5, y-7), (x-3, y-22),
                      (x+4, y-13), (x+9, y-26), (x+13, y-9), (x+22, y-12),
                      (x+17, y+2)), fill="#E26A37")
        draw.polygon(((x, y+1), (x+1, y-8), (x+7, y-5), (x+10, y-14),
                      (x+15, y)), fill="#F2BB62")
    for x, y, span in ((95, 19, 21), (235, 24, 32), (273, 11, 17)):
        draw.polygon(((x-span, y-4), (x-4, y-1), (x, y-3), (x+4, y-1),
                      (x+span, y-4), (x+10, y+4), (x, y+5), (x-10, y+4)), fill="#101B22")


def beijing_scene(draw):
    draw.rectangle((0, 0, 383, 119), fill="#E9CFA7")
    draw.ellipse((284, -24, 377, 65), fill="#F3DFC0")
    draw.polygon(((27, 39), (66, 24), (312, 24), (353, 39)), fill="#9C4937")
    draw.rectangle((46, 37, 334, 77), fill="#BD916B")
    draw.rectangle((53, 43, 327, 74), fill="#705646")
    for x in range(59, 327, 24):
        draw.rectangle((x, 40, x + 8, 75), fill="#E7C9A0")
        draw.rectangle((x + 7, 42, x + 9, 75), fill="#A87553")
        draw.rectangle((x - 2, 38, x + 10, 42), fill="#EED8B3")
        draw.rectangle((x - 2, 73, x + 10, 77), fill="#DBB483")
    for y, color in ((78, "#A58165"), (81, "#BF9D78"), (84, "#D6B28A")):
        draw.rectangle((27, y, 352, y+2), fill=color)
    draw.rectangle((0, 87, 383, 119), fill="#CDAF87")
    draw.polygon(((165, 76), (225, 76), (299, 119), (113, 119)), fill="#AA332B")
    draw.line((166, 76, 114, 119), fill="#F4C680", width=2)
    draw.line((225, 76, 297, 119), fill="#F4C680", width=2)
    for x, y in ((175, 79), (205, 78), (150, 90), (233, 89), (128, 100), (258, 99)):
        draw.ellipse((x-3, y-12, x+3, y-6), fill="#34343A")
        draw.polygon(((x-4, y-7), (x+4, y-7), (x+5, y+5), (x-5, y+5)), fill="#34343A")
        draw.line((x-2, y+4, x-2, y+10), fill="#34343A", width=2)
        draw.line((x+2, y+4, x+2, y+10), fill="#34343A", width=2)
    draw.line((0, 111, 132, 111), fill="#453D38", width=2)
    draw.rounded_rectangle((-20, 76, 124, 108), radius=8, fill="#254C43", outline="#183B36", width=2)
    draw.polygon(((107, 79), (124, 81), (135, 95), (135, 105), (111, 105)), fill="#225549")
    draw.line((0, 99, 133, 99), fill="#DBC371", width=3)
    for x in (8, 29, 50, 71, 92, 113):
        draw.polygon(((x, 82), (x+11, 82), (x+14, 91), (x, 91)), fill="#D6DEB8")
    for x in (11, 44, 80, 110):
        draw.ellipse((x, 102, x+13, 114), fill="#263332")
    for x in (52, 328):
        draw.line((x, 16, x, 39), fill="#71554A", width=2)
        draw.polygon(((x, 16), (x+22, 19), (x+19, 27), (x, 23)), fill="#A83229")


def lebanon_scene(draw):
    background = "#164B45"
    ornament = "#559083"
    brass = "#FFD27D"
    shadow = "#B77A29"
    draw.rectangle((0, 0, 383, 119), fill=background)
    for radius in (43, 49, 55):
        draw.ellipse((190-radius, 60-radius, 190+radius, 60+radius), outline=ornament)
    for inset in (10, 26):
        draw.ellipse((135+inset, 5, 245-inset, 115), outline=ornament)
    draw.line((136, 60, 244, 60), fill=ornament)
    draw.ellipse((135, 25, 245, 97), outline=ornament)
    for side in (-1, 1):
        for i in range(7):
            x = 190 + side * (53 + i * (12 - i) // 2)
            y = 102 - i * 11
            draw.ellipse((x-12, y-3, x+12, y+3), fill=ornament)
    draw.arc((110, 2, 271, 110), 24, 156, fill=ornament, width=2)
    draw.line((190, 25, 190, 94), fill=brass, width=6)
    draw.polygon(((161, 97), (172, 90), (209, 90), (220, 97)), fill=shadow)
    draw.line((139, 98, 241, 98), fill=brass, width=3)
    draw.line((132, 45, 248, 45), fill=brass, width=4)
    draw.ellipse((184, 18, 196, 30), fill=brass)
    for x in (144, 236):
        draw.line((x-17, 73, x, 45, x+17, 73), fill=brass, width=2)
        draw.pieslice((x-20, 62, x+20, 84), 0, 180, fill=shadow, outline=brass, width=2)
    for x in (41, 317):
        draw.line((x, 39, x+21, 39), fill=ornament)
        draw.line((x, 59, x+27, 59), fill=ornament)
        draw.line((x, 79, x+21, 79), fill=ornament)


def flood(draw):
    draw.polygon(((9, 33), (23, 12), (37, 33)), fill=TEAL)
    draw.rectangle((14, 30, 32, 45), fill=TEAL)
    draw.rectangle((24, 33, 29, 43), fill=PAPER)
    for y in (38, 47):
        draw.line(((5, y), (15, y-4), (25, y), (35, y-4), (45, y), (51, y-3)), fill=BLUE, width=4)


def boat(draw):
    draw.polygon(((7, 32), (50, 32), (39, 43), (17, 43)), fill=BLUE)
    draw.polygon(((27, 8), (27, 29), (10, 29)), fill=TEAL)
    draw.line((29, 7, 29, 33), fill=INK, width=3)
    draw.arc((6, 39, 49, 55), 20, 160, fill=TEAL, width=3)


def gavel(draw):
    draw.polygon(((17, 10), (32, 6), (38, 26), (23, 30)), fill=RED)
    draw.line((31, 17, 49, 33), fill=INK, width=5)
    draw.rounded_rectangle((7, 39, 40, 46), radius=2, fill=INK)


def parliament(draw):
    draw.polygon(((5, 24), (28, 9), (51, 24)), fill=RED)
    for x in (11, 21, 31, 41):
        draw.rectangle((x, 25, x+4, 40), fill=TEAL)
    draw.rectangle((6, 43, 50, 47), fill=INK)


def embassy(draw):
    draw.rectangle((8, 20, 48, 48), outline=BLUE, width=3)
    for x in (14, 25, 37):
        draw.rectangle((x, 27, x+5, 34), fill=BLUE)
    draw.rectangle((24, 38, 32, 47), fill=BLUE)
    draw.polygon(((31, 7), (47, 8), (46, 16), (31, 15)), fill=RED)
    draw.line((31, 6, 31, 20), fill=INK, width=2)


def church(draw):
    draw.polygon(((5, 31), (23, 17), (41, 31), (41, 48), (5, 48)), fill=TEAL)
    draw.rectangle((36, 22, 48, 48), fill=TEAL)
    draw.line((42, 8, 42, 25), fill=RED, width=3)
    draw.line((36, 14, 48, 14), fill=RED, width=3)
    draw.rounded_rectangle((17, 33, 29, 48), radius=4, fill=PAPER)


def satellite(draw):
    draw.line((10, 39, 45, 14), fill=INK, width=3)
    draw.polygon(((18, 20), (29, 13), (42, 32), (30, 40)), fill=RED)
    draw.polygon(((4, 32), (12, 26), (20, 36), (12, 43)), fill=BLUE)
    draw.polygon(((37, 14), (45, 8), (53, 18), (45, 25)), fill=BLUE)
    draw.arc((19, 36, 48, 51), 20, 100, fill=TEAL, width=2)


def rocket(draw):
    draw.polygon(((27, 5), (36, 20), (36, 37), (21, 37), (21, 20)), fill=BLUE)
    draw.polygon(((21, 25), (12, 42), (21, 40)), fill=TEAL)
    draw.polygon(((36, 25), (45, 42), (36, 40)), fill=TEAL)
    draw.ellipse((25, 20, 32, 27), fill=PAPER)
    draw.polygon(((24, 39), (33, 39), (28, 51)), fill=RED)


def chart(draw):
    draw.line((8, 8, 8, 47, 49, 47), fill=INK, width=3)
    draw.line(((10, 40), (21, 29), (30, 34), (46, 14)), fill=TEAL, width=4)
    draw.polygon(((47, 11), (35, 14), (46, 23)), fill=TEAL)


FEATURES = (
    (1, "UKRAINE", "Kyiv skyline", kyiv_scene, 24, 386, 38),
    (2, "CHINA / NORTH KOREA", "Great Hall and state train", beijing_scene, 424, 284, 34),
    (3, "LEBANON / UNITED NATIONS", "Scales of justice", lebanon_scene, 722, 278, 26),
)
MINIATURES = {
    4: ("Flood", flood),
    8: ("Boat", boat),
    9: ("Gavel", gavel),
    12: ("Parliament", parliament),
    19: ("Embassy", embassy),
    29: ("Church", church),
    38: ("Rocket", rocket),
    39: ("Satellite", satellite),
    42: ("Chart", chart),
}


def masthead(page, stories):
    title = "THE WORLD IN ONE DAY"
    for size in range(79, 49, -1):
        if face("serif", size).getlength(title) <= RIGHT - MARGIN:
            break
    page.label(SIZE // 2, 13, title, size, kind="serif", anchor="mt", width=RIGHT-MARGIN)
    page.draw.rectangle((MARGIN, 76, RIGHT-1, 80), fill=RED)
    page.label(MARGIN, 89, "THURSDAY 3 DECEMBER 2026", 25, kind="bold")
    regions = {story.region for story in stories.values()}
    scenes = len(FEATURES) + len(MINIATURES)
    counts = f"{len(stories)} STORIES  ·  {len(regions)} REGIONS  ·  {scenes} DRAWN SCENES"
    page.label(RIGHT, 94, counts, 16, kind="bold", anchor="rt")
    page.draw.line((MARGIN, 117, RIGHT-1, 117), fill=INK)


def feature_stories(page, stories):
    for number, category, caption, illustration, x, width, size in FEATURES:
        story = stories[number]
        page.label(x, 128, f"{number:02d}   {category}", 13, kind="bold", fill=RED)
        page.label(x+width, 130, REPORT_DATE, 10, kind="bold", anchor="rt")
        headline = wrap(story.headline.upper(), "serif", size, width)
        if len(headline) > 2:
            raise ValueError(f"Feature {number} needs more than two headline lines: {headline}")
        for offset, line in enumerate(headline):
            page.label(x, 148+offset*max(34, size), line, size, kind="serif", width=width)
        brief = wrap(story.brief, "sans", 14, width)
        if len(brief) > 3:
            raise ValueError(f"Feature {number} needs more than three summary lines")
        for offset, line in enumerate(brief):
            page.label(x, 226+16*offset, line, 14, width=width)
        art = Image.new("RGB", (384, 120))
        illustration(ImageDraw.Draw(art))
        page.image.paste(art.resize((width, 86), Image.Resampling.LANCZOS), (x, 274))
        page.label(x, 364, f"{caption}  /  {story.source.upper()}", 11, width=width)
    for x in (416, 714):
        page.draw.line((x, 126, x, 372), fill=RULE)


def draw_map(page):
    left, top, right, bottom = MARGIN, 383, RIGHT, 510
    sea = "#E6EEEE"
    land = "#ADC5B2"
    shore = "#88A89B"
    grid = "#D1E0DF"
    page.draw.rectangle((left, top, right-1, bottom), fill=sea)
    page.draw.line((left, top, right-1, top), fill=TEAL, width=2)
    page.label(left+9, top+7, "WORLD MAP", 14, kind="bold")
    page.label(651, top+8, "MAP KEY  /  NUMBERS MATCH STORY IDs", 10, kind="bold")
    page.draw.line((638, 393, 638, 510), fill="#B5C9C6")

    def project(lon, lat):
        return round(326 + lon * 1.62), round(463 - lat * 0.70)

    for lon in range(-150, 151, 30):
        page.draw.line((project(lon, 81), project(lon, -65)), fill=grid)
    for lat in range(-60, 61, 30):
        page.draw.line((project(-180, lat), project(180, lat)), fill=grid)
    for coastline in CONTINENTS:
        page.draw.polygon([project(lon, lat) for lon, lat in coastline], fill=land, outline=shore)

    dots = []
    radius = 11
    for number, (place, lon, lat, (dx, dy)) in PLACES.items():
        px, py = project(lon, lat)
        x, y = px+dx, py+dy
        page.draw.line((px, py, x, y), fill=RED)
        page.draw.ellipse((px-2, py-2, px+2, py+2), fill=RED)
        dots.append((number, x, y))
        col, row = divmod(number-1, 7)
        legend_x = 651 + col*174
        legend_y = 410 + row*14
        page.label(legend_x, legend_y, f"{number:02d}", 10, kind="number", fill=RED)
        page.label(legend_x+23, legend_y, place, 12, width=149)
    for (number, x, y), (other, other_x, other_y) in combinations(dots, 2):
        if hypot(x-other_x, y-other_y) <= 2*radius:
            raise ValueError(f"Map markers {number:02d} and {other:02d} overlap")
    for number, x, y in dots:
        page.draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill=RED, outline=PAPER, width=1)
        page.label(x, y-4, f"{number:02d}", 12, kind="number", fill="#FFFFFF", anchor="mt")
    page.draw.line((left, bottom, right-1, bottom), fill=RULE)


def story_row(page, story, x, y, width):
    number = story.number
    source = f"{story.source.upper()} · {REPORT_DATE}"
    scene = MINIATURES.get(number)
    text_width = width - 21
    if scene:
        caption, illustration = scene
        tile = Image.new("RGB", (56, 56), PAPER)
        illustration(ImageDraw.Draw(tile))
        page.image.paste(tile.resize((24, 24), Image.Resampling.LANCZOS), (x+width-24, y-2))
        page.label(x+width, y+25, caption, 10, fill=MUTED, anchor="rt")
        text_width -= 26

    page.label(x, y+1, f"{number:02d}", 10, kind="number", fill=RED)
    page.label(x+20, y, story.headline, 13, kind="bold", width=text_width)
    page.label(x+20, y+14, story.brief, 11, width=text_width)
    page.label(x+20, y+25, source, 10, kind="bold", fill=MUTED, width=text_width)


def story_grid(page, stories):
    featured = {number for number, *_ in FEATURES}
    for column_index, sections in enumerate(COLUMNS):
        x = MARGIN + 197*column_index
        width = 188
        y = 519
        rows = [
            [story for _, story in sorted(stories.items())
             if story.section == section and story.number not in featured]
            for section in sections
        ]
        count = sum(map(len, rows))
        if not count:
            raise ValueError("The story grid has an empty column")
        step = (371 - len(sections)*21) // count
        if step < 32:
            raise ValueError(f"The story grid cannot fit {count} briefs in column {column_index+1}")
        if column_index:
            page.draw.line((x-5, 520, x-5, 885), fill=RULE)
        for section, section_stories in zip(sections, rows):
            page.draw.rectangle((x, y, x+width, y+16), fill="#E8E2D1")
            page.draw.rectangle((x, y, x+2, y+16), fill=TEAL)
            page.label(x+7, y+4, section.upper(), 12, kind="bold", width=width-10)
            y += 21
            for story in section_stories:
                story_row(page, story, x, y, width)
                y += step


def timeline(page, events):
    top = 894
    panel = "#EBE6D7"
    page.draw.rectangle((MARGIN, top, RIGHT-1, 984), fill=panel)
    page.draw.line((MARGIN, top, RIGHT-1, top), fill=INK, width=2)
    page.label(MARGIN+8, top+9, f"{REPORT_DATE} / UTC", 16, kind="bold")
    page.label(MARGIN+8, top+28, "DAY’S SCHEDULE", 10, kind="bold")
    x0, x24, axis_y = 173, 980, 911
    page.draw.line((x0, axis_y, x24, axis_y), fill="#897D68", width=1)
    for hour in range(0, 25, 6):
        x = round(x0+(x24-x0)*hour/24)
        page.draw.line((x, axis_y-3, x, axis_y+3), fill=INK)
        page.label(x, axis_y+7, f"{hour:02d}:00", 10, kind="bold", anchor="mt")
    for utc, count in Counter(event.utc for event in events if event.utc is not None).items():
        minutes = utc.hour*60 + utc.minute
        x = round(x0+(x24-x0)*minutes/1440)
        if count > 1:
            page.draw.ellipse((x-5, axis_y-5, x+5, axis_y+5), fill=panel, outline=RED)
        page.draw.ellipse((x-3, axis_y-3, x+3, axis_y+3), fill=RED)
    column_width = (RIGHT-MARGIN) // len(events)
    for column, event in enumerate(events):
        x = MARGIN + column*column_width
        y = 944
        page.draw.line((x+8, y-4, x+column_width-9, y-4), fill=RULE)
        clock = event.utc.strftime("%H:%M") if event.utc else "ALL DAY LOCAL"
        page.label(x+8, y, clock, 12, kind="bold", fill=RED)
        page.label(x+8, y+16, event.label, 11, width=column_width-12)


def footer(page):
    page.label(MARGIN, 993, "Reuters · AP · OHCHR · Ukrinform · SBS · Xinhua · DVB · BNPB · ESA and others", 10)
    page.label(RIGHT, 993, "Drawn scenes are original illustrations", 10, anchor="rt")
    page.label(MARGIN, 1007, "3 December 2026 edition · Full source dates in CONTENT.md", 10)
    page.draw.line((MARGIN, 1020, RIGHT-1, 1020), fill=RED)


def render(stories, events):
    page = Page()
    masthead(page, stories)
    feature_stories(page, stories)
    draw_map(page)
    story_grid(page, stories)
    timeline(page, events)
    footer(page)
    page.check_text_overlap()
    return page.image


if __name__ == "__main__":
    edition = render(*read_content(ROOT / "CONTENT.md"))
    # Preserve the masthead, copy and accent colors in the compact PNG palette.
    accents = [ImageColor.getrgb(color) for color in (PAPER, INK, RED, BLUE, TEAL, GOLD, RULE)]
    palette = edition.quantize(colors=256-len(accents), method=Image.Quantize.MEDIANCUT)
    palette.putpalette([channel for rgb in accents for channel in rgb] + palette.getpalette())
    edition.quantize(palette=palette, dither=Image.Dither.NONE).save(ROOT / "entry.png", optimize=True)
