"""Simple scoring rules for ranking food recommendations."""

import re


WEIGHTS = {
    "cuisine": 30,
    "price": 20,
    "spice": 15,
    "area": 15,
    "past_orders": 10,
    "rating": 10,
}

COMMON_WORDS = {
    "and",
    "beef",
    "chicken",
    "dish",
    "food",
    "meal",
    "rice",
    "the",
    "with",
}


def words_in(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {word for word in words if len(word) > 2 and word not in COMMON_WORDS}


def similar_to_past_order(item, past_orders):
    item_text = " ".join(
        [item["restaurant_name"], item["dish_name"], item["cuisine"]]
    )
    item_words = words_in(item_text)
    for order in past_orders:
        if item_words.intersection(words_in(order)):
            return True
    return False


def allowed_item(item, preferences):
    if not item["available"]:
        return False

    max_price = preferences.get("max_price_ngn")
    if max_price is not None and item["price_ngn"] > max_price:
        return False

    required_tags = set(preferences.get("dietary_tags", []))
    item_tags = set(item["dietary_tags"])
    if not required_tags.issubset(item_tags):
        return False

    return True


def score_item(item, preferences):
    points = 0.0
    possible_points = WEIGHTS["rating"]
    reasons = []

    cuisines = [name.lower() for name in preferences.get("cuisines", [])]
    if cuisines:
        possible_points += WEIGHTS["cuisine"]
        if item["cuisine"].lower() in cuisines:
            points += WEIGHTS["cuisine"]
            reasons.append(f"matches the {item['cuisine']} cuisine preference")

    max_price = preferences.get("max_price_ngn")
    if max_price is not None:
        possible_points += WEIGHTS["price"]
        points += WEIGHTS["price"]
        reasons.append(f"is within the ₦{max_price:,} budget")

    wanted_spice = preferences.get("spice_level")
    if wanted_spice is not None:
        possible_points += WEIGHTS["spice"]
        spice_difference = abs(item["spice_level"] - wanted_spice)
        if spice_difference == 0:
            points += WEIGHTS["spice"]
        elif spice_difference == 1:
            points += 10
        elif spice_difference == 2:
            points += 5
        if spice_difference <= 1:
            reasons.append(f"is close to spice level {wanted_spice}/5")

    area = preferences.get("area")
    if area:
        possible_points += WEIGHTS["area"]
        if item["area"].lower() == area.lower():
            points += WEIGHTS["area"]
            reasons.append(f"is in {item['area']}")

    past_orders = preferences.get("past_orders", [])
    if past_orders:
        possible_points += WEIGHTS["past_orders"]
        if similar_to_past_order(item, past_orders):
            points += WEIGHTS["past_orders"]
            reasons.append("is similar to a past order")

    points += (item["rating"] / 5) * WEIGHTS["rating"]
    reasons.append(f"has a {item['rating']:.1f}/5 rating")

    if preferences.get("dietary_tags"):
        reasons.insert(0, "meets the dietary requirement")

    score = round((points / possible_points) * 100, 1)
    return {"item": item, "score": score, "reasons": reasons}


def recommend(items, preferences, limit=3):
    if limit < 1:
        raise ValueError("The result limit must be at least 1.")

    results = []
    for item in items:
        if allowed_item(item, preferences):
            results.append(score_item(item, preferences))

    results.sort(
        key=lambda result: (
            -result["score"],
            -result["item"]["rating"],
            result["item"]["price_ngn"],
        )
    )
    return results[:limit]
