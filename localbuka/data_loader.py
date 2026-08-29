"""Read the sample menu from its JSON file."""

import json


REQUIRED_FIELDS = {
    "id",
    "restaurant_name",
    "dish_name",
    "cuisine",
    "price_ngn",
    "dietary_tags",
    "spice_level",
    "rating",
    "area",
    "available",
}


def load_menu(path):
    with open(path, "r", encoding="utf-8") as menu_file:
        items = json.load(menu_file)

    if not isinstance(items, list):
        raise ValueError("The menu file should contain a list of food items.")

    seen_ids = set()
    for item_number, item in enumerate(items, start=1):
        missing = REQUIRED_FIELDS - set(item)
        if missing:
            missing_text = ", ".join(sorted(missing))
            raise ValueError(f"Menu item {item_number} is missing: {missing_text}")
        if item["id"] in seen_ids:
            raise ValueError(f"Duplicate menu ID: {item['id']}")
        if item["price_ngn"] <= 0:
            raise ValueError(f"{item['dish_name']} has an invalid price.")
        if not 0 <= item["spice_level"] <= 5:
            raise ValueError(f"{item['dish_name']} has an invalid spice level.")
        if not 0 <= item["rating"] <= 5:
            raise ValueError(f"{item['dish_name']} has an invalid rating.")
        seen_ids.add(item["id"])

    return items
