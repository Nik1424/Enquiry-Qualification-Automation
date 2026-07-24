"""
Configuration settings for the Enquiry Qualification Automation project.

This module contains:
- Product classification keywords
- Sector classification keywords
- Application Engineer routing
- Lead priority score weights
- Stale lead threshold
"""

# ==========================================================
# PRODUCT CLASSIFICATION
# ==========================================================

PRODUCT_KEYWORDS = {
    'Jaw Crusher': [
        'jaw crusher',
        'jaw',
        'primary crusher'
    ],

    'Cone Crusher': [
        'cone crusher',
        'cone',
        'secondary crusher'
    ],

    'VSI': [
        'vsi',
        'sand maker',
        'manufactured sand',
        'm-sand'
    ],

    'Screen': [
        'vibrating screen',
        'screen',
        'scalping'
    ],

    'Feeder': [
        'feeder',
        'apron feeder',
        'grizzly'
    ],

    'Wagon Tippler': [
        'wagon tippler',
        'tippler',
        'rdso',
        'train unloading'
    ],

    'Stacker': [
        'stacker reclaimer',
        'stacker',
        'reclaimer',
        'bmh'
    ],

    'Dry Mortar': [
        'dry mortar',
        'mortar plant',
        'drymix'
    ],

    'General': []
}
# ==========================================================
# SECTOR CLASSIFICATION
# ==========================================================

SECTOR_KEYWORDS = {

    "Aggregates": [
        "quarry",
        "aggregate",
        "stone",
        "granite",
        "crusher",
        "crusher plant",
        "jaw",
        "cone",
        "vsi",
        "screen",
        "m-sand",
        "sand"
    ],

    "Mining": [
        "mine",
        "mining",
        "coal",
        "iron ore",
        "bauxite",
        "mineral",
        "wagon tippler",
        "stacker",
        "reclaimer"
    ],

    "Ports": [
        "port",
        "jetty",
        "harbour",
        "ship loader",
        "ship unloader"
    ],

    "Power": [
        "power plant",
        "thermal",
        "ntpc",
        "coal handling",
        "ash handling"
    ],

    "Steel": [
        "steel",
        "sinter",
        "blast furnace",
        "steel plant"
    ],

    "Construction": [
        "road",
        "highway",
        "infrastructure",
        "dam",
        "building"
    ]
}

# ==========================================================
# AE ROUTING
# ==========================================================
AE_ROUTING = {

    'Jaw Crusher': 'Satheesh Kumar',

    'Cone Crusher': 'Satheesh Kumar',

    'VSI': 'Satheesh Kumar',

    'Wagon Tippler': 'Chandrashekar',

    'Stacker': 'Chandrashekar',

    'Dry Mortar': 'Sreenivas GR',

    'General': 'Satheesh Kumar'
}

# ==========================================================
# SCORE WEIGHTs
# ==========================================================
SCORE_WEIGHTS = {

    # Basic Information
    "company": 2,
    "phone": 1,

    # Business Value
    "budget": 2,
    "repeat": 3,
    "revenue": 2,

    # Buying Interest
    "very_hot": 5,
    "hot": 4,
    "warm": 2,
    "cold": 1
}


STALE_LEAD_HOURS = 48