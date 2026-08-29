"""Run the sample recommendations or start the food assistant."""

import argparse
from pathlib import Path

from localbuka import build_reply, load_menu, recommend


PROJECT_FOLDER = Path(__file__).resolve().parent
MENU_FILE = PROJECT_FOLDER / "data" / "menu_items.json"


SAMPLE_USERS = [
    {
        "name": "Ada",
        "description": "cheap, spicy Nigerian food in Yaba",
        "preferences": {
            "cuisines": ["nigerian"],
            "max_price_ngn": 5_000,
            "dietary_tags": [],
            "spice_level": 4,
            "area": "yaba",
            "past_orders": ["party jollof"],
        },
    },
    {
        "name": "Bola",
        "description": "vegetarian food under ₦6,500",
        "preferences": {
            "cuisines": [],
            "max_price_ngn": 6_500,
            "dietary_tags": ["vegetarian"],
            "spice_level": 2,
            "area": None,
            "past_orders": ["avocado salad"],
        },
    },
    {
        "name": "Chidi",
        "description": "Italian food based on earlier pasta orders",
        "preferences": {
            "cuisines": ["italian"],
            "max_price_ngn": 8_000,
            "dietary_tags": [],
            "spice_level": 1,
            "area": "victoria island",
            "past_orders": ["chicken pasta alfredo"],
        },
    },
]


def run_demo(menu):
    for case_number, user in enumerate(SAMPLE_USERS, start=1):
        print(f"\nTEST CASE {case_number}: {user['name']} - {user['description']}")
        print("-" * 70)
        results = recommend(menu, user["preferences"], limit=3)
        for position, result in enumerate(results, start=1):
            item = result["item"]
            print(
                f"{position}. {item['dish_name']} - {item['restaurant_name']} | "
                f"₦{item['price_ngn']:,} | {result['score']:.1f}/100"
            )
            print(f"   {'; '.join(result['reasons'])}")


def run_chat(menu):
    print("LocalBuka Food Assistant")
    print("Tell me what you want to eat. Type 'quit' when you are done.")

    while True:
        try:
            message = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if message.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break
        if not message:
            print("Please type a food request.")
            continue

        print("\nLocalBuka:")
        print(build_reply(message, menu))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "mode",
        nargs="?",
        choices=["demo", "chat"],
        default="demo",
        help="Use 'demo' for the sample cases or 'chat' for the assistant.",
    )
    args = parser.parse_args()

    menu = load_menu(MENU_FILE)
    if args.mode == "chat":
        run_chat(menu)
    else:
        run_demo(menu)


if __name__ == "__main__":
    main()
