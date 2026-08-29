"""Read a short food request and return matching dishes."""

import re

from .recommender import recommend


DIETARY_WORDS = {
    "vegan": "vegan",
    "vegetarian": "vegetarian",
    "halal": "halal",
    "gluten free": "gluten-free",
    "gluten-free": "gluten-free",
}

CUISINE_WORDS = {
    "naija": "nigerian",
    "nigerian": "nigerian",
    "italian": "italian",
    "chinese": "chinese",
    "indian": "indian",
    "mexican": "mexican",
    "middle eastern": "middle eastern",
    "seafood": "seafood",
    "thai": "thai",
    "korean": "korean",
    "healthy": "healthy",
    "breakfast": "breakfast",
    "american": "american",
    "fusion": "fusion",
}

ALLERGY_WORDS = {
    "allergy",
    "allergic",
    "peanut",
    "groundnut",
    "shellfish",
}


def extract_budget(message):
    number_match = re.search(
        r"(?:under|below|less than|max|maximum|budget of)\s*"
        r"(?:₦|ngn|n)?\s*([0-9][0-9,]*)",
        message,
    )
    if number_match:
        return int(number_match.group(1).replace(",", ""))
    if any(word in message for word in ["cheap", "budget", "inexpensive"]):
        return 5_000
    if any(word in message for word in ["affordable", "mid-range"]):
        return 7_000
    return None


def extract_preferences(message, items):
    message = " ".join(message.lower().split())
    understood = []

    cuisines = []
    for word, cuisine in CUISINE_WORDS.items():
        if word in message and cuisine not in cuisines:
            cuisines.append(cuisine)
    if cuisines:
        understood.append("cuisine")

    dietary_tags = []
    for word, tag in DIETARY_WORDS.items():
        if word in message and tag not in dietary_tags:
            dietary_tags.append(tag)
    if dietary_tags:
        understood.append("dietary requirement")

    max_price = extract_budget(message)
    if max_price is not None:
        understood.append("budget")

    spice_level = None
    mild_phrases = ["not spicy", "not too spicy", "no pepper", "mild"]
    if any(phrase in message for phrase in mild_phrases):
        spice_level = 1
    elif any(word in message for word in ["spicy", "hot", "peppery"]):
        spice_level = 4
    if spice_level is not None:
        understood.append("spice level")

    known_areas = sorted({item["area"].lower() for item in items}, key=len, reverse=True)
    area = next((known_area for known_area in known_areas if known_area in message), None)
    if area:
        understood.append("area")

    preferences = {
        "cuisines": cuisines,
        "max_price_ngn": max_price,
        "dietary_tags": dietary_tags,
        "spice_level": spice_level,
        "area": area,
        "past_orders": [],
    }
    notes = {
        "understood": understood,
        "needs_location": "near me" in message and area is None,
        "mentions_allergy": any(word in message for word in ALLERGY_WORDS),
    }
    return preferences, notes


def build_reply(message, items, limit=3):
    preferences, notes = extract_preferences(message, items)
    results = recommend(items, preferences, limit=limit)
    reply = []

    if notes["needs_location"]:
        reply.append(
            "I cannot see your live location. Tell me your area, such as Yaba, "
            "Ikeja or Lekki, and I can narrow the results."
        )

    if notes["mentions_allergy"]:
        reply.append(
            "Please note: this sample menu does not have verified allergen details. "
            "Confirm any serious allergy directly with the restaurant."
        )

    if not notes["understood"]:
        reply.append(
            "I could not pick out a budget, cuisine, diet, spice level or area, "
            "so I used the ratings to suggest available dishes."
        )

    if not results:
        reply.append(
            "I could not find a dish that meets all the requirements. "
            "Try a higher budget or a different cuisine, but I will not ignore "
            "a dietary requirement."
        )
        return "\n\n".join(reply)

    reply.append("Here are my best matches:")
    for position, result in enumerate(results, start=1):
        item = result["item"]
        reason = "; ".join(result["reasons"])
        reply.append(
            f"{position}. {item['dish_name']} - {item['restaurant_name']} "
            f"({item['area']})\n"
            f"   ₦{item['price_ngn']:,} | Ranking score: {result['score']:.1f}/100\n"
            f"   Why: {reason}."
        )

    return "\n".join(reply)
