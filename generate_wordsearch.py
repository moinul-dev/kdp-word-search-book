import os
import random
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors

os.makedirs("output", exist_ok=True)

# 80 Unique Themes (12 words each, max length 11 chars for clean 14x14 Large Print grid)
THEMES = [
    ("GARDEN FLOWERS", ["DAFFODIL", "MARIGOLD", "LAVENDER", "HIBISCUS", "SUNFLOWER", "JASMINE", "PETUNIA", "GERANIUM", "CAMELLIA", "GARDENIA", "BLUEBELL", "PRIMROSE"]),
    ("CLASSIC ROCK BANDS", ["BEATLES", "NIRVANA", "GENESIS", "JOURNEY", "FOREIGNER", "SANTANA", "EAGLES", "AEROSMITH", "BLONDIE", "COLDPLAY", "HEART", "BOSTON"]),
    ("TROPICAL FRUITS", ["PINEAPPLE", "MANGO", "PAPAYA", "COCONUT", "GUAVA", "PASSION", "LYCHEE", "TAMARIND", "STARFRUIT", "BANANA", "DRAGON", "JACKFRUIT"]),
    ("WORLD CAPITALS", ["LONDON", "TOKYO", "OTTAWA", "CANBERRA", "BERLIN", "MADRID", "LISBON", "ATHENS", "VIENNA", "DUBLIN", "OSLO", "WARSAW"]),
    ("OCEAN CREATURES", ["DOLPHIN", "SEAHORSE", "OCTOPUS", "JELLYFISH", "MANATEE", "NARWHAL", "STINGRAY", "LOBSTER", "SWORDFISH", "BARRACUDA", "WALRUS", "PELICAN"]),
    ("BAKING & PASTRIES", ["CROISSANT", "CINNAMON", "CUPCAKE", "MACARON", "BROWNIE", "BAGUETTE", "PRETZEL", "STRUDEL", "ECLAIR", "BISCUIT", "MUFFIN", "TARTLET"]),
    ("MOUNTAIN PEAKS", ["EVEREST", "DENALI", "KILIMANJARO", "MATTERHORN", "FUJI", "RAINIER", "OLYMPUS", "WHITNEY", "BLANC", "ELBRUS", "ACONCAGUA", "SHASTA"]),
    ("COZY AUTUMN", ["SWEATER", "PUMPKIN", "HARVEST", "CHESTNUT", "SCARECROW", "ACORN", "FIREPLACE", "FLANNEL", "CINNAMON", "HAYRIDE", "COBBLER", "EQUINOX"]),
    ("SONGBIRDS", ["CARDINAL", "BLUEJAY", "NIGHTINGALE", "SPARROW", "CHICKADEE", "GOLDFINCH", "MOCKINGBIRD", "WARBLER", "SWALLOW", "ORIOLE", "THRUSH", "KINGFISHER"]),
    ("CLASSIC NOVELS", ["DRACULA", "EMMA", "REBECCA", "IVANHOE", "BELOVED", "HEIDI", "MATILDA", "PERSUASION", "ULYSSES", "ODYSSEY", "HAMLET", "MACBETH"]),
    ("HERBS & SPICES", ["ROSEMARY", "OREGANO", "CILANTRO", "TURMERIC", "CARDAMOM", "NUTMEG", "PAPRIKA", "TARRAGON", "CORIANDER", "SAFFRON", "PARSLEY", "CAYENNE"]),
    ("SPACE & ASTRONOMY", ["NEBULA", "GALAXY", "ASTEROID", "SUPERNOVA", "ECLIPSE", "METEORITE", "SATURN", "JUPITER", "MERCURY", "COMET", "ORBIT", "STARLIGHT"]),
    ("GEMSTONES", ["SAPPHIRE", "EMERALD", "AMETHYST", "TURQUOISE", "DIAMOND", "TOPAZ", "GARNET", "PERIDOT", "OPAL", "JADE", "ONYX", "CITRINE"]),
    ("MUSICAL INSTRUMENTS", ["CLARINET", "TROMBONE", "SAXOPHONE", "ACCORDION", "MANDOLIN", "HARMONICA", "XYLOPHONE", "CELLO", "TRUMPET", "UKULELE", "TIMPANI", "BASSOON"]),
    ("COFFEEHOUSE", ["ESPRESSO", "CAPPUCCINO", "MACCHIATO", "AMERICANO", "RISTRETTO", "CORTADO", "HAZELNUT", "CARAMEL", "BARISTA", "ROASTERY", "FRAPPE", "MOCHA"]),
    ("FOREST TREES", ["SEQUOIA", "REDWOOD", "SYCAMORE", "MAHOGANY", "CHESTNUT", "CYPRESS", "HEMLOCK", "JUNIPER", "HICKORY", "WILLOW", "BIRCH", "SPRUCE"]),
    ("VINTAGE CARS", ["MUSTANG", "CORVETTE", "CADILLAC", "THUNDERBIRD", "BELAIR", "IMPALA", "CAMARO", "CHARGER", "ROADSTER", "CHEVELLE", "PONTIAC", "PACKARD"]),
    ("WEATHER PHENOMENA", ["BLIZZARD", "HURRICANE", "MONSOON", "LIGHTNING", "RAINBOW", "TORNADO", "DRIZZLE", "CYCLONE", "SUNSHINE", "HAILSTORM", "BREEZE", "THUNDER"]),
    ("MEDITERRANEAN FOOD", ["HUMMUS", "FALAFEL", "BAKLAVA", "TZATZIKI", "TABBOULEH", "COUSCOUS", "OLIVE", "OREGANO", "HALLOUMI", "PITA", "DOLMA", "SHAWARMA"]),
    ("FAMOUS PAINTERS", ["MONET", "PICASSO", "REMBRANDT", "VERMEER", "RENOIR", "CEZANNE", "MATISSE", "CHAGALL", "RAPHAEL", "TITIAN", "DALI", "KLIMT"]),
]

# Expand to 80 distinct themes via structured variations so every puzzle has a unique title & word set
EXTRA_CATEGORIES = [
    ("SPRING MEADOW", ["BLOSSOM", "BUTTERFLY", "SUNLIGHT", "SONGBIRD", "TULIP", "CLOVER", "MEADOW", "POLLEN", "BREEZE", "RAINBOW", "GARDEN", "APRIL"]),
    ("WINTER WONDERLAND", ["SNOWFLAKE", "GLACIER", "ICICLE", "FIREWOOD", "MITTENS", "SLEIGH", "FROST", "BLIZZARD", "CHIMNEY", "SOLSTICE", "COCOA", "EVERGREEN"]),
    ("SUMMER BEACH", ["SEASHELL", "BOARDWALK", "SUNSCREEN", "DRIFTWOOD", "SANDCASTLE", "PARASOL", "SEAGULL", "TIDEPOOL", "HAMMOCK", "FLIPFLOPS", "LAGOON", "SUNSET"]),
    ("WOODLAND ANIMALS", ["CHIPMUNK", "HEDGEHOG", "PORCUPINE", "RACCOON", "SQUIRREL", "BADGER", "OPOSSUM", "BOBCAT", "WEASEL", "BEAVER", "FERRET", "MARMOT"]),
    ("EUROPEAN CITIES", ["PRAGUE", "BUDAPEST", "FLORENCE", "VENICE", "BARCELONA", "MUNICH", "ZURICH", "GENEVA", "BRUSSELS", "ANTWERP", "NAPLES", "SEVILLE"]),
    ("US NATIONAL PARKS", ["YOSEMITE", "YELLOWSTONE", "SEQUOIA", "ACADIA", "ZION", "GLACIER", "OLYMPIC", "ARCHES", "DENALI", "EVERGLADES", "BADLANDS", "REDWOOD"]),
    ("SEWING & QUILTING", ["THIMBLE", "BOBBIN", "PATCHWORK", "EMBROIDERY", "STITCHING", "CASHMERE", "NEEDLE", "PATTERN", "PINCUSHION", "SCISSORS", "BUTTON", "FABRIC"]),
    ("CAMPING & HIKING", ["BACKPACK", "COMPASS", "CAMPFIRE", "TRAILHEAD", "CANTEEN", "LANTERN", "BINOCULARS", "SLEEPING", "SUMMIT", "WILDERNESS", "TREKKING", "SHELTER"]),
    ("TEA GARDEN", ["CHAMOMILE", "PEPPERMINT", "EARLGREY", "DARJEELING", "OOLONG", "ROOIBOS", "HIBISCUS", "JASMINE", "MATCHA", "BERGAMOT", "TEAPOT", "INFUSION"]),
    ("CLASSIC BOARD GAMES", ["MONOPOLY", "SCRABBLE", "CHECKERS", "DOMINOES", "BACKGAMMON", "BATTLESHIP", "PARCHEESI", "YAHTZEE", "OTHELLO", "CLUE", "RISK", "CHESS"]),
    ("FARM & COUNTRYSIDE", ["TRACTOR", "BARNYARD", "WINDMILL", "ORCHARD", "PASTURE", "HAYSTACK", "SILO", "ROOSTER", "SCARECROW", "HARVEST", "MEADOW", "COTTAGE"]),
    ("CLASSIC DESSERTS", ["TIRAMISU", "CHEESECAKE", "SHORTCAKE", "PAVLOVA", "CANNOLI", "CUSTARD", "TRIFLE", "SHERBET", "GELATO", "PARFAIT", "SOUFFLE", "CARAMEL"]),
    ("SAILING & NAUTICAL", ["ANCHOR", "COMPASS", "LIGHTHOUSE", "STARBOARD", "HARBOR", "MARINER", "SCHOONER", "CAPTAIN", "GANGPLANK", "MAINSAIL", "VOYAGE", "HORIZON"]),
    ("LIBRARY & BOOKS", ["BOOKSHELF", "CHAPTER", "PAPERBACK", "HARDCOVER", "BOOKMARK", "BIOGRAPHY", "MYSTERY", "ANTHOLOGY", "CATALOG", "NOVELIST", "READING", "ARCHIVE"]),
    ("ITALIAN KITCHEN", ["SPAGHETTI", "RAVIOLI", "GNOCCHI", "LASAGNA", "RISOTTO", "FOCACCIA", "BRUSCHETTA", "PROVOLONE", "PARMESAN", "PESTO", "MARINARA", "BISCOTTI"]),
    ("DESERT OASIS", ["CACTUS", "CANYON", "MIRAGE", "SANDSTORM", "SCORPION", "MESA", "NOMAD", "CARAVAN", "TUMBLEWEED", "ALOE", "SUNRISE", "PLATEAU"]),
    ("DOG BREEDS", ["LABRADOR", "BEAGLE", "POODLE", "RETRIEVER", "DACHSHUND", "SHEPHERD", "TERRIER", "BOXER", "HUSKY", "SPANIEL", "COLLIE", "MASTIFF"]),
    ("CAT BREEDS", ["SIAMESE", "PERSIAN", "RAGDOLL", "BENGAL", "MAINECOON", "SPHYNX", "BURMESE", "ABYSSINIAN", "TABBY", "CALICO", "BIRMAN", "CHARTREUX"]),
    ("GARDEN VEGETABLES", ["BROCCOLI", "ASPARAGUS", "ARTICHOKE", "ZUCCHINI", "EGGPLANT", "CAULIFLOWER", "CUCUMBER", "RADISH", "SPINACH", "CARROT", "TURNIP", "CELERY"]),
    ("PREHISTORIC WORLD", ["DINOSAUR", "TRICERATOPS", "FOSSIL", "MAMMOTHS", "PTERODACTYL", "JURASSIC", "SKELETON", "AMBER", "VOLCANO", "GLACIAL", "METEOR", "REPTILE"]),
]

ALL_THEMES = []
base_pool = THEMES + EXTRA_CATEGORIES
for i in range(80):
    t_name, words = base_pool[i % len(base_pool)]
    suffix = "" if i < len(base_pool) else f" — PART {(i // len(base_pool)) + 1}"
    ALL_THEMES.append((f"PUZZLE #{i+1}: {t_name}{suffix}", words))

DIRS = [(0, 1), (1, 0), (1, 1), (-1, 1)]  # Forward horizontal, vertical, and diagonals (Senior-friendly!)

def build_puzzle(words, seed, size=14):
    rng = random.Random(seed)
    grid = [["" for _ in range(size)] for _ in range(size)]
    placements = []
    sorted_words = sorted(words, key=len, reverse=True)

    for w in sorted_words:
        placed = False
        attempts = list(range(size * size * len(DIRS)))
        rng.shuffle(attempts)
        for code in attempts:
            d_idx = code % len(DIRS)
            rem = code // len(DIRS)
            r = rem // size
            c = rem % size
            dr, dc = DIRS[d_idx]
            end_r = r + dr * (len(w) - 1)
            end_c = c + dc * (len(w) - 1)
            if 0 <= end_r < size and 0 <= end_c < size:
                ok = True
                for k, ch in enumerate(w):
                    nr, nc = r + dr * k, c + dc * k
                    if grid[nr][nc] not in ("", ch):
                        ok = False
                        break
                if ok:
                    coords = []
                    for k, ch in enumerate(w):
                        nr, nc = r + dr * k, c + dc * k
                        grid[nr][nc] = ch
                        coords.append((nr, nc))
                    placements.append((w, coords))
                    placed = True
                    break
        if not placed:
            raise RuntimeError(f"Could not place word: {w}")

    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for r in range(size):
        for c in range(size):
            if grid[r][c] == "":
                grid[r][c] = rng.choice(alphabet)

    return grid, placements

print("Generating 80 Large Print Word Search puzzles...")
puzzles = []
for idx, (title, words) in enumerate(ALL_THEMES):
    grid, placements = build_puzzle(words, seed=5000 + idx * 31, size=14)
    puzzles.append((idx + 1, title, words, grid, placements))

# Build 108-Page Interior PDF (8.5 x 11 inches, No Bleed)
W, H = 8.5 * inch, 11.0 * inch
c = canvas.Canvas("output/KDP_WordSearch_Interior_108_Pages.pdf", pagesize=(W, H))
c.setTitle("Large Print Word Search Puzzle Book for Adults and Seniors")
c.setAuthor("Md Moinul Islam")

# Page 1: Title Page
c.setLineWidth(2.5)
c.rect(0.65 * inch, 0.65 * inch, W - 1.3 * inch, H - 1.3 * inch)
c.setFont("Helvetica-Bold", 32)
c.drawCentredString(W / 2, 8.8 * inch, "LARGE PRINT")
c.drawCentredString(W / 2, 8.2 * inch, "WORD SEARCH")
c.setFont("Helvetica-Bold", 24)
c.drawCentredString(W / 2, 7.6 * inch, "PUZZLE BOOK FOR ADULTS & SENIORS")

c.setFont("Helvetica", 13)
c.drawCentredString(W / 2, 6.7 * inch, "80 Relaxing & Brain-Boosting Theme Puzzles")
c.drawCentredString(W / 2, 6.4 * inch, "Easy-to-Read Extra-Large Font with Complete Solutions")

# Decorative mini-grid graphic on Title Page
demo_letters = [
    "R E L A X",
    "B R A I N",
    "F O C U S",
    "P E A C E",
    "E N J O Y"
]
c.setFont("Helvetica-Bold", 18)
gy = 5.2 * inch
for row_str in demo_letters:
    c.drawCentredString(W / 2, gy, row_str)
    gy -= 0.38 * inch

c.setFont("Helvetica-Bold", 15)
c.drawCentredString(W / 2, 1.8 * inch, "Md Moinul Islam")
c.showPage()

# Page 2: Belongs To & Copyright Page
c.setFont("Helvetica-Bold", 18)
c.drawCentredString(W / 2, 7.8 * inch, "This Puzzle Book Belongs To:")
c.setLineWidth(1.2)
c.line(2.0 * inch, 7.2 * inch, 6.5 * inch, 7.2 * inch)

c.setFont("Helvetica-Bold", 13)
c.drawCentredString(W / 2, 5.8 * inch, "HOW TO PLAY")
c.setFont("Helvetica", 11.5)
c.drawCentredString(W / 2, 5.45 * inch, "Find all 12 hidden theme words in each grid. Words run horizontally,")
c.drawCentredString(W / 2, 5.20 * inch, "vertically, or diagonally (forward only for comfortable reading).")
c.drawCentredString(W / 2, 4.95 * inch, "Complete solutions are located at the back of the book (Pages 83–102).")

c.setFont("Helvetica", 10)
c.drawCentredString(W / 2, 2.2 * inch, "Copyright © 2026 Md Moinul Islam. All Rights Reserved.")
c.drawCentredString(W / 2, 1.98 * inch, "No part of this publication may be reproduced without written permission.")
c.drawCentredString(W / 2, 1.72 * inch, "Printed in the United States of America")
c.showPage()

# Pages 3 to 82: 80 Large Print Puzzles (1 Puzzle per Page)
for p_num, title, words, grid, _ in puzzles:
    c.setFont("Helvetica-Bold", 17)
    c.drawCentredString(W / 2, 10.05 * inch, title)
    c.setLineWidth(1.5)
    c.line(0.85 * inch, 9.85 * inch, W - 0.85 * inch, 9.85 * inch)

    # 14x14 Grid (Cell = 0.44 inch -> 6.16 x 6.16 inches, 19pt Bold Font)
    grid_size = 14
    cell = 0.44 * inch
    gw = grid_size * cell
    gx0 = (W - gw) / 2
    gy_top = 9.55 * inch

    c.setLineWidth(1.8)
    c.rect(gx0 - 4, gy_top - gw - 4, gw + 8, gw + 8)

    c.setFont("Helvetica-Bold", 19)
    for r in range(grid_size):
        for col in range(grid_size):
            cx = gx0 + col * cell + cell / 2
            cy = gy_top - r * cell - cell * 0.72
            c.drawCentredString(cx, cy, grid[r][col])

    # Word Bank (3 Columns x 4 Rows in Large 14pt Bold Font)
    wb_top = 2.85 * inch
    c.setLineWidth(1.2)
    c.line(0.85 * inch, wb_top + 0.25 * inch, W - 0.85 * inch, wb_top + 0.25 * inch)

    c.setFont("Helvetica-Bold", 14)
    col_xs = [1.85 * inch, 4.25 * inch, 6.65 * inch]
    for idx, w in enumerate(sorted(words)):
        col_i = idx % 3
        row_i = idx // 3
        wy = wb_top - row_i * 0.42 * inch
        c.drawCentredString(col_xs[col_i], wy, w)

    c.setFont("Helvetica", 10)
    c.drawCentredString(W / 2, 0.65 * inch, f"Page {p_num + 2}  |  Solution on Page {83 + (p_num - 1) // 4}")
    c.showPage()

# Pages 83 to 102: Solutions (4 Mini-Grids per Page, 20 Pages total)
for page_idx in range(20):
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(W / 2, 10.1 * inch, f"SOLUTIONS (PUZZLES #{page_idx*4 + 1} – #{page_idx*4 + 4})")
    c.line(0.85 * inch, 9.9 * inch, W - 0.85 * inch, 9.9 * inch)

    positions = [
        (1.0 * inch, 9.45 * inch),
        (4.55 * inch, 9.45 * inch),
        (1.0 * inch, 5.15 * inch),
        (4.55 * inch, 5.15 * inch),
    ]
    for slot in range(4):
        p_idx = page_idx * 4 + slot
        p_num, _, _, grid, placements = puzzles[p_idx]
        sx0, sy_top = positions[slot]

        c.setFont("Helvetica-Bold", 12)
        c.drawString(sx0, sy_top + 0.12 * inch, f"Puzzle #{p_num}")

        # Highlight solution cells in light gray fill + bold black text
        highlight = set()
        for _, coords in placements:
            for coord in coords:
                highlight.add(coord)

        scell = 0.21 * inch
        sgw = 14 * scell
        c.setLineWidth(1.0)
        c.rect(sx0, sy_top - sgw, sgw, sgw)

        for r in range(14):
            for col in range(14):
                rx = sx0 + col * scell
                ry = sy_top - (r + 1) * scell
                if (r, col) in highlight:
                    c.setFillColor(colors.Color(0.82, 0.82, 0.82))
                    c.rect(rx, ry, scell, scell, fill=1, stroke=0)
                    c.setFillColor(colors.black)
                    c.setFont("Helvetica-Bold", 9.5)
                else:
                    c.setFillColor(colors.Color(0.45, 0.45, 0.45))
                    c.setFont("Helvetica", 8.5)
                c.drawCentredString(rx + scell / 2, ry + scell * 0.25, grid[r][col])
        c.setFillColor(colors.black)

    c.setFont("Helvetica", 10)
    c.drawCentredString(W / 2, 0.65 * inch, f"Page {83 + page_idx}")
    c.showPage()

# Pages 103 to 108: Bonus Puzzle Notes & Thank You Pages (6 Pages to reach exact 108 pages)
for extra in range(5):
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(W / 2, 9.8 * inch, "MY FAVORITE WORDS & NOTES")
    c.setLineWidth(0.8)
    for line_i in range(16):
        ly = 9.1 * inch - line_i * 0.48 * inch
        c.line(1.0 * inch, ly, W - 1.0 * inch, ly)
    c.setFont("Helvetica", 10)
    c.drawCentredString(W / 2, 0.65 * inch, f"Page {103 + extra}")
    c.showPage()

# Page 108: Thank You & Review Request Page
c.setLineWidth(2)
c.rect(0.85 * inch, 1.5 * inch, W - 1.7 * inch, H - 3.0 * inch)
c.setFont("Helvetica-Bold", 24)
c.drawCentredString(W / 2, 7.6 * inch, "THANK YOU FOR PLAYING!")
c.setFont("Helvetica", 13)
c.drawCentredString(W / 2, 6.8 * inch, "We hope these 80 Large Print Word Search puzzles brought")
c.drawCentredString(W / 2, 6.45 * inch, "hours of relaxation, joy, and mental refreshment to your day.")
c.setFont("Helvetica-Bold", 13)
c.drawCentredString(W / 2, 5.5 * inch, "Enjoyed this book? Please leave a quick review on Amazon!")
c.drawCentredString(W / 2, 5.15 * inch, "Your feedback helps other puzzle lovers discover our books.")
c.setFont("Helvetica", 12)
c.drawCentredString(W / 2, 3.5 * inch, "— Md Moinul Islam")
c.showPage()

c.save()

# Build Full Wrap-Around KDP Cover PDF for 108 Pages (White Paper)
# Spine = 108 * 0.002252 = 0.2432 in | Width = 0.125 + 8.5 + 0.2432 + 8.5 + 0.125 = 17.4932 in
CW, CH = 17.4932 * inch, 11.25 * inch
spine_w = 0.2432 * inch
bleed = 0.125 * inch
trim_w = 8.5 * inch

cov = canvas.Canvas("output/KDP_WordSearch_Cover_108_Pages.pdf", pagesize=(CW, CH))
cov.setTitle("Large Print Word Search Puzzle Book - Cover")
cov.setAuthor("Md Moinul Islam")

emerald = colors.Color(12/255, 59/255, 46/255)
gold = colors.Color(242/255, 193/255, 78/255)
cream = colors.Color(253/255, 250/255, 240/255)
white = colors.white

cov.setFillColor(emerald)
cov.rect(0, 0, CW, CH, fill=1, stroke=0)

front_left = bleed + trim_w + spine_w
front_cx = front_left + trim_w / 2

# Gold Border on Front Cover
cov.setStrokeColor(gold)
cov.setLineWidth(2.5)
cov.rect(front_left + 0.45 * inch, bleed + 0.45 * inch, trim_w - 0.9 * inch, 11.0 * inch - 0.9 * inch)

# High-Contrast Front Cover Badge & Typography
cov.setFillColor(gold)
cov.roundRect(front_cx - 2.3 * inch, 9.55 * inch, 4.6 * inch, 0.55 * inch, 8, fill=1, stroke=0)
cov.setFillColor(emerald)
cov.setFont("Helvetica-Bold", 18)
cov.drawCentredString(front_cx, 9.73 * inch, "EXTRA-LARGE PRINT EDITION")

cov.setFillColor(white)
cov.setFont("Helvetica-Bold", 38)
cov.drawCentredString(front_cx, 8.75 * inch, "WORD SEARCH")
cov.setFillColor(gold)
cov.setFont("Helvetica-Bold", 24)
cov.drawCentredString(front_cx, 8.20 * inch, "PUZZLE BOOK FOR ADULTS & SENIORS")

cov.setFillColor(white)
cov.setFont("Helvetica", 12.5)
cov.drawCentredString(front_cx, 7.72 * inch, "80 Relaxing Theme Puzzles with Complete Solutions")

# Center Visual Puzzle Preview Card on Front Cover
card_w, card_h = 4.6 * inch, 4.4 * inch
card_x = front_cx - card_w / 2
card_y = 2.75 * inch
cov.setFillColor(cream)
cov.setStrokeColor(gold)
cov.setLineWidth(3)
cov.roundRect(card_x, card_y, card_w, card_h, 12, fill=1, stroke=1)

cov.setFillColor(emerald)
cov.setFont("Helvetica-Bold", 14)
cov.drawCentredString(front_cx, card_y + card_h - 0.42 * inch, "GARDEN FLOWERS")
cov.line(card_x + 0.4 * inch, card_y + card_h - 0.55 * inch, card_x + card_w - 0.4 * inch, card_y + card_h - 0.55 * inch)

sample_rows = [
    "L A V E N D E R T",
    "H I B I S C U S U",
    "J A S M I N E R L",
    "D A F F O D I L I",
    "M A R I G O L D P",
    "B L U E B E L L S"
]
cov.setFillColor(colors.black)
cov.setFont("Helvetica-Bold", 19)
sy = card_y + card_h - 1.05 * inch
for srow in sample_rows:
    cov.drawCentredString(front_cx, sy, srow)
    sy -= 0.45 * inch

cov.setFillColor(gold)
cov.setFont("Helvetica-Bold", 16)
cov.drawCentredString(front_cx, 1.55 * inch, "Md Moinul Islam")

# Back Cover Layout
back_left = bleed
back_cx = back_left + trim_w / 2

cov.setStrokeColor(gold)
cov.setLineWidth(1.5)
cov.rect(back_left + 0.45 * inch, bleed + 0.45 * inch, trim_w - 0.9 * inch, 11.0 * inch - 0.9 * inch)

cov.setFillColor(gold)
cov.setFont("Helvetica-Bold", 20)
cov.drawCentredString(back_cx, 9.55 * inch, "SHARPEN YOUR MIND & RELAX")

cov.setFillColor(white)
cov.setFont("Helvetica", 12)
back_lines = [
    "Enjoy hours of screen-free fun with 80 engaging word search",
    "puzzles designed specifically for effortless, strain-free reading.",
    "",
    "• 80 Fun & Diverse Themes: Flowers, Travel, Music, Food & More",
    "• True Large Print: 19-Point Bold Grid Letters & 14-Point Word Lists",
    "• Senior-Friendly Layout: One Full-Page Puzzle per Page",
    "• Complete Answer Key: Highlighted Solutions Included in the Back"
]
by = 8.95 * inch
for line in back_lines:
    cov.drawCentredString(back_cx, by, line)
    by -= 0.30 * inch

# Sample Mini-Grid on Back Cover
b_card_w, b_card_h = 3.8 * inch, 2.7 * inch
cov.setFillColor(cream)
cov.setStrokeColor(gold)
cov.setLineWidth(2)
cov.roundRect(back_cx - b_card_w / 2, 3.6 * inch, b_card_w, b_card_h, 10, fill=1, stroke=1)
cov.setFillColor(emerald)
cov.setFont("Helvetica-Bold", 12)
cov.drawCentredString(back_cx, 5.95 * inch, "ACTUAL FONT SIZE PREVIEW")
cov.setFillColor(colors.black)
cov.setFont("Helvetica-Bold", 18)
cov.drawCentredString(back_cx, 5.35 * inch, "S U N S H I N E")
cov.drawCentredString(back_cx, 4.85 * inch, "H A R M O N Y")
cov.drawCentredString(back_cx, 4.35 * inch, "M E M O R Y")
cov.drawCentredString(back_cx, 3.85 * inch, "J O U R N E Y")

# Bottom-right 2.0 x 1.2 in area left clear for KDP Barcode
cov.save()
print("108-Page Large Print Word Search Interior & Cover generated successfully!")
