# Apps and keywords that count as learning
LEARNING_APPS = [
    "zoom",
    "teams",
    "chrome",
    "firefox",
]

LEARNING_BROWSER_KEYWORDS = [
    "google classroom",
    "khan academy",
    "impaq",
    "brainline",
    "mathletics",
    "microsoft teams",
    "zoom",
]

DISTRACTION_APPS = [
    "youtube",
    "netflix",
    "roblox",
    "minecraft",
    "discord",
    "tiktok",
    "instagram",
    "facebook",
    "twitter",
    "gaming",
]

def is_learning(window_title: str, process_name: str) -> bool:
    title = window_title.lower()
    process = process_name.lower()

    # Check if it's a distraction first
    for app in DISTRACTION_APPS:
        if app in title or app in process:
            return False

    # Check if window title contains learning keywords
    for keyword in LEARNING_BROWSER_KEYWORDS:
        if keyword in title:
            return True

    # Check if it's a known learning app
    for app in LEARNING_APPS:
        if app in process:
            return True

    # Unknown app — treat as distraction to be safe
    return False