"""Platform rules and planning limits. Set these from each platform's current style guide, mine are working defaults."""

PLATFORMS = {
    "amazon":  {"title_max": 150, "bullets": 5, "images_min": 7,  "languages": ["en", "de", "fr"]},
    "webshop": {"title_max": 70,  "bullets": 3, "images_min": 5,  "languages": ["en", "da", "de"]},
    "3pp":     {"title_max": 100, "bullets": 4, "images_min": 4,  "languages": ["en", "de"]},
    "b2b":     {"title_max": 100, "bullets": 3, "images_min": 3,  "languages": ["en"]},
}

# Days of production work each content type needs before the due date.
LEAD_DAYS = {"new_listing": 10, "update": 4, "a_plus": 14}
# One person on the content team can finish this many tasks a week.
TASKS_PER_PERSON_PER_WEEK = 6
# Warn when a week is planned above this share of capacity.
CAPACITY_WARNING = 0.9
