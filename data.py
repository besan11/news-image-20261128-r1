# news-image-20261128 r1 — story data (all facts first reported Sat 28 Nov 2026).
# Sources verified live 29 Nov 2026 (OneTurn day page + BBC, Reuters, AP,
# Guardian, Al Jazeera, CEC Taiwan, France 24) — see NOTES.md for the full list.
# Numbers are spelled out where a vision reader can merge them with
# neighbouring text ("65 OF 130" style). Trio = live consensus:
# Kunar blast leads every wire roundup; Taiwan + Victoria are the day's
# two big elections. Gemini's trio reply was HALLUCINATED (invented a
# Japan quake, a COP31 deal, a Sahel battle — none happened 28 Nov),
# so the trio rests on live wire roundups + the live top-5 covers, not
# on model recall. GLM trio check could not run: CanTrustAI 429
# (daily free limit) and Z.ai 429 (code 1305 overload) at build time.

TRIO = [
    {
        "n": 1, "city": "ASADABAD",
        "headline": "Blast beside school kills 10",
        "deck": "Depot blast hurts 110, most children",
        "number": "10 KILLED", "number_label": "110 HURT, MOST OF THEM PUPILS",
        "pill": "REPORTED", "scene": "school",
        "region": "S. ASIA", "field": "DISASTER",
        "source": "BBC / NPR / CBC",
    },
    {
        "n": 2, "city": "TAIPEI",
        "headline": "Taiwan votes as China sends warplanes",
        "deck": "KMT 11, DPP 10; nuclear vote passes",
        "number": "KMT 11 · DPP 10", "number_label": "MAYORAL SEATS OF 22",
        "pill": "OFFICIAL", "scene": "ballot",
        "region": "E. ASIA", "field": "ELECTION",
        "source": "Taiwan CEC / Guardian",
    },
    {
        "n": 3, "city": "MELBOURNE",
        "headline": "Labor loses Victoria after 12 years",
        "deck": "Wilson, 36, first woman to win premiership",
        "number": "12 YEARS", "number_label": "OF LABOR RULE ENDS",
        "pill": "OFFICIAL", "scene": "parliament",
        "region": "OCEANIA", "field": "ELECTION",
        "source": "Guardian / ABC Australia",
    },
]

ROWS = [
    {
        "n": 4, "city": "KYIV",
        "headline": "Russia claims 1,246 drones downed",
        "deck": "Claim unverified; truce offered",
        "number": "1,246", "number_label": "DRONES CLAIMED DOWNED",
        "pill": "CLAIM", "scene": "drones",
        "region": "E. EUROPE", "field": "WAR",
        "source": "Straits Times / SCMP",
    },
    {
        "n": 5, "city": "RIYADH",
        "headline": "Missile down over Riyadh",
        "deck": "Missile down; Sanaa hit in reply",
        "number": "15", "number_label": "WOUNDED IN SANAA STRIKES",
        "pill": "REPORTED", "scene": "missile",
        "region": "M. EAST", "field": "WAR",
        "source": "Africanews / Middle East Eye",
    },
    {
        "n": 6, "city": "GAZA CITY",
        "headline": "Two MSF staff killed in Gaza",
        "deck": "Army confirms it; WHO condemns",
        "number": "2 KILLED", "number_label": "MSF DEATH TOLL NOW 17",
        "pill": "OFFICIAL", "scene": "cross",
        "region": "M. EAST", "field": "WAR",
        "source": "France 24 / BBC",
    },
    {
        "n": 7, "city": "MYANMAR",
        "headline": "Wedding strike kills about 20",
        "deck": "Witnesses blame the army",
        "number": "ABOUT 20", "number_label": "KILLED AT WEDDING VENUE",
        "pill": "REPORTED", "scene": "wedding",
        "region": "SE ASIA", "field": "WAR",
        "source": "Al Jazeera / SCMP",
    },
    {
        "n": 8, "city": "BERLIN",
        "headline": "Germany's biggest defence push",
        "deck": "Largest since the Cold War",
        "number": "LARGEST", "number_label": "DEFENCE SPENDING SINCE COLD WAR",
        "pill": "REPORTED", "scene": "defence",
        "region": "EUROPE", "field": "DEFENCE",
        "source": "El País / CNBC",
    },
    {
        "n": 9, "city": "NEW YORK",
        "headline": "Wall St rebounds as AI fears ease",
        "deck": "Sales up 11% to $13.1bn",
        "number": "+1.6%", "number_label": "S&P 500 IN SHORT SESSION",
        "pill": "REPORTED", "scene": "market",
        "region": "N. AMERICA", "field": "MARKETS",
        "source": "UPI / CNBC",
    },
    {
        "n": 10, "city": "MOMBASA",
        "headline": "Cult leader guilty over 123 deaths",
        "deck": "Convicted with 29 followers",
        "number": "123", "number_label": "COUNTS OF MANSLAUGHTER",
        "pill": "CONFIRMED", "scene": "court",
        "region": "AFRICA", "field": "JUSTICE",
        "source": "Al Jazeera / BBC",
    },
    {
        "n": 11, "city": "NEW YORK",
        "headline": "Macy's 100th parade, a day late",
        "deck": "Parade a day late after storms",
        "number": "700,000", "number_label": "HOMES WITHOUT POWER",
        "pill": "OFFICIAL", "scene": "parade",
        "region": "N. AMERICA", "field": "SOCIETY",
        "source": "BBC / UPI",
    },
    {
        "n": 12, "city": "STANLEY",
        "headline": "Court rejects Falklands oil bid",
        "deck": "Tribunal 18 to 3; Milei appeals",
        "number": "18 TO 3", "number_label": "TRIBUNAL VOTE AGAINST ARGENTINA",
        "pill": "OFFICIAL", "scene": "oil",
        "region": "LATIN AM.", "field": "LAW",
        "source": "BBC / CBS",
    },
    {
        "n": 13, "city": "VRAEM",
        "headline": "Helicopter crash kills eight",
        "deck": "Rescue mission; pilot survives",
        "number": "8", "number_label": "KILLED IN PERU CRASH",
        "pill": "REPORTED", "scene": "helicopter",
        "region": "LATIN AM.", "field": "DISASTER",
        "source": "BBC / Yonhap",
    },
]

# ALSO: (n, city, headline, pill, region, field, source)
# Headlines kept short so they fit the column without cutting a number.
ALSO = [
    (14, "MADRID", "Spain votes Sunday in snap poll",
     "REPORTED", "EUROPE", "POLITICS", "Guardian / BBC"),
    (15, "JERUSALEM", "Netanyahu offers rotation deal",
     "REPORTED", "M. EAST", "POLITICS", "France 24"),
    (16, "KUWAIT", "Iran drone killed two Italians",
     "REPORTED", "M. EAST", "WAR", "Al Jazeera / ANSA"),
    (17, "KYIV", "Zelensky slams Trump-Putin ties",
     "REPORTED", "E. EUROPE", "POLITICS", "BBC / CBS"),
    (18, "BRUSSELS", "EU leaders fail to agree budget",
     "REPORTED", "EUROPE", "POLITICS", "CNBC / Euronews"),
    (19, "LONDON", "UK energy bills to rise 26%",
     "REPORTED", "EUROPE", "ENERGY", "BBC Business"),
    (20, "ENTEBBE", "Uganda starts mRNA Ebola trial",
     "OFFICIAL", "AFRICA", "HEALTH", "Africanews"),
    (21, "GENEVA", "Measles deaths at historic low",
     "OFFICIAL", "GLOBAL", "HEALTH", "UN News"),
    (22, "ROME", "Hunger to deepen in 16 countries",
     "OFFICIAL", "GLOBAL", "FOOD", "CBC / PBS"),
    (23, "TIRANA", "Student protests turn violent",
     "REPORTED", "EUROPE", "PROTESTS", "CBC / Al Jazeera"),
    (24, "S. CHINA", "Ancient human lineage found",
     "REPORTED", "E. ASIA", "SCIENCE", "Phys.org"),
    (25, "PYONGYANG", "Hackers launder $6.3bn crypto",
     "REPORTED", "E. ASIA", "CYBER", "Japan Times"),
    (26, "BRASÍLIA", "Lula picks new finance minister",
     "OFFICIAL", "LATIN AM.", "ECONOMY", "La Nación"),
    (27, "PIURA", "El Niño floods hit Peru, Ecuador",
     "REPORTED", "LATIN AM.", "DISASTER", "Al Jazeera"),
    (28, "GAZA", "Hamas: chief's son survived strike",
     "CLAIM", "M. EAST", "WAR", "Al Jazeera"),
    (29, "WASHINGTON", "US Air Force cloud 'hacked'",
     "REPORTED", "N. AMERICA", "CYBER", "Reuters"),
    (30, "ONTARIO", "Poison seller faces 25 years",
     "OFFICIAL", "N. AMERICA", "JUSTICE", "BBC / CBS"),
    (31, "LUBERO", "Uganda to pull troops from Congo",
     "REPORTED", "AFRICA", "CONFLICT", "France 24"),
    (32, "NARVA", "Estonia to shut 5 Russia crossings",
     "OFFICIAL", "EUROPE", "SECURITY", "Euronews"),
    (33, "ISTANBUL", "Turkey detains 9 in Halk TV probe",
     "REPORTED", "EUROPE", "MEDIA", "BBC"),
    (34, "NEW DELHI", "India revives quota bill",
     "REPORTED", "S. ASIA", "POLITICS", "BBC"),
    (35, "CARACAS", "Venezuela lifts opposition ban",
     "REPORTED", "LATIN AM.", "POLITICS", "Al Jazeera"),
]

# Stories deliberately left out because they are NOT 28 Nov (DATE CHECK):
# - US disables ship Pacific Archer — Fri 27 Nov (CENTCOM)
# - Germany passes €556bn 2027 budget — Fri 27 Nov (Bundestag)
# - Nvidia server halt reported — Thu 26 Nov (Financial Times)
# - Canada upholds Quebec Bill 21, 6 to 1 — Fri 27 Nov (Supreme Court)
# - American jets clip wings at Reagan — Fri 27 Nov evening (FAA)
# - Argentina bans central-bank money printing — Thu 26 Nov
# Not yet happened: Spain general election — Sun 29 Nov;
# Libertadores final Palmeiras-Estudiantes — Sun 29 Nov.
DATE_CHECK = [
    "US disables ship Pacific Archer — Fri 27 Nov",
    "Germany passes €556bn 2027 budget — Fri 27 Nov",
    "Nvidia server halt reported — Thu 26 Nov",
    "Canada upholds Quebec Bill 21, 6 to 1 — Fri 27 Nov",
    "American jets clip wings at Reagan — Fri 27 Nov",
    "Spain votes Sunday — not yet happened",
]

# (time UTC, beat) — all grounded in live reporting.
UTC_BEATS = [
    ("00:00", "TAIWAN POLLS OPEN"),
    ("07:00", "VICTORIA POLLS CLOSE"),
    ("08:00", "TAIWAN POLLS CLOSE"),
    ("13:30", "MACY'S 100TH PARADE"),
    ("16:15", "TAIWAN COUNT COMPLETE"),
    ("16:30", "SPAIN INTO DAVIS CUP FINAL"),
    ("18:00", "RUSSELL TAKES QATAR POLE"),
]

REGIONS = [
    ("EUROPE", 7), ("M. EAST", 5), ("LATIN AM.", 5),
    ("N. AMERICA", 4), ("E. ASIA", 3), ("AFRICA", 3),
    ("S. ASIA", 2), ("E. EUROPE", 2), ("GLOBAL", 2),
    ("OCEANIA", 1), ("SE ASIA", 1),
]

ALL_DRAWN = TRIO + ROWS

# Map pins: story number -> (lon, lat). 9 and 11 share New York.
PINS = {
    1: (71, 35), 2: (121, 24), 3: (145, -38), 4: (30, 50),
    5: (47, 25), 6: (34, 31), 7: (96, 21), 8: (13, 52),
    9: (-74, 41), 10: (40, -4), 11: (-74, 41), 12: (-58, -52),
    13: (-74, -12),
}

CUTOFF_UTC = "19:30"
